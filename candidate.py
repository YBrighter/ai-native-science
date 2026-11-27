"""P1c author fixture reader. It does not import or change production code."""
from base64 import urlsafe_b64decode, urlsafe_b64encode
import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import io
import json
from pathlib import Path
import platform
import re

OLD = "ans-p1/0.1"
NEW = "ans-p1/0.1.1"
QC = "urn:fixture:table-qc"
PREFIX = "ni:///sha-256;"
KINDS = {"asset", "method", "review", "challenge", "relation", "view"}
FIELDS = {
    "asset": "title scope content mediaType source",
    "method": "title scope skill capabilities input output",
    "review": "target scope dimension outcome reporter session method examined evidence independence runtime",
    "challenge": "target scope reason evidence",
    "relation": "subject object predicate scope evidence",
    "view": "policy snapshot states",
}


class Hold(ValueError):
    def __init__(self, code, failures=()):
        super().__init__(code)
        self.failures = tuple(failures)


def need(test, code="malformed"):
    if not test:
        raise Hold(code)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def described(value):
    return text(value) or isinstance(value, dict) and bool(value)


def address(raw):
    return PREFIX + urlsafe_b64encode(sha256(raw).digest()).rstrip(b"=").decode()


def valid_id(value):
    if not isinstance(value, str) or not re.fullmatch(re.escape(PREFIX) + r"[A-Za-z0-9_-]{43}", value):
        return False
    suffix = value[len(PREFIX):]
    return urlsafe_b64encode(urlsafe_b64decode(suffix + "=")).decode() == suffix + "="


def json_bytes(value):
    # Fixture writer only. No exchange canonicalization rule.
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


def strict_json(raw):
    def pairs(entries):
        result = {}
        for key, value in entries:
            need(key not in result)
            result[key] = value
        return result

    def integer(token):
        value = int(token)
        need(abs(value) <= 2**53 - 1)
        return value

    def forbidden(_):
        raise Hold("malformed")

    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=pairs, parse_int=integer,
                           parse_float=forbidden, parse_constant=forbidden)
        json.dumps(value, ensure_ascii=False).encode("utf-8")
        return value
    except (UnicodeError, ValueError, RecursionError) as error:
        if isinstance(error, Hold):
            raise
        raise Hold("malformed") from error


def ref_list(values):
    need(isinstance(values, list) and all(map(valid_id, values)))
    need(len(values) == len(set(values)))
    return values


def source_shape(source, legacy):
    need(isinstance(source, dict))
    locator = source.get("locator")
    if legacy and "location" in source:
        alias = source["location"]
        need(text(alias))
        need("locator" not in source or locator == alias, "ambiguous-locator")
        locator = alias
    elif "location" in source:
        raise Hold("malformed")
    need(text(locator) and source.get("access") in ("available", "limited", "restricted", "unknown"))


def edge_roles(doc):
    body = doc["body"]
    kind = doc["kind"]
    old = doc["profile"] == OLD
    need(all(key in body for key in FIELDS[kind].split()))
    if kind != "view":
        scope = body["scope"]
        need(text(scope) or isinstance(scope, dict))
    if "source" in body:
        source_shape(body["source"], old)
    if kind == "asset":
        need(text(body["title"]) and text(body["mediaType"]))
        return [(body["content"], "bytes")]
    if kind == "method":
        need(all(text(body[key]) for key in ("title", "input", "output")))
        need(isinstance(body["capabilities"], list) and all(map(text, body["capabilities"])))
        resources = body.get("resources", [])
        need(isinstance(resources, list) and all(map(text, resources)))
        return [(body["skill"], "bytes")]
    if kind == "review":
        outcome = body["outcome"]
        need(outcome in ("accept", "reject", "partial", "insufficient", "out-of-scope"))
        need(all(text(body[key]) for key in ("session", "dimension")), "review-label-shape")
        need(all(described(body[key]) for key in ("reporter", "independence", "runtime")),
             "review-attribution-shape")
        proof = ref_list(body["evidence"])
        need(outcome not in ("accept", "reject", "partial") or proof)
        if outcome == "partial" and not old:
            coverage = body.get("coverage")
            need(isinstance(coverage, dict) and set(coverage) == {"covered", "uncovered"} and
                 all(map(described, coverage.values())), "partial-coverage-shape")
        use = body.get("methodUse")
        if "methodUse" in body:
            need(use in proof)
        return [(body["target"], "record"), (body["method"], "record"),
                *[(ref, "record") for ref in ref_list(body["examined"])],
                *[(ref, "record" if ref == use else None) for ref in proof]]
    if kind == "challenge":
        need(text(body["reason"]))
        proof = ref_list(body["evidence"])
        if "witness" in body:
            need(body["witness"] in proof)
        return [(body["target"], "record"), *[(ref, None) for ref in proof]]
    if kind == "relation":
        predicate = body["predicate"]
        need(predicate in ("related", "equivalent", "corrects", "supplements", "supersedes"))
        proof = ref_list(body["evidence"])
        need(predicate == "related" or proof)
        return [(body["subject"], "record"), (body["object"], "record"), *[(ref, None) for ref in proof]]

    snapshot = ref_list(body["snapshot"])
    states = body["states"]
    need(isinstance(states, list) and all(isinstance(entry, dict) and entry.get("target") in snapshot
                                          and text(entry.get("state")) for entry in states))
    need(len({entry["target"] for entry in states}) == len(states))
    roles = [(body["policy"], "record"), *[(ref, "record") for ref in snapshot]]
    if old:
        return roles
    mode = body.get("mode")
    need(mode in ("declared", "replayable"))
    if mode == "declared":
        need("replay" not in body)
        return roles
    replay = body.get("replay")
    need(isinstance(replay, dict) and set(replay) == {"config", "initial", "challenges", "evaluator"})
    need(all(text(entry.get("reason")) for entry in states))
    return roles + [(ref, "bytes") for ref in replay.values()]


