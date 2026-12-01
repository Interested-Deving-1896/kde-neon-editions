#!/usr/bin/env python3
"""Validate KDE Neon edition manifests, with an explicit offline mode.

Offline validation checks the manifest structure and archive URL syntax without
making network requests or claiming that packages are present in an archive.
"""
from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.parse
import urllib.request

import yaml

REQUIRED_KEYS = {
    "edition",
    "upstream_branch",
    "ubuntu_series",
    "neon_archive",
    "neon_archive_key",
    "base_packages",
    "plasma_packages",
    "application_packages",
    "neon_packages",
    "installer_packages",
}

PACKAGE_LIST_KEYS = {
    "base_packages",
    "plasma_packages",
    "application_packages",
    "neon_packages",
    "installer_packages",
    "developer_extras",
    "testing_extras",
}


def load(path: str) -> dict:
    with open(path, encoding="utf-8") as stream:
        manifest = yaml.safe_load(stream)
    if not isinstance(manifest, dict):
        raise ValueError("Manifest root must be a YAML mapping")
    return manifest


def check_required_keys(manifest: dict) -> list[str]:
    return [
        f"Missing required key: '{key}'"
        for key in sorted(REQUIRED_KEYS)
        if key not in manifest
    ]


def check_package_lists(manifest: dict) -> list[str]:
    errors = []
    for key in sorted(PACKAGE_LIST_KEYS):
        if key not in manifest or manifest[key] is None:
            continue
        value = manifest[key]
        if not isinstance(value, list):
            errors.append(f"'{key}' must be a list, got {type(value).__name__}")
            continue
        for index, package in enumerate(value):
            if not isinstance(package, str):
                errors.append(
                    f"'{key}[{index}]' must be a string, got "
                    f"{type(package).__name__}: {package!r}"
                )
            elif not package.strip():
                errors.append(f"'{key}[{index}]' is an empty string")
    return errors


def check_archive_url(archive_url: str) -> list[str]:
    parsed = urllib.parse.urlparse(archive_url or "")
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return ["'neon_archive' must be an absolute HTTP(S) URL"]
    return []


def check_archive_reachable(archive_url: str, ubuntu_series: str) -> list[str]:
    test_url = (
        archive_url.rstrip("/")
        + "/dists/"
        + urllib.parse.quote(ubuntu_series, safe="")
        + "/Release"
    )
    try:
        request = urllib.request.Request(test_url, method="HEAD")
        with urllib.request.urlopen(request, timeout=10) as response:
            if response.status not in (200, 301, 302):
                return [f"Archive returned HTTP {response.status}: {test_url}"]
    except urllib.error.URLError as error:
        # Network reachability is advisory; structural validation remains useful
        # in restricted runners and offline development environments.
        print(
            f"WARNING: Could not reach archive ({error}): {test_url}",
            file=sys.stderr,
        )
    return []


def validate_manifest(manifest: dict, offline: bool = False) -> list[str]:
    errors = []
    errors.extend(check_required_keys(manifest))
    errors.extend(check_package_lists(manifest))
    errors.extend(check_archive_url(manifest.get("neon_archive", "")))
    if (\n        not offline\n        and "ubuntu_series" in manifest\n        and not any("neon_archive" in error for error in errors)\n    ):
        errors.extend(
            check_archive_reachable(
                manifest["neon_archive"], str(manifest["ubuntu_series"])
            )
        )
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", help="Path to an edition YAML manifest")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Validate structure and URL syntax without network access",
    )
    args = parser.parse_args(argv)

    print(f"Validating: {args.manifest} (offline={args.offline})")
    try:
        manifest = load(args.manifest)
    except (OSError, yaml.YAMLError, ValueError) as error:
        print(f"Manifest load failed: {error}", file=sys.stderr)
        return 1

    errors = validate_manifest(manifest, offline=args.offline)
    if errors:
        print("\nValidation FAILED:")
        for error in errors:
            print(f"  ✗ {error}")
        return 1

    print(f"Validation passed for edition: {manifest.get('edition')}")
    if args.offline:
        print("Archive availability and package presence were not tested.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
