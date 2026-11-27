"""Look up exact related records in the local catalogs the caller actually authorizes."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from candidate import Hold, QC, Resolver, address, need, parse_envelope, record_layers, strict_json, text, valid_id
from handoff import catalog, emit, handoff, inspect_input, issue, local_blob, mappings, object_bytes

CONNECTIONS = "ans-collaboration/0.1"
WORK_MEDIA = "application/vnd.ans.work-receipt+json"
WORK_FORMAT = "ans-work-receipt/0.1"


class CatalogReader(Resolver):
    def __init__(self):
        super().__init__([])
        self.catalogs = []
        self.loaded = []
        self.reads = {}
        self.role_notes = set()

    def add(self, path, index, load, source):
        label = "catalog-" + str(len(self.catalogs) + 1)
        self.catalogs.append((label, path, index, load))
        self.loaded.append({"catalog": label, "path": path, **source})

    def fetch(self, store, ni):
        label, path, index, load = store
        key = label, ni
        if key not in self.reads:
            locator = index["locators"].get(ni)
            attempts = []
            raw = None
            if locator is not None:
                try:
                    raw = object_bytes(load, path, locator, ni, attempts)
                except Hold:
                    pass
            self.reads[key] = raw, attempts
        return self.reads[key]

    def raw(self, ni, role="bytes"):
        failures = []
        for store in self.catalogs:
            label, _, index, _ = store
            locator = index["locators"].get(ni)
            if locator is None:
                continue
            if locator["kind"] != role:
                self.role_notes.add((label, ni, role, locator["kind"]))
            raw, attempts = self.fetch(store, ni)
            if raw is not None:
                return raw
            failures.extend(row["result"] for row in attempts)
        raise Hold("integrity-error" if "integrity-error" in failures else "unresolved")

    def inventory(self):
        records = {}
        problems = []
        for store in self.catalogs:
            label, _, index, _ = store
            listed = {row["id"] for row in index.get("entry", [])}
            listed.update(ni for ni, locator in index["locators"].items() if locator["kind"] == "record")
            for ni in sorted(listed):
                raw, attempts = self.fetch(store, ni)
                if raw is None:
                    problems.append({"catalog": label, "ni": ni, "reason": "unverified-record",
                                     "attempts": attempts})
                    continue
                try:
                    doc, _ = parse_envelope(raw)
                except Hold as error:
                    problems.append({"catalog": label, "ni": ni, "reason": str(error)})
                    continue
                if ni not in records:
                    records[ni] = doc, []
                records[ni][1].append(label)
        return records, problems


def work_fields(reader, doc, hard_edges):
    body = doc["body"]
    try:
        obj = strict_json(reader.raw(body["content"], "bytes"))
        need(isinstance(obj, dict) and obj.get("format") == WORK_FORMAT, "invalid-work-receipt")
        keys = ("covers", "actor", "relationship", "inputs", "method", "runs", "rights_and_limits")
        need(set(keys) <= obj.keys() and text(obj["relationship"]) and text(obj["rights_and_limits"])
             and all(isinstance(obj[key], list) for key in ("covers", "inputs", "runs"))
             and isinstance(obj["actor"], dict) and text(obj["actor"].get("attribution"))
             and obj["actor"].get("basis") in ("self-reported", "runner-observed", "host-verified", "unknown")
             and "model" in obj["actor"] and (obj["actor"]["model"] is None or text(obj["actor"]["model"])),
             "invalid-work-receipt")
        need(obj["covers"] and all(isinstance(row, dict) and valid_id(row.get("ni"))
             and hard_edges.get(row["ni"]) == "record" and text(row.get("role"))
             and text(row.get("scope")) for row in obj["covers"]), "invalid-work-receipt")
        for row in obj["inputs"]:
            need(isinstance(row, dict) and text(row.get("role"))
                 and row.get("status") in ("used", "checked", "lead", "unavailable", "not-checked")
                 and "ni" in row and (row["ni"] is None or valid_id(row["ni"])), "invalid-work-receipt")
        method = obj["method"]
        if method is not None:
            need(isinstance(method, dict) and valid_id(method.get("record")) and valid_id(method.get("skill"))
                 and hard_edges.get(method["record"]) == "record" and hard_edges.get(method["skill"]) == "bytes",
                 "invalid-work-receipt")
            bound, _ = parse_envelope(reader.raw(method["record"], "record"))
            need(bound["kind"] == "method" and bound["body"]["skill"] == method["skill"], "invalid-work-receipt")
        for run in obj["runs"]:
            need(isinstance(run, dict) and text(run.get("action"))
                 and run.get("status") in ("ran", "failed", "not-run"), "invalid-work-receipt")
            for field in ("result", "log", "script"):
                if field in run and run[field] is not None:
                    need(valid_id(run[field]) and run[field] in hard_edges, "invalid-work-receipt")
    except Hold as error:
        return None, str(error)
    return obj, None


def matches_target(reader, records, target, problems):
    results = []
    for ni, (doc, locations) in sorted(records.items()):
        kind, body = doc["kind"], doc["body"]
        hard = {edge["id"]: edge["kind"] for edge in doc.get("requires", [])}
        summary = None
        if kind in ("review", "challenge") and body["target"] == target:
            summary = {"direction": "target"}
            if kind == "review":
                summary.update({key: body[key] for key in
                                ("dimension", "outcome", "method", "examined", "coverage", "methodUse")
                                if key in body})
        elif kind == "relation" and target in (body["subject"], body["object"]):
            summary = {key: body[key] for key in ("predicate", "subject", "object")}
            summary["direction"] = [key for key in ("subject", "object") if body[key] == target]
        elif kind == "view" and target in body["snapshot"]:
            summary = {"direction": "snapshot", "mode": body.get("mode", "declared"),
                       "issuer": body.get("issuer"), "policy": body["policy"], "snapshot": body["snapshot"],
                       "states": [state for state in body["states"] if state["target"] == target],
                       "replay": "not-run"}
        elif kind == "asset" and body["mediaType"] == WORK_MEDIA:
            receipt, reason = work_fields(reader, doc, hard)
            if reason:
                problems.append({"ni": ni, "reason": reason, "item": "work-receipt"})
                continue
            covers = [entry for entry in receipt["covers"] if entry["ni"] == target]
            if covers:
                summary = {"direction": "covers", "covers": covers, "actor": receipt["actor"],
                           "method": receipt["method"], "runs": receipt["runs"]}
                kind = "work-receipt"
        if summary is None:
            continue
        mechanical = record_layers(reader, ni, {(QC, "1")})
        if mechanical["interpretation"] == "verified" and kind == "review":
            method, _ = parse_envelope(reader.raw(body["method"], "record"))
            if method["kind"] != "method":
                mechanical.update(dependencies="unexpected-record-kind", interpretation="not-evaluated",
                                  blockers=[(body["method"], "record", "expected-method")])
        row = {"ni": ni, "kind": kind, "locations": locations, "mechanical": mechanical}
        if mechanical["interpretation"] == "verified":
            row.update(summary)
            row["scope"] = body.get("scope")
            row["evidence"] = [{"ni": ref, "kind": hard[ref]} for ref in body.get("evidence", [])]
        else:
            row["status"] = "blocked-candidate"
        results.append(row)
    return results


def connect(reader, stack, root, attachments, events, leads, label):
    try:
        raw = local_blob(root, "collaboration.json")
    except FileNotFoundError:
        return
    except (OSError, Hold) as error:
        events.append({"catalog": label, "status": "unavailable", "reason": issue(error)})
        return
    try:
        doc = strict_json(raw)
        need(isinstance(doc, dict) and doc.get("format") == CONNECTIONS
             and isinstance(doc.get("peers"), list) and isinstance(doc.get("leads", []), list),
             "invalid-connections")
        for lead in doc.get("leads", []):
            need(isinstance(lead, dict) and lead.get("kind") in ("issue", "pull-request")
                 and text(lead.get("note")), "invalid-lead")
    except Hold as error:
        events.append({"catalog": label, "status": "mismatch", "reason": str(error)})
        return
    leads.extend({"catalog": label, "kind": lead["kind"], "status": "unreceived-lead"}
                 for lead in doc.get("leads", []))
    for pointer in doc["peers"]:
        try:
            need(isinstance(pointer, dict) and text(pointer.get("input")), "invalid-pointer")
            descriptor = local_blob(root, pointer.get("handoff"))
            items = handoff(descriptor)["inputs"]
            item = next((row for row in items if row["id"] == pointer["input"]), None)
            need(item is not None, "input-not-listed")
            area = Path(stack.enter_context(TemporaryDirectory(prefix="ans-peer-")))
            def add(path, index, load, _commands):
                digest = next(row["sha256"] for row in item["catalogs"] if row["path"] == path)
                reader.add(path, index, load, {"input": item["id"], "sha256": digest,
                           "location": "authorized-local-bundle", "snapshot": item["snapshot"]})

            event = inspect_input(item, attachments.get(item["id"]), area, add)
            event.update(catalog=label, descriptor_ni=address(descriptor))
            events.append(event)
        except (Hold, OSError, subprocess.TimeoutExpired) as error:
            events.append({"catalog": label, "status": "unavailable", "reason": issue(error)})


def query(args):
    need(valid_id(args.target), "invalid-ni")
    attachments = mappings(args.attachment)
    reader = CatalogReader()
    events, leads = [], []
    with ExitStack() as stack:
        for position, path in enumerate(args.catalog, 1):
            try:
                path = path.absolute()
                root = path.parent.resolve(strict=True)
                raw = local_blob(root, path.name)
                reader.add(path.name, catalog(raw), lambda relative, root=root: local_blob(root, relative),
                           {"location": "explicit-local-catalog", "sha256": sha256(raw).hexdigest(),
                            "argument": position})
            except (Hold, OSError) as error:
                events.append({"argument": position, "status": "unavailable", "reason": issue(error)})
                continue
            connect(reader, stack, root, attachments, events, leads, reader.loaded[-1]["catalog"])
        records, problems = reader.inventory()
        results = matches_target(reader, records, args.target, problems)
        attempts = [{"catalog": label, "ni": ni, "attempts": notes}
                    for (label, ni), (_, notes) in reader.reads.items()
                    if any(item["result"] != "verified-bytes" for item in notes)]
        emit({"format": "ans-local-review-lookup/0.1", "target": args.target,
              "status": "searched-listed-scope" if reader.loaded else "no-authorized-catalog",
              "catalogs": reader.loaded, "connections": events, "unreceived_leads": leads,
              "matches": results, "record_problems": problems, "read_problems": attempts,
              "role_hints": [{"catalog": label, "ni": ni, "requires_role": wanted, "hint": hint}
                             for label, ni, wanted, hint in sorted(reader.role_notes)],
              "scientific_validation": "not-evaluated"})
    return 0 if reader.loaded else 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", metavar="EXACT_NI")
    parser.add_argument("--catalog", action="append", type=Path, required=True,
                        help="Explicit locally authorized catalog; repeat for other sources")
    parser.add_argument("--attachment", action="append", default=[], metavar="ID=PATH",
                        help="Allow a named handoff pointer to read the supplied local bundle")
    args = parser.parse_args()
    try:
        return query(args)
    except (Hold, OSError, subprocess.TimeoutExpired) as error:
        emit({"status": "blocked", "reason": issue(error)})
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