def parse_envelope(raw):
    doc = strict_json(raw)
    need(isinstance(doc, dict) and text(doc.get("profile")))
    need(doc["profile"] in (OLD, NEW), "unsupported-profile")
    need(isinstance(doc.get("kind"), str))
    need(doc["kind"] in KINDS, "unsupported-kind")
    need(set(doc) <= {"profile", "kind", "body", "requires", "extensions"} and isinstance(doc.get("body"), dict))
    declared = doc.get("requires", [])
    need(isinstance(declared, list))
    edges = {}
    for edge in declared:
        need(isinstance(edge, dict) and set(edge) == {"id", "kind"} and valid_id(edge["id"])
             and edge["kind"] in ("record", "bytes") and edge["id"] not in edges)
        edges[edge["id"]] = edge["kind"]
    for ref, role in edge_roles(doc):
        need(valid_id(ref) and ref in edges and (role is None or edges[ref] == role), "reference-shape")
    extensions = doc.get("extensions", {})
    need(isinstance(extensions, dict))
    for name, entry in extensions.items():
        need(":" in name and isinstance(entry, dict) and set(entry) == {"critical", "data"} and
             isinstance(entry["critical"], bool))
    return doc, edges


def table_qc(doc, raw, declaration):
    """An actual interpretation of W's synthetic CSV extension, only for this reader."""
    need(doc["kind"] == "asset" and doc["body"]["mediaType"] == "text/csv" and declaration ==
         {"unit": "ppm", "timeBasis": "UTC", "missing": "empty", "accepted": "A"}, "unsupported-critical")
    try:
        reader = csv.reader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True)
        need(next(reader) == ["time", "reading", "flag"], "unsupported-critical")
        counts = {"missing": 0, "accepted_nonmissing": 0}
        stamps = set()
        for stamp, reading, flag in reader:
            need(stamp.endswith("Z") and stamp not in stamps and flag in {"A", "R"}, "unsupported-critical")
            datetime.fromisoformat(stamp)
            stamps.add(stamp)
            if reading == "":
                counts["missing"] += 1
            else:
                need(Decimal(reading).is_finite(), "unsupported-critical")
                counts["accepted_nonmissing"] += flag == "A"
        return counts
    except (ValueError, InvalidOperation, StopIteration, csv.Error) as error:
        raise Hold("unsupported-critical") from error


class Resolver:
    def __init__(self, stores):
        self.stores = stores
        self.byte_cache = {}
        self.attempts = []

    def raw(self, ref, role="bytes"):
        need(valid_id(ref))
        if ref in self.byte_cache:
            return self.byte_cache[ref]
        bad = False
        for label, objects in self.stores:
            if ref not in objects:
                self.attempts.append((label, "missing"))
                continue
            value = objects[ref]
            if address(value) != ref:
                bad = True
                self.attempts.append((label, "integrity-error"))
                continue
            self.attempts.append((label, "verified-bytes"))
            self.byte_cache[ref] = value
            return value
        raise Hold("integrity-error" if bad else "unresolved")

    def record(self, ref, abilities=frozenset(), stack=()):
        need(len(stack) < 48, "resource-limit")
        need(ref not in stack, "cycle")
        doc, edges = parse_envelope(self.raw(ref, "record"))
        failures = []
        checked_extensions = {}
        for name, entry in doc.get("extensions", {}).items():
            if entry["critical"]:
                if name == QC and (QC, "1") in abilities:
                    checked_extensions[name] = entry["data"]
                else:
                    failures.append((ref, "interpretation", "unsupported-critical"))
        available = {}
        for target, role in edges.items():
            try:
                if role == "record":
                    self.record(target, abilities, stack + (ref,))
                else:
                    available[target] = self.raw(target, role)
            except Hold as error:
                failures.extend(error.failures or [(target, role, str(error))])
        if QC in checked_extensions:
            content = doc["body"].get("content")
            try:
                need(doc["kind"] == "asset", "unsupported-critical")
                need(content in available, "input-unavailable")
                table_qc(doc, available[content], checked_extensions[QC])
            except Hold as error:
                failures.append((ref, "interpretation", str(error)))
        if failures:
            raise Hold(failures[0][2], dict.fromkeys(failures))
        return doc


