#!/usr/bin/env python3
"""Emit a provider-neutral AIE target request for a KDE Neon ISO build."""
from __future__ import annotations

import argparse
import json
import re
import sys

EDITIONS = ("user", "testing", "developer-stable", "developer-unstable")
COMMIT_RE = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
DIGEST_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
SERIES_RE = re.compile(r"^[a-z][a-z0-9.-]{1,31}$")
VERSION_RE = re.compile(r"^[0-9]+\.[0-9]+$")


def build_target(edition: str, ubuntu_series: str, ubuntu_version: str,
                 source_commit: str, source_digest: str) -> dict:
    if edition not in EDITIONS:
        raise ValueError(f"unsupported KDE Neon edition: {edition}")
    if not SERIES_RE.fullmatch(ubuntu_series):
        raise ValueError("invalid Ubuntu series")
    if not VERSION_RE.fullmatch(ubuntu_version):
        raise ValueError("invalid Ubuntu version")
    if not COMMIT_RE.fullmatch(source_commit):
        raise ValueError("source commit must be a full 40- or 64-character Git object ID")
    if not DIGEST_RE.fullmatch(source_digest):
        raise ValueError("source digest must be sha256 followed by 64 lowercase hex characters")

    return {
        "schema_version": 1,
        "target_id": f"kde-neon-{edition}-{ubuntu_series}-amd64",
        "os": {"id": "ubuntu", "version": ubuntu_version},
        "architecture": "x86_64",
        "abi": "gnu",
        "libc": {"name": "glibc"},
        "userspace": {"provider": "bdfs", "id": f"ubuntu-{ubuntu_series}"},
        "execution_mode": "virtual_machine",
        "required_capabilities": ["chroot", "live-build", "loop_devices"],
        "resources": {"cpu": 4, "memory_mib": 8192, "disk_gib": 40},
        "provenance": {
            "source_repository": "Interested-Deving-1896/kde-neon-editions",
            "source_commit": source_commit,
            "source_digest": source_digest,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edition", required=True, choices=EDITIONS)
    parser.add_argument("--ubuntu-series", required=True)
    parser.add_argument("--ubuntu-version", required=True)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--source-digest", required=True)
    args = parser.parse_args()
    try:
        target = build_target(args.edition, args.ubuntu_series, args.ubuntu_version,
                              args.source_commit, args.source_digest)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    json.dump(target, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
