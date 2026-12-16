#!/usr/bin/env python3
"""Read-only KDE Neon consumer check for the pinned BDFS target profile."""
import argparse
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--schema", type=Path, required=True)
    parser.add_argument("--profile", type=Path, required=True)
    args = parser.parse_args()
    try:
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
        profile = json.loads(args.profile.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        errors = sorted(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(profile),
                        key=lambda e: list(map(str, e.path)))
        if errors:
            for error in errors:
                print(f"{'/'.join(map(str, error.path)) or '$'}: {error.message}", file=sys.stderr)
            return 1
        if profile["distribution"] != "kde-neon":
            raise ValueError("profile distribution must remain kde-neon")
        if profile["base_distribution"] != "ubuntu" or not profile["base_release"]:
            raise ValueError("KDE Neon profile must declare its actual Ubuntu base")
        if profile["edition"] not in {"user", "testing", "developer-stable", "developer-unstable"}:
            raise ValueError("unsupported or missing KDE Neon edition")
        print("valid KDE Neon target profile: edition and Ubuntu base remain explicit")
        print(f"support={profile['support']['state']}; no edition build, APT activation or package operation performed")
        return 0
    except (OSError, json.JSONDecodeError, KeyError, ValueError) as exc:
        print(f"input error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
