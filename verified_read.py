"""Local, byte-first entry for an acceptance catalog. It does not interpret records."""
import argparse
from base64 import urlsafe_b64decode, urlsafe_b64encode
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import sys


PREFIX = "ni:///sha-256;"


def os_reason(error):
    if isinstance(error, PermissionError):
        return "permission-denied"
    if isinstance(error, (FileNotFoundError, NotADirectoryError)):
        return "not-found"
    return "unavailable"


def read_index(path):
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate index key")
            result[key] = value
        return result

    index = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
    if not isinstance(index, dict) or not isinstance(index.get("locators"), dict):
        raise ValueError("invalid index")
    return index


def exact_digest(ni):
    suffix = ni.removeprefix(PREFIX)
    if not ni.startswith(PREFIX) or not re.fullmatch(r"[A-Za-z0-9_-]{43}", suffix):
        raise ValueError("invalid-ni")
    raw = urlsafe_b64decode(suffix + "=")
    if urlsafe_b64encode(raw).decode() != suffix + "=":
        raise ValueError("noncanonical-ni")
    return raw


def contained_path(root, value):
    rel = PurePosixPath(value)
    if (not value or rel.is_absolute() or value != rel.as_posix() or ".." in rel.parts
            or any(char in value for char in "\\:")):
        raise ValueError("unsafe-path")
    path = (root / value).resolve()
    if not path.is_relative_to(root):
        raise ValueError("unsafe-path")
    return path


def fetch(catalog, ni, *, receipt=None, role=None, index=None):
    if receipt is None:
        def receipt(value):
            print(json.dumps(value), file=sys.stderr)

    digest = exact_digest(ni)
    entry = (index if index is not None else read_index(catalog))["locators"].get(ni)
    if entry is None:
        receipt({"receipt": "not-listed"})
        raise ValueError("unresolved")
    if role is not None and entry.get("kind") not in (None, role):
        receipt({"receipt": "directory-role-conflict", "requires_role": role})
    paths = entry.get("paths")
    if paths is None:
        paths = [entry["path"]]
    if not isinstance(paths, list) or not paths or not all(isinstance(path, str) for path in paths):
        raise ValueError("invalid-paths")
    root = catalog.parent.resolve()
    bad_digest = False
    for attempt, relative in enumerate(paths, 1):
        try:
            path = contained_path(root, relative)
            with path.open("rb") as file:
                data = file.read(8 * 1024 * 1024 + 1)
        except OSError as error:
            receipt({"attempt": attempt, "receipt": os_reason(error)})
            continue
        except ValueError:
            receipt({"attempt": attempt, "receipt": "unsafe-path"})
            continue
        if len(data) > 8 * 1024 * 1024:
            receipt({"attempt": attempt, "receipt": "unavailable", "reason": "resource-limit"})
            continue
        if sha256(data).digest() == digest:
            receipt({"attempt": attempt, "receipt": "verified-bytes", "ni": ni})
            return data
        bad_digest = True
        receipt({"attempt": attempt, "receipt": "integrity-error"})
    raise ValueError("integrity-error" if bad_digest else "unresolved")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, required=True)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List untrusted discovery pointers")
    read = commands.add_parser("read", help="Return original bytes only after NI verification")
    read.add_argument("ni")
    args = parser.parse_args()
    try:
        if args.command == "list":
            print(json.dumps({"catalog_hints": read_index(args.catalog).get("entry", [])}, ensure_ascii=False))
        else:
            sys.stdout.buffer.write(fetch(args.catalog, args.ni))
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as error:
        allowed = {"invalid-ni", "noncanonical-ni", "integrity-error", "unresolved", "invalid-paths"}
        reason = str(error) if str(error) in allowed else "invalid-catalog"
        if isinstance(error, OSError):
            reason = os_reason(error)
        print(json.dumps({"hold": reason}), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
