"""Build synthetic A0, B0, A1 Git histories and attachment handoffs in a new directory."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from ans import save
from candidate import NEW, address, json_bytes, strict_json
from handoff import utc_now
from review_lookup import CONNECTIONS, WORK_FORMAT, WORK_MEDIA

SCOPE = "Synthetic transport fixture; integer residues only"


def git_raw(repo, *command):
    env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_TERMINAL_PROMPT="0", GIT_AUTHOR_NAME="ANS synthetic fixture",
               GIT_COMMITTER_NAME="ANS synthetic fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
               GIT_COMMITTER_EMAIL="fixture@example.invalid")
    return subprocess.run(["git", "-C", str(repo), *command], env=env, check=True,
                          capture_output=True, timeout=45).stdout


def git(repo, *command):
    return git_raw(repo, *command).decode().strip()


def python_step(*args):
    return subprocess.run([sys.executable, "-B", *map(str, args)], cwd=ROOT, check=True,
                          capture_output=True, timeout=90).stdout


def write(repo, path, payload):
    file = repo / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_bytes(payload.encode() if isinstance(payload, str) else payload)


def artifact(repo, name, kind, body, required=(), data=None):
    edges = [{"id": ref, "kind": role} for ref, role in dict.fromkeys(required)]
    return save(repo, name, {"profile": NEW, "kind": kind, "body": body, "requires": edges}, data)


def asset(repo, name, payload, *, extra=(), media="text/plain"):
    raw = payload.encode() if isinstance(payload, str) else payload
    body = {"title": name, "scope": SCOPE, "content": address(raw), "mediaType": media,
            "source": {"locator": "synthetic:ans-cross-library/" + name, "access": "available"}}
    return artifact(repo, name, "asset", body, [*extra, (address(raw), "bytes")], raw)


def view(repo, name, policy, targets, issuer):
    body = {"policy": policy, "snapshot": list(targets), "mode": "declared", "issuer": issuer,
            "states": [{"target": target, "state": state, "reason": reason}
                       for target, (state, reason) in targets.items()]}
    return artifact(repo, name, "view", body, [(ref, "record") for ref in (policy, *targets)])


def discover(repo):
    raw = (repo / "catalog.json").read_bytes()
    write(repo, "discovery.json", json_bytes({"layout": "ans-local-discovery/0.1",
          "catalogs": [{"path": "catalog.json", "sha256": sha256(raw).hexdigest()}]}))


def freeze(repo, name, bundle, commit_message):
    discover(repo)
    git(repo, "add", "--all")
    git(repo, "-c", "core.hooksPath=.git/no-hooks", "commit", "-m", commit_message)
    commit = git(repo, "rev-parse", "HEAD")
    git(repo, "tag", name, commit)
    git(repo, "bundle", "create", bundle, "refs/heads/main", "refs/tags/" + name)
    return commit


def describe(bundle, commit, targets, label):
    args = [ROOT / "handoff.py", "describe", bundle, "--id", label, "--commit", commit,
            "--ref", "refs/heads/main", "--catalog", "catalog.json", "--scope", SCOPE,
            "--access", "limited", "--access-note", "Local demo only; receiver supplies the allowed file."]
    for target in targets:
        args.extend(("--record", target))
    return python_step(*args)


def connection(repo, label, metadata):
    path = "incoming/" + label + ".json"
    write(repo, path, metadata)
    write(repo, "collaboration.json", json_bytes({"format": CONNECTIONS,
          "peers": [{"input": label, "handoff": path}],
          "leads": [{"kind": "issue", "note": "Synthetic text-only lead; no catalog bytes."}]}))


def setup(repo):
    repo.mkdir()
    git(repo, "init", "--initial-branch=main", "--template=")
    write(repo, ".gitattributes", "* -text\n")
    write(repo, "LICENSE.md", "Synthetic data and generated records are CC0 1.0.\n"
          "The embedded check_residues.py bytes are MIT (see LICENSE-MIT).\n"
          "No scientific claim, institutional judgment or independently dispatched model is represented.\n"
          "https://creativecommons.org/publicdomain/zero/1.0/\n")


def build(destination):
    out = destination.absolute()
    out.mkdir(parents=True)
    a, b = out / "A", out / "B"
    bundles = {key: out / (key + ".bundle") for key in ("A0", "B0", "A1")}
    setup(a)
    write(a, "README.md", "# A0 synthetic integer catalog\n\n"
          "Current entry: [discovery](discovery.json) and [handoff](HANDOFF.md).\n")
    write(a, "HANDOFF.md", "# A0 handoff\n\nInitial fixture. No external review listed at this snapshot.\n")
    original = asset(a, "divisibility-by-four", "Fixture assertion: n(n+1) is divisible by 4 for every integer n.\n")
    policy_a = asset(a, "a-policy", "A local synthetic policy keeps earlier claims as history and pending results apart.\n")
    a0 = freeze(a, "A0", bundles["A0"], "A0: synthetic claim and policy")
    a0_desc = describe(bundles["A0"], a0, (original,), "claim-a0")
    write(out, "A0.handoff.json", a0_desc)

    # B starts at its own Git root. Read the claim from the advertised A0 commit before using it.
    setup(b)
    a_catalog = strict_json(git_raw(a, "show", a0 + ":catalog.json"))
    location = a_catalog["locators"][original]["path"]
    original_raw = git_raw(a, "show", a0 + ":" + location)
    assert address(original_raw) == original
    record = strict_json(original_raw)
    content = record["body"]["content"]
    payload_location = a_catalog["locators"][content]["path"]
    claim = git_raw(a, "show", a0 + ":" + payload_location)
    assert address(claim) == content and b"divisible by 4 for every integer" in claim
    connection(b, "claim-a0", a0_desc)
    write(b, "README.md", "# B0 synthetic review catalog\n\n"
          "See [discovery](discovery.json) and [handoff](HANDOFF.md). Supply A0 to check the target closure.\n")
    skill = (b"---\nname: residue-witness\ndescription: Verify a synthetic integer divisibility witness.\n---\n\n"
             b"Evaluate n(n+1) mod m for the recorded n and modulus. Report the tested scope.\n")
    script_path = ROOT / "examples/cross-library/check_residues.py"
    script_raw = script_path.read_bytes()
    script = asset(b, "residue-script", script_raw, media="text/x-python")
    write(b, "LICENSE-MIT", (ROOT / "LICENSE-MIT").read_bytes())
    method = artifact(b, "residue-witness", "method",
                      {"title": "Check integer residue", "scope": SCOPE, "skill": address(skill),
                       "capabilities": ["integer arithmetic"], "input": "integer n and positive modulus m",
                       "output": "integer remainder and checked scope"}, [(address(skill), "bytes"), (script, "record")], skill)
    captured = python_step(script_path)
    assert strict_json(captured)["witness"] == {"n": 1, "modulus": 4, "remainder": 2}
    result = asset(b, "residue-run", captured, extra=[(script, "record")], media="application/json")
    work = asset(b, "b-work-receipt", json_bytes({
        "format": WORK_FORMAT,
        "covers": [{"ni": ni, "role": "generated-here", "scope": SCOPE} for ni in (method, result)],
        "actor": {"attribution": "ANS synthetic fixture builder", "basis": "runner-observed",
                  "model": None, "model_configuration": None, "session": None,
                  "runtime": platform.python_implementation() + " " + platform.python_version()},
        "relationship": "Separate Git root for a technical exercise; same generator and control.",
        "inputs": [{"ni": original, "role": "claim checked", "status": "checked", "snapshot": a0}],
        "method": {"record": method, "skill": address(skill)},
        "runs": [{"action": "python -B examples/cross-library/check_residues.py", "status": "ran",
                  "time_utc": utc_now(), "script": script, "exit": 0, "result": result}],
        "rights_and_limits": "CC0 fixture data. Finite literal cases; no model invocation or general proof.",
    }), extra=[(method, "record"), (result, "record"), (address(skill), "bytes"),
                 (script, "record"), (original, "record")],
                 media=WORK_MEDIA)
    review = artifact(b, "b-bounded-review", "review",
                      {"target": original, "scope": SCOPE, "dimension": "synthetic residue check",
                       "outcome": "partial", "coverage": {"covered": "n=0..3, witness n=1",
                                                         "uncovered": "other moduli and proof methods"},
                       "method": method, "examined": [original], "evidence": [result, work], "methodUse": work,
                       "reporter": "synthetic fixture B", "session": "synthetic-build",
                       "independence": "separate Git root; same program and controller",
                       "runtime": "integer arithmetic in demo builder"},
                      [(ni, "record") for ni in (original, method, result, work)])
    dissent = artifact(b, "b-unestablished-rerun", "review",
                       {"target": original, "scope": SCOPE + "; independent rerun requested",
                        "dimension": "synthetic residue check", "outcome": "insufficient",
                        "method": method, "examined": [original], "evidence": [],
                        "reporter": "synthetic fixture B alternate policy",
                        "session": "synthetic-build", "independence": "same generator, no separate rerun",
                        "runtime": "independent rerun not performed"},
                       [(ni, "record") for ni in (original, method)])
    challenge = artifact(b, "b-witness-challenge", "challenge",
                         {"target": original, "scope": SCOPE, "reason": "n=1 has remainder 2 modulo 4",
                          "evidence": [result], "witness": result, "method": method},
                         [(ni, "record") for ni in (original, method, result)])
    relation = artifact(b, "b-evidence-link", "relation",
                        {"subject": result, "object": original, "predicate": "supplements", "scope": SCOPE,
                         "evidence": [result, method]}, [(ni, "record") for ni in (result, original, method)])
    policy_b = asset(b, "b-policy", "B local fixture policy marks the tested claim rejected in this scope.\n")
    b_view = view(b, "b-declaration", policy_b, {original: ("rejected", "Finite witness n=1.")}, "B fixture")
    write(b, "HANDOFF.md", "# B0 notice\n\nTarget: " + original + "\n\nReview: " + review
          + "\n\nWitness: " + result + "\n\nUse the separately generated B0 exact handoff for transport.\n")
    b0 = freeze(b, "B0", bundles["B0"], "B0: synthetic review, witness and local declaration")
    b0_desc = describe(bundles["B0"], b0, (review, result, challenge), "review-b0")
    write(out, "B0.handoff.json", b0_desc)

    write(a, "history/A0/HANDOFF.md", (a / "HANDOFF.md").read_bytes())
    write(a, "README.md", "# A current synthetic integer catalog\n\n"
          "Current: [discovery](discovery.json), [handoff](HANDOFF.md), [known review connection](collaboration.json).\n\n"
          "Historical: [A0 handoff](history/A0/HANDOFF.md), Git tag A0.\n")
    write(a, "HANDOFF.md", "# A1 receipt and revision\n\n"
          "B0 is linked for discovery. A did not adopt B's review as a local verdict.\n"
          "The revised candidate is retained separately from the earlier claim.\n")
    connection(a, "review-b0", b0_desc)
    revision = asset(a, "divisibility-by-two", "Fixture revision: one of two consecutive integers is even.\n")
    correction = artifact(a, "a-correction", "relation",
                          {"subject": revision, "object": original, "predicate": "corrects",
                           "scope": SCOPE, "evidence": [challenge]},
                          [(ni, "record") for ni in (revision, original, challenge)])
    a_view = view(a, "a-declaration", policy_a,
                  {original: ("withdrawn", "The old claim is kept for historical access."),
                   revision: ("candidate", "The revision has a fresh identity."),
                   review: ("not-adopted", "The external review remains independently accessible.")}, "A fixture")
    a1 = freeze(a, "A1", bundles["A1"], "A1: connect B0 without adopting it, preserve and revise")
    write(out, "A1.handoff.json", describe(bundles["A1"], a1, (revision, correction, a_view), "revision-a1"))
    summary = {"commits": {"A0": a0, "B0": b0, "A1": a1}, "target": original, "revision": revision,
               "method": method, "skill": address(skill), "script": script, "result": result, "work": work, "review": review,
               "challenge": challenge, "dissent": dissent, "relation": relation, "correction": correction,
               "views": [a_view, b_view],
               "scope": "synthetic engineering exercise only"}
    write(out, "trial.json", json_bytes(summary))
    print(json_bytes(summary).decode(), end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New directory for the three bundles and two Git roots")
    build(parser.parse_args().destination)