def interval(value):
    if not isinstance(value, dict) or set(value) != {"domain", "min", "max"} or value["domain"] != "integer":
        return None
    low, high = value["min"], value["max"]
    if not all(isinstance(x, str) and len(x) <= 60 and re.fullmatch(r"0|-?[1-9][0-9]*", x) for x in (low, high)):
        return None
    low, high = int(low), int(high)
    return (low, high) if low <= high else None


def contained(claim, capability):
    query, method = interval(claim), interval(capability)
    if query is None or method is None:
        return "undetermined"
    return "in-scope" if method[0] <= query[0] <= query[1] <= method[1] else "outside"


def relation_scope(reader, ref):
    """Only the toy integer interval is mechanically comparable."""
    relation = reader.record(ref)["body"]
    _, roles = parse_envelope(reader.raw(ref))
    scopes = [reader.record(r)["body"].get("scope") for r in (relation["subject"], relation["object"])]
    scopes.extend(reader.record(r)["body"].get("scope") if roles[r] == "record" else None
                  for r in relation["evidence"])
    results = [contained(relation["scope"], scope) for scope in scopes]
    return "outside" if "outside" in results else "undetermined" if "undetermined" in results else "in-scope"


def discover(reader, refs, task_scope, resources=frozenset()):
    """The catalogue does not certify suitability or allow execution."""
    matches = []
    for ref in refs:
        try:
            doc, _ = parse_envelope(reader.raw(ref))
            need(doc["kind"] == "method", "unexpected-record-kind")
        except Hold as error:
            matches.append({"method": ref, "closure": str(error), "eligibility": "not-evaluated"})
            continue
        body = doc["body"]
        compatibility = contained(task_scope, body["scope"])
        if compatibility != "in-scope" and body["scope"] != task_scope:
            continue
        try:
            reader.record(ref)
        except Hold as error:
            matches.append({"method": ref, "closure": str(error), "eligibility": "not-evaluated"})
            continue
        needed = body.get("resources")
        ready = ("resource-unknown" if needed is None else
                 "resource-unavailable" if not set(needed) <= resources else
                 "in-scope-for-fixture" if compatibility == "in-scope" else "scope-label-match")
        matches.append({"method": ref, "skill": body["skill"], "closure": "verified", "eligibility": ready,
                        "actual_use": "not-established"})
    return matches


def record_layers(reader, ref, abilities=frozenset()):
    result = dict.fromkeys(("bytes", "structure", "dependencies", "interpretation"), "not-evaluated")
    try:
        raw = reader.raw(ref, "record")
        result["bytes"] = "verified"
        parse_envelope(raw)
        result["structure"] = "verified"
        reader.record(ref, abilities)
        result["dependencies"] = result["interpretation"] = "verified"
    except Hold as error:
        if result["structure"] == "verified":
            findings = error.failures or ((ref, "record", str(error)),)
            dependencies = [code for origin, role, code in findings if origin != ref or role != "interpretation"]
            interpretations = [code for _, role, code in findings if role == "interpretation"]
            result["dependencies"] = dependencies[0] if dependencies else "verified"
            if "unsupported-critical" in interpretations:
                result["interpretation"] = "unsupported-critical"
            elif interpretations:
                result["interpretation"] = interpretations[0]
            result["blockers"] = findings
        elif result["bytes"] == "verified":
            result["structure"] = str(error)
        else:
            result["bytes"] = str(error)
    return result


