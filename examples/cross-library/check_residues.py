"""Emit the four engineering-fixture inputs and remainders."""
import json


if __name__ == "__main__":
    cases = [{"n": n, "modulus": 4, "remainder": n * (n + 1) % 4} for n in range(4)]
    print(json.dumps({"cases": cases, "witness": cases[1]}, sort_keys=True))
