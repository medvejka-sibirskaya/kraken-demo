"""Offline demonstration on the two bundled fictional configs."""
import argparse
import json
import sys
from pathlib import Path


def review(config):
    if not isinstance(config, dict) or type(config.get("debug")) is not bool:
        raise ValueError("'debug' must be a JSON boolean")
    return config["debug"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample", choices=("before", "after"))
    args = parser.parse_args()
    name = "fixtures/" + args.sample + ".json"
    try:
        raw = (Path(__file__).resolve().parent / name).read_text(encoding="utf-8-sig")
        finding = review(json.loads(raw))
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if finding:
        print(f"DEMO-001 | OPEN | {name}: debug = true")
        print("Recommendation: set debug to false in the release config.")
        print("Findings: 1")
        return 1
    print(f"DEMO-001 | RESOLVED | {name}: debug = false")
    print("Findings: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