def layers(reader, ref, checked_use=frozenset(), local_accept=frozenset()):
    result = record_layers(reader, ref)
    result.update(dict.fromkeys(("applicability", "verification", "adoption"), "not-evaluated"))
    if result["interpretation"] != "verified":
        return result
    review, _ = parse_envelope(reader.raw(ref, "record"))
    need(review["kind"] == "review")
    body = review["body"]
    method = reader.record(body["method"])
    target = reader.record(body["target"])
    if method["kind"] != "method":
        result["dependencies"] = "unexpected-record-kind"
        result["interpretation"] = "not-evaluated"
        return result
    result["applicability"] = contained(body["scope"], method["body"]["scope"])
    target_scope = contained(body["scope"], target["body"].get("scope"))
    if target_scope == "outside":
        result["applicability"] = "outside"
    elif target_scope == "undetermined" and result["applicability"] == "in-scope":
        result["applicability"] = "undetermined"
    use = body.get("methodUse")
    result["verification"] = "not-established"
    if use in checked_use and result["applicability"] == "in-scope":
        proof = reader.record(use)
        try:
            used = strict_json(reader.raw(proof["body"]["content"])) if proof["kind"] == "asset" else None
        except Hold:
            used = None
        if used == {"method": body["method"], "target": body["target"], "scope": body["scope"]}:
            result["verification"] = "checked-for-fixture"
    result["adoption"] = ("adopted-for-fixture" if ref in local_accept and body["outcome"] == "accept"
                          and result["verification"] == "checked-for-fixture" else "not-adopted")
    return result


def interpreter_descriptor():
    return json_bytes({"language": platform.python_implementation(), "version": platform.python_version(),
                       "semantics": "p1c-local-toy-evaluator/1", "source": address(Path(__file__).read_bytes())})


def probation_spec():
    return Path(__file__).with_name("probation-1.md").read_bytes()


def replay_view(reader, ref):
    doc = reader.record(ref)
    need(doc["kind"] == "view")
    body = doc["body"]
    if doc["profile"] == OLD or body["mode"] == "declared":
        return {"replay": "declared-only"}
    captured = body["replay"]
    evaluator = reader.raw(captured["evaluator"])
    policy = reader.record(body["policy"])
    need(policy["kind"] == "asset", "evaluator-unavailable")
    strategy = strict_json(reader.raw(policy["body"]["content"]))
    if strategy == {"strategy": "probation/1"}:
        need(evaluator == probation_spec(), "evaluator-unavailable")
        adopted_reason, pending_reason = "initial", "no-initial-adoption"
    else:
        need(strategy == {"strategy": "toy-scoped-counterexample/1"}
             and evaluator == interpreter_descriptor(), "evaluator-unavailable")
        adopted_reason, pending_reason = "listed-in-initial-set", "not-in-initial-set"
    config = strict_json(reader.raw(captured["config"]))
    need(config in ({"onMissingAdoption": "candidate"}, {"onMissingAdoption": "waiting"}))
    initial = set(ref_list(strict_json(reader.raw(captured["initial"]))))
    applied = set(ref_list(strict_json(reader.raw(captured["challenges"]))))
    snapshot = set(body["snapshot"])
    need(initial | applied <= snapshot, "snapshot-mismatch")
    challenged = set()
    premise_map = {}

    def bind_state(ref):
        if ref in premise_map:
            return
        need(ref in snapshot, "snapshot-mismatch")
        record, roles = parse_envelope(reader.raw(ref, "record"))
        need(record["kind"] == "asset", "snapshot-mismatch")
        premise_map[ref] = [dep for dep, role in roles.items() if role == "record"]
        for dependency in premise_map[ref]:
            bind_state(dependency)

    for target in initial | {entry["target"] for entry in body["states"]}:
        bind_state(target)
    for challenge_id in applied:
        challenge = reader.record(challenge_id)
        need(challenge["kind"] == "challenge")
        attempt = challenge["body"]
        target = attempt["target"]
        need("witness" in attempt, "snapshot-mismatch")
        bind_state(target)
        scope = interval(reader.record(target)["body"]["scope"])
        raw = reader.raw(attempt["witness"])
        if strategy == {"strategy": "probation/1"}:
            if raw != b"0\n":
                continue
            n = 0
        else:
            token = raw.strip()
            need(re.fullmatch(rb"-?[0-9]{1,20}", token))
            n = int(token)
        need(scope is not None)
        if scope[0] <= n <= scope[1] and n * n < 1:
            challenged.add(target)

    def select(obj_id):
        if obj_id in challenged:
            return "challenged", "in-domain-witness"
        if any(select(dep)[0] != "adopted" for dep in premise_map[obj_id]):
            return "blocked", "hard-prerequisite"
        if obj_id in initial:
            return "adopted", adopted_reason
        return config["onMissingAdoption"], pending_reason

    actual = [{"target": entry["target"], "state": state, "reason": reason}
              for entry in body["states"] for state, reason in [select(entry["target"])]]
    expected = [{key: entry[key] for key in ("target", "state", "reason")} for entry in body["states"]]
    return {"replay": "match" if actual == expected else "mismatch", "states": actual}


def replay_outcome(reader, ref):
    try:
        return replay_view(reader, ref)
    except Hold as error:
        return {"replay": "cannot-replay", "reason": str(error), "blockers": error.failures}
