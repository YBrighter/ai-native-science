"""Thin local entry to discover, verify, prepare, and return research records."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile
from zipfile import ZipFile

from candidate import Hold, NEW, QC, Resolver, address, json_bytes, parse_envelope, record_layers, valid_id
from verified_read import fetch, os_reason, read_index

BASE = Path(__file__).resolve().parent / "example" / "catalog.json"
ABILITIES = {(QC, "1")}


class LocalReader(Resolver):
    def __init__(self, catalogs):
        super().__init__([])
        self.catalogs = [(path, read_index(path)) for path in catalogs]
        self.verified = {}

    def raw(self, ref, role="bytes"):
        key = ref, role
        if key in self.verified:
            return self.verified[key]
        errors = []
        for number, (path, index) in enumerate(self.catalogs, 1):
            if ref not in index["locators"]:
                continue

            def receipt(row):
                if row["receipt"] != "verified-bytes":
                    report({"catalog": number, "ni": ref, **row}, stderr=True)

            try:
                raw = fetch(path, ref, receipt=receipt, role=role, index=index)
            except OSError as error:
                receipt({"receipt": os_reason(error)})
                errors.append("unresolved")
            except ValueError as error:
                errors.append(str(error))
            else:
                self.verified[key] = raw
                return raw
        if not errors:
            report({"ni": ref, "receipt": "not-listed"}, stderr=True)
        raise Hold("integrity-error" if "integrity-error" in errors else "unresolved")

    def resolve(self, selector):
        if selector.startswith("ni:"):
            return selector
        matches = {row["id"] for _, index in self.catalogs for row in index.get("entry", [])
                   if row["name"] == selector}
        if len(matches) != 1:
            raise ValueError("ambiguous-alias" if matches else "unknown-alias")
        return matches.pop()


def report(value, *, stderr=False):
    stream = sys.stderr if stderr else sys.stdout
    stream.buffer.write((json.dumps(value, ensure_ascii=False) + "\n").encode())


def atomically_write(path, raw):
    with NamedTemporaryFile(dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
        file.write(raw)
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def save(workspace, name, doc, payload=None):
    raw = json_bytes(doc)
    parse_envelope(raw)
    ni = address(raw)
    workspace.mkdir(parents=True, exist_ok=True)
    (workspace / "objects").mkdir(exist_ok=True)
    catalog = workspace / "catalog.json"
    index = read_index(catalog) if catalog.exists() else {"entry": [], "locators": {}}
    names = {entry["name"]: entry["id"] for entry in index["entry"]}
    if name in names and names[name] != ni:
        raise ValueError("alias-in-use")
    for data, role in [(raw, "record")] + ([(payload, "bytes")] if payload is not None else []):
        ref = address(data)
        relative = "objects/" + sha256(data).hexdigest()
        if ref in index["locators"] and index["locators"][ref]["kind"] != role:
            raise ValueError("local-role-conflict")
        atomically_write(workspace / relative, data)
        index["locators"][ref] = {"path": relative, "kind": role}
    if name not in names:
        body = doc["body"]
        entry = {"name": name, "title": body.get("title", doc["kind"]), "kind": doc["kind"],
                 "scope": body.get("scope", ""), "id": ni}
        if doc["kind"] == "method":
            entry["capabilities"] = body["capabilities"]
        index["entry"].append(entry)
    atomically_write(catalog, json_bytes(index))
    return ni


def stage(args, reader, doc, payload=None):
    ref = save(args.workspace, args.name, doc, payload)
    local = args.workspace / "catalog.json"
    updated = LocalReader([local, *(path for path, _ in reader.catalogs if path != local)])
    status = record_layers(updated, ref, ABILITIES)
    report({"name": args.name, "ni": ref, "receipt": "local-candidate",
            "mechanical": status, "scientific_status": "pending-review"})


def records(reader, selectors):
    refs = list(dict.fromkeys(reader.resolve(selector) for selector in selectors))
    for ref in refs:
        reader.record(ref, ABILITIES)
    return refs


def edges(refs):
    return [{"id": ref, "kind": "record"} for ref in dict.fromkeys(refs)]


def add_asset_or_method(args, reader):
    with args.file.open("rb") as file:
        payload = file.read(8 * 1024 * 1024 + 1)
    if len(payload) > 8 * 1024 * 1024:
        raise ValueError("resource-limit")
    if not all(map(valid_id, [*args.require_record, *args.require_bytes])):
        raise ValueError("invalid-required-ni")

    kind = "asset" if args.command == "new" else "method"
    content = address(payload)
    refs = edges([*records(reader, args.depends), *args.require_record])
    refs.extend({"id": ref, "kind": "bytes"} for ref in dict.fromkeys([content, *args.require_bytes]))
    locator = args.source_locator or args.note
    body = {"title": args.title, "scope": args.scope}
    if locator:
        body["source"] = {"locator": locator, "access": args.source_access}
        if args.source_locator and args.note:
            body["source"]["note"] = args.note
    if kind == "asset":
        if not locator:
            raise ValueError("source-locator-required")
        body.update({"content": content, "mediaType": args.media_type})
    else:
        body.update({"skill": content, "capabilities": args.capability, "input": args.input,
                     "output": args.output})
    stage(args, reader, {"profile": NEW, "kind": kind, "body": body, "requires": refs}, payload)


def contribute(args, reader):
    if not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", args.name):
        raise ValueError("invalid-alias")
    if args.command in ("new", "method"):
        add_asset_or_method(args, reader)
        return
    target, method = records(reader, [args.target])[0], records(reader, [args.method])[0]
    if reader.record(method, ABILITIES)["kind"] != "method":
        raise ValueError("method-ref-required")
    examined, evidence = records(reader, args.examined), records(reader, args.evidence)
    refs = edges([target, method, *examined, *evidence])
    body = {"target": target, "method": method, "scope": args.scope, "dimension": args.dimension,
            "outcome": args.outcome, "examined": examined, "evidence": evidence, "reporter": args.reporter,
            "session": args.session, "runtime": args.runtime, "independence": args.independence}
    if args.outcome == "partial":
        if not args.covered or not args.uncovered:
            raise ValueError("partial-coverage-required")
        body["coverage"] = {"covered": args.covered, "uncovered": args.uncovered}
    stage(args, reader, {"profile": NEW, "kind": "review", "body": body, "requires": refs})


def bundle(reader, catalog, out, *, allow_unresolved=False):
    index = read_index(catalog)
    objects = {}
    locators = {}
    blocked = []
    if not index["entry"] or any(index["locators"][row["id"]]["kind"] != "record" for row in index["entry"]):
        raise ValueError("invalid-local-entry")
    for ref, item in index["locators"].items():
        kind = item["kind"]
        raw = fetch(catalog, ref, role=kind, index=index)
        if kind == "record":
            parse_envelope(raw)
            try:
                reader.record(ref, ABILITIES)
            except Hold as error:
                reasons = {finding[2] for finding in error.failures}
                if not allow_unresolved or "unresolved" not in reasons or reasons - {"unresolved", "input-unavailable"}:
                    raise
                blocked.append({"ni": ref, "closure": "unresolved", "blockers": error.failures})
        elif kind != "bytes":
            raise ValueError("invalid-role")
        rel = "objects/" + sha256(raw).hexdigest()
        objects[rel] = raw
        locators[ref] = {"kind": kind, "path": rel}
    with ZipFile(out, "x") as archive:
        archive.writestr("catalog.json", json_bytes({"entry": index["entry"], "locators": locators}))
        for name, raw in objects.items():
            archive.writestr(name, raw)
        if blocked:
            archive.writestr("RECEIPT.json", json_bytes({"status": "candidate-with-unresolved-dependencies",
                                                        "blocked": blocked, "scientific_status": "pending-review"}))
    report({"receipt": "local-candidate-return" if blocked else "local-return-ready", "blocked": blocked,
            "objects": len(objects), "sha256": sha256(out.read_bytes()).hexdigest()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", action="append", type=Path, default=[], metavar="CATALOG")
    parser.add_argument("--workspace", type=Path, default=Path("submission"))
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("find", help="Search the authorized local catalogs")
    find.add_argument("query", nargs="?", default="")
    show = commands.add_parser("show", help="Verify before previewing a record or its payload")
    show.add_argument("selector")
    preview = show.add_mutually_exclusive_group()
    preview.add_argument("--payload", action="store_true")
    preview.add_argument("--registered", action="store_true", help="Inspect a structurally valid record and its actual closure status")
    check = commands.add_parser("check", help="Check exact bytes, roles, and required closure")
    check.add_argument("selectors", nargs="*")
    new = commands.add_parser("new", help="Prepare a local contribution or inheritance note")
    method = commands.add_parser("method", help="Register a method with exact local SKILL.md bytes")
    for writer in (new, method):
        writer.add_argument("name")
        writer.add_argument("--title", required=True)
        writer.add_argument("--scope", required=True)
        writer.add_argument("--file", required=True, type=Path, help="Local contribution or SKILL.md")
        writer.add_argument("--source-locator", help="Citation, stable URI, or description of the local source")
        writer.add_argument("--note", help="Source note (also accepted as the locator when no locator is supplied)")
        writer.add_argument("--source-access", choices=("unknown", "limited", "restricted", "available"), default="unknown")
        writer.add_argument("--depends", action="append", default=[], help="Required record alias or NI to verify now")
        for role in ("record", "bytes"):
            writer.add_argument("--require-" + role, action="append", default=[], metavar="NI",
                                help="Known exact requirement; retain the edge even if it cannot be resolved now")
    new.add_argument("--media-type", default="text/plain")
    method.add_argument("--input", required=True)
    method.add_argument("--output", required=True)
    method.add_argument("--capability", action="append", default=[])
    review = commands.add_parser("review", help="Record an evidence-bound independent review")
    review.add_argument("name")
    for field in ("scope", "target", "method", "dimension", "reporter", "session", "runtime", "independence"):
        review.add_argument("--" + field, required=True)
    review.add_argument("--outcome", required=True, choices=("accept", "partial", "reject", "insufficient", "out-of-scope"))
    for field in ("examined", "evidence"):
        review.add_argument("--" + field, action="append", default=[])
    review.add_argument("--covered")
    review.add_argument("--uncovered")
    pack = commands.add_parser("bundle", help="Create a local ZIP for a project or another participant")
    pack.add_argument("output", type=Path)
    pack.add_argument("--allow-unresolved", action="store_true", help="Return unresolved candidates with an explicit receipt")
    args = parser.parse_args()
    local = args.workspace / "catalog.json"
    try:
        reader = LocalReader([*([local] if local.is_file() else []), *args.source, BASE])
        if args.command == "find":
            query = args.query.casefold().split()
            seen = set()
            entries = []
            for _, index in reader.catalogs:
                for row in index.get("entry", []):
                    fields = ("name", "title", "kind", "scope", "capabilities")
                    text = " ".join(str(row.get(key, "")) for key in fields).casefold()
                    key = row["name"], row["id"]
                    if key not in seen and all(word in text for word in query):
                        entries.append(row)
                        seen.add(key)
            report({"discovery_hints": entries})
        elif args.command == "show":
            ref = reader.resolve(args.selector)
            if args.registered:
                doc, _ = parse_envelope(reader.raw(ref, "record"))
                report({"ni": ref, "inspection": "registration-only", "record": doc,
                        "mechanical": record_layers(reader, ref, ABILITIES)})
            elif args.payload:
                doc = reader.record(ref, ABILITIES)
                body = doc["body"]
                payload = body.get("content") if doc["kind"] == "asset" else body.get("skill") if doc["kind"] == "method" else None
                if not payload:
                    raise ValueError("no-primary-payload")
                sys.stdout.buffer.write(reader.raw(payload))
            else:
                report({"ni": ref, "record": reader.record(ref, ABILITIES)})
        elif args.command == "check":
            selectors = args.selectors or [row["id"] for row in read_index(local)["entry"]]
            if not selectors:
                raise ValueError("no-records-selected")
            results = {}
            for value in selectors:
                ref = reader.resolve(value)
                results[ref] = record_layers(reader, ref, ABILITIES)
            report({"records": results, "scientific_validation": "separate"})
            return 0 if all(row["interpretation"] == "verified" for row in results.values()) else 2
        elif args.command == "bundle":
            bundle(reader, local, args.output, allow_unresolved=args.allow_unresolved)
        else:
            contribute(args, reader)
    except Hold as error:
        report({"hold": str(error), "blockers": error.failures}, stderr=True)
        return 2
    except OSError as error:
        report({"hold": os_reason(error)}, stderr=True)
        return 2
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        value = str(error)
        report({"hold": value if re.fullmatch(r"[a-z][a-z\-]+", value) else "invalid-input"}, stderr=True)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
