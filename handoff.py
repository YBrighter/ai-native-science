"""Prepare and verify exact, local Git-bundle handoffs. No checkout or code execution."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
from tempfile import TemporaryDirectory

from candidate import Hold, address, need, parse_envelope, strict_json, text, valid_id
from verified_read import os_reason

FORMAT = "ans-handoff/0.1"
ROLES = ("record", "bytes")
BLOB_LIMIT = 8 * 1024 * 1024
BUNDLE_LIMIT = 128 * 1024 * 1024
SHA = re.compile(r"[0-9a-f]{64}")
OID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
LABEL = re.compile(r"[a-z][a-z0-9-]{0,63}")
REF = re.compile(r"refs/(?:heads|tags)/[a-zA-Z0-9][a-zA-Z0-9._/-]*")
RESERVED = re.compile(r"(?:CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(?:[.]|$)", re.I)


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def emit(value, output=None):
    raw = (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    if output is None:
        sys.stdout.buffer.write(raw)
    else:
        with output.open("xb") as stream:
            stream.write(raw)


def matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def relative_path(value):
    need(isinstance(value, str) and value and len(value) <= 512, "unsafe-path")
    parts = value.split("/")
    need(all(part not in ("", ".", "..") and not part.endswith((" ", "."))
             and not re.search(r'[\x00-\x1f\x7f\\:*?"<>|]', part)
             and not RESERVED.match(part) and part.casefold() != ".git" for part in parts),
         "unsafe-path")
    return PurePosixPath(value)


def verify_file(path, *, directory=False):
    info = path.lstat()
    allowed = stat.S_ISDIR if directory else stat.S_ISREG
    need(allowed(info.st_mode) and not getattr(info, "st_file_attributes", 0) & 0x400,
         "non-regular-path")
    return info


def local_blob(root, relative):
    parts = relative_path(relative).parts
    for part in parts[:-1]:
        root = root / part
        verify_file(root, directory=True)
    return read_file(root / parts[-1])


def read_file(path):
    need(verify_file(path).st_size <= BLOB_LIMIT, "blob-limit")
    with path.open("rb") as stream:
        raw = stream.read(BLOB_LIMIT + 1)
    need(len(raw) <= BLOB_LIMIT, "blob-limit")
    return raw


def issue(error):
    if isinstance(error, Hold):
        return str(error)
    if isinstance(error, subprocess.TimeoutExpired):
        return "git-timeout"
    return os_reason(error)


def catalog(raw):
    obj = strict_json(raw)
    need(isinstance(obj, dict) and isinstance(obj.get("locators"), dict)
         and isinstance(obj.get("entry", []), list), "invalid-catalog")
    for ni, locator in obj["locators"].items():
        need(valid_id(ni) and isinstance(locator, dict) and locator.get("kind") in ROLES,
             "invalid-catalog")
        paths = locator.get("paths", [locator.get("path")])
        need(isinstance(paths, list) and paths, "invalid-catalog")
        for path in paths:
            relative_path(path)
    for entry in obj.get("entry", []):
        need(isinstance(entry, dict) and valid_id(entry.get("id")), "invalid-catalog")
    return obj


def object_bytes(load, catalog_path, locator, ni, attempts):
    paths = locator.get("paths", [locator.get("path")])
    for index, path in enumerate(paths, 1):
        try:
            raw = load((PurePosixPath(catalog_path).parent / path).as_posix())
            need(address(raw) == ni, "integrity-error")
        except (Hold, OSError, subprocess.TimeoutExpired) as error:
            attempts.append({"alternative": index, "result": issue(error)})
        else:
            attempts.append({"alternative": index, "result": "verified-bytes"})
            return raw
    raise Hold(attempts[-1]["result"])


def handoff(raw):
    obj = strict_json(raw)
    need(isinstance(obj, dict) and obj.get("format") == FORMAT
         and isinstance(obj.get("inputs"), list) and obj["inputs"], "invalid-handoff")
    seen = set()
    for item in obj["inputs"]:
        need(isinstance(item, dict) and matches(LABEL, item.get("id"))
             and text(item.get("scope")) and item["id"] not in seen, "invalid-input")
        seen.add(item["id"])
        package, snapshot = item.get("transport"), item.get("snapshot")
        need(isinstance(package, dict) and package.get("kind") == "git-bundle"
             and type(package.get("bytes")) is int and package["bytes"] > 0
             and matches(SHA, package.get("sha256")), "invalid-transport")
        need(isinstance(snapshot, dict) and snapshot.get("kind") == "commit"
             and matches(OID, snapshot.get("commit")) and matches(OID, snapshot.get("tree"))
             and len(snapshot["commit"]) == len(snapshot["tree"])
             and ("ref" not in snapshot or matches(REF, snapshot["ref"])), "invalid-snapshot")
        catalogs, targets, access = item.get("catalogs"), item.get("targets"), item.get("access")
        need(isinstance(catalogs, list) and isinstance(targets, list) and isinstance(access, dict)
             and access.get("status") in ("available", "limited", "restricted", "unknown")
             and text(access.get("note")), "invalid-input")
        for row in catalogs:
            need(isinstance(row, dict) and matches(SHA, row.get("sha256")), "invalid-catalog")
            relative_path(row.get("path"))
        need(len({row["path"] for row in catalogs}) == len(catalogs), "duplicate-catalog")
        for row in targets:
            need(isinstance(row, dict) and valid_id(row.get("ni"))
                 and row.get("kind") in ROLES, "invalid-target")
    return obj


class Bundle:
    def __init__(self, area, commands, object_id):
        self.area = area
        self.commands = commands
        self.pack = area / "input.bundle"
        self.git = area / "objects.git"
        self.algorithm = "sha1" if len(object_id) == 40 else "sha256"

    def stage(self, source):
        need(verify_file(source).st_size <= BUNDLE_LIMIT, "bundle-limit")
        digest = sha256()
        size = 0
        with source.open("rb") as original, self.pack.open("xb") as copy:
            for chunk in iter(lambda: original.read(1024 * 1024), b""):
                size += len(chunk)
                need(size <= BUNDLE_LIMIT, "bundle-limit")
                digest.update(chunk)
                copy.write(chunk)
        return {"bytes": size, "sha256": digest.hexdigest()}

    def run(self, command, *args, allow_failure=False):
        env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0",
                   GIT_NO_REPLACE_OBJECTS="1", GIT_OPTIONAL_LOCKS="0", LC_ALL="C")
        entry = {"command": "git " + command, "exit": None}
        self.commands.append(entry)
        result = subprocess.run(["git", "--literal-pathspecs", "--git-dir", str(self.git),
                                 *command.split(), *map(str, args)],
                                cwd=self.area, env=env, capture_output=True, timeout=60, check=False)
        entry["exit"] = result.returncode
        if not allow_failure:
            reason = "missing-prerequisite" if b"prerequisite" in result.stderr.lower() else "git-integrity-error"
            need(result.returncode == 0, reason)
        return result

    def open(self, commit, ref=None):
        self.run("init --bare", "--template=", "--object-format=" + self.algorithm)
        self.run("bundle verify", self.pack)
        refs = self.run("bundle unbundle", self.pack).stdout
        self.run("fsck --full --strict --no-reflogs --no-dangling")
        obj = self.run("cat-file -t", commit, allow_failure=True)
        need(obj.returncode == 0, "commit-not-found")
        need(obj.stdout.strip() == b"commit", "object-not-commit")
        tree = self.run("rev-parse", commit + "^{tree}").stdout.strip().decode("ascii")
        actual = {"kind": "commit", "commit": commit, "tree": tree}
        if ref is not None:
            suffix = b" " + ref.encode("ascii")
            actual["ref"] = ref
            oid = next((line.split(b" ", 1)[0].decode("ascii")
                        for line in refs.splitlines() if line.endswith(suffix)), None)
            actual["ref_commit"] = oid
        self.commit = commit
        return actual

    def blob(self, relative):
        relative_path(relative)
        tree = self.run("ls-tree -z", self.commit, "--", relative).stdout
        need(tree, "not-found")
        header, path = tree.removesuffix(b"\0").split(b"\t", 1)
        mode, kind, oid = header.split()
        need(path == relative.encode("utf-8") and kind == b"blob"
             and mode in (b"100644", b"100755"), "non-regular-path")
        size = int(self.run("cat-file -s", oid.decode("ascii")).stdout)
        need(size <= BLOB_LIMIT, "blob-limit")
        return self.run("cat-file blob", oid.decode("ascii")).stdout


def use_targets(load, sources, targets, report):
    for target in targets:
        ni, role = target["ni"], target["kind"]
        attempts = []
        check = {"layer": "target", "expected": target, "attempts": attempts, "status": "unavailable"}
        report.append(check)
        for path, index in sources:
            locator = index["locators"].get(ni)
            if locator is None:
                continue
            try:
                raw = object_bytes(load, path, locator, ni, attempts)
                if role == "record":
                    parse_envelope(raw)
            except (Hold, OSError, subprocess.TimeoutExpired) as error:
                check["reason"] = issue(error)
            else:
                check.update(status="match", actual={"ni": ni, "kind": role, "catalog": path})
                check.pop("reason", None)
                break
        else:
            check.setdefault("reason", "target-not-listed")
            if check["reason"] in ("integrity-error", "non-regular-path", "unsafe-path", "malformed", "reference-shape"):
                check["status"] = "mismatch"


def inspect_input(item, source, area, open_catalog):
    commands = []
    checks = [{"layer": layer, "status": "not-checked"} for layer in ("transport", "snapshot", "catalogs", "targets")]
    transport, snapshot, catalogs_check, targets_check = checks
    transport["expected"] = {key: item["transport"][key] for key in ("bytes", "sha256")}
    snapshot["expected"] = item["snapshot"]
    catalogs_check.update(expected=item["catalogs"], actual=[])
    targets_check.update(expected=item["targets"], checks=[])
    row = {"id": item["id"], "scope": item["scope"], "declared_access": item["access"],
           "checks": checks, "commands": commands, "status": "unavailable"}
    if source is None:
        transport.update(status="unavailable", reason="no-authorized-path")
        return row
    active = transport
    sources = []
    try:
        snapshot_reader = Bundle(area, commands, item["snapshot"]["commit"])
        transport["actual"] = snapshot_reader.stage(source)
        need(transport["actual"] == transport["expected"], "transport-mismatch")
        transport["status"] = "match"
        active = snapshot
        expected = item["snapshot"]
        snapshot["actual"] = snapshot_reader.open(expected["commit"], expected.get("ref"))
        need(snapshot["actual"]["tree"] == expected["tree"], "tree-mismatch")
        need("ref" not in expected or snapshot["actual"]["ref_commit"] == expected["commit"], "ref-mismatch")
        snapshot["status"] = "match"
        active = catalogs_check
        for descriptor in item["catalogs"]:
            path = descriptor["path"]
            raw = snapshot_reader.blob(path)
            digest = sha256(raw).hexdigest()
            catalogs_check["actual"].append({"path": path, "sha256": digest})
            need(digest == descriptor["sha256"], "catalog-mismatch")
            sources.append((path, catalog(raw)))
        catalogs_check["status"] = "match" if item["catalogs"] else "not-checked"
        active = targets_check
        use_targets(snapshot_reader.blob, sources, item["targets"], targets_check["checks"])
        statuses = {check["status"] for check in targets_check["checks"]}
        targets_check["status"] = next((s for s in ("mismatch", "unavailable", "match") if s in statuses),
                                      "not-checked")
        row["status"] = "match" if targets_check["status"] == "not-checked" else targets_check["status"]
        if row["status"] == "match":
            for path, index in sources:
                open_catalog(path, index, snapshot_reader.blob, commands)
    except (Hold, OSError, subprocess.TimeoutExpired) as error:
        reason = issue(error)
        unavailable = {"permission-denied", "not-found", "unavailable", "git-timeout", "missing-prerequisite",
                       "bundle-limit", "blob-limit"}
        row["status"] = "unavailable" if reason in unavailable else "mismatch"
        active.update(status=row["status"], reason=reason)
    return row


def describe(args):
    need(matches(LABEL, args.id) and matches(OID, args.commit)
         and (args.ref is None or matches(REF, args.ref)), "invalid-input")
    with TemporaryDirectory(prefix="ans-handoff-") as working:
        reader = Bundle(Path(working), [], args.commit)
        transport = reader.stage(args.bundle)
        snapshot = reader.open(args.commit, args.ref)
        if args.ref is not None:
            need(snapshot.pop("ref_commit") == args.commit, "ref-mismatch")
        sources = [(path, reader.blob(path)) for path in args.catalog]
        targets = [{"ni": ni, "kind": role} for role in ROLES for ni in getattr(args, role)]
        need(all(valid_id(row["ni"]) for row in targets), "invalid-target")
        checked = []
        use_targets(reader.blob, [(path, catalog(raw)) for path, raw in sources], targets, checked)
        need(all(row["status"] == "match" for row in checked), "target-unavailable")
        obj = {"format": FORMAT, "inputs": [{
            "id": args.id, "scope": args.scope, "transport": {"kind": "git-bundle", **transport},
            "snapshot": snapshot, "catalogs": [{"path": path, "sha256": sha256(raw).hexdigest()}
                                              for path, raw in sources], "targets": targets,
            "access": {"status": args.access, "note": args.access_note}}]}
        handoff(json.dumps(obj).encode())
    emit(obj, args.output)


def mappings(values):
    result = {}
    for value in values:
        key, sep, name = value.partition("=")
        need(sep and name and matches(LABEL, key) and key not in result, "invalid-mapping")
        result[key] = Path(name).absolute()
    return result


def intake(args):
    raw = read_file(args.descriptor)
    inputs = handoff(raw)["inputs"]
    files = mappings(args.bundle)
    need(files.keys() <= {item["id"] for item in inputs}, "unknown-input-mapping")
    rows = []
    for item in inputs:
        with TemporaryDirectory(prefix="ans-intake-") as working:
            rows.append(inspect_input(item, files.get(item["id"]), Path(working), lambda *catalog: None))
    ok = all(row["status"] == "match" for row in rows)
    result = {"format": "ans-intake-receipt/0.1", "time_utc": utc_now(),
              "descriptor": {"ni": address(raw), "sha256": sha256(raw).hexdigest(), "bytes": len(raw)},
              "inputs": rows, "status": "match" if ok else "blocked",
              "scientific_use": "not-evaluated"}
    emit(result, args.output)
    return 0 if ok else 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="command", required=True)
    describe_cmd = cmds.add_parser("describe", help="Generate a descriptor from real bytes")
    describe_cmd.add_argument("bundle", type=Path)
    for field in ("id", "commit", "scope", "access-note"):
        describe_cmd.add_argument("--" + field, required=True)
    describe_cmd.add_argument("--access", choices=("available", "limited", "restricted", "unknown"), required=True)
    describe_cmd.add_argument("--ref")
    for field in ("catalog", *ROLES):
        describe_cmd.add_argument("--" + field, action="append", default=[])
    intake_cmd = cmds.add_parser("intake", help="Compare independently supplied input with a descriptor")
    intake_cmd.add_argument("descriptor", type=Path)
    intake_cmd.add_argument("--bundle", action="append", default=[], metavar="ID=PATH")
    for cmd in (describe_cmd, intake_cmd):
        cmd.add_argument("--output", type=Path, help="Create a new JSON file instead of writing to stdout")
    args = parser.parse_args()
    try:
        return describe(args) if args.command == "describe" else intake(args)
    except (Hold, OSError, subprocess.TimeoutExpired) as error:
        emit({"status": "blocked", "reason": "output-exists" if isinstance(error, FileExistsError) else issue(error)})
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
