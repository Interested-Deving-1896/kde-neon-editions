#!/usr/bin/env python3
"""Validate the shared KDE Neon APT catalog and all maintained edition mappings."""
from pathlib import Path
import json
import sys

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "repositories/apt-repositories.yml"
SCHEMA = ROOT / "repositories/schemas/apt-repository-catalog-v1.schema.json"
MANIFESTS = {
    "user": ROOT / "neon-user/manifests/user.yaml",
    "testing": ROOT / "neon-testing/manifests/testing.yaml",
    "developer-stable": ROOT / "neon-developer-stable/manifests/developer-stable.yaml",
    "developer-unstable": ROOT / "neon-developer-unstable/manifests/developer-unstable.yaml",
}


def load_yaml(path):
    with path.open(encoding="utf-8") as stream:
        value = yaml.safe_load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return value


def main():
    catalog = load_yaml(CATALOG)
    with SCHEMA.open(encoding="utf-8") as stream:
        schema = json.load(stream)
    Draft202012Validator.check_schema(schema)
    errors = sorted(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(catalog),
        key=lambda error: (list(map(str, error.absolute_path)), error.message),
    )
    if errors:
        for error in errors:
            location = "/".join(map(str, error.absolute_path)) or "<root>"
            print(f"SCHEMA {location}: {error.message}", file=sys.stderr)
        raise ValueError(f"{len(errors)} JSON Schema validation error(s)")

    repositories = catalog["repositories"]
    by_id = {item["id"]: item for item in repositories}
    if len(by_id) != len(repositories):
        raise ValueError("duplicate repository IDs")
    profiles = catalog["edition_profiles"]
    if set(profiles) != set(MANIFESTS):
        raise ValueError("catalog must map exactly four editions")

    for edition, path in MANIFESTS.items():
        manifest = load_yaml(path)
        profile = profiles[edition]
        expected = (manifest.get("upstream_branch"), manifest.get("ubuntu_series"), manifest.get("neon_archive"))
        actual = (profile["upstream_branch"], profile["ubuntu_series"], profile["archive_uri"])
        if expected != actual:
            raise ValueError(f"{edition}: catalog/profile drift")
        for repository_id in profile["repository_ids"]:
            repository = by_id[repository_id]
            if edition not in repository["editions"]:
                raise ValueError(f"{edition}: incompatible repository mapping {repository_id}")

    for repository in repositories:
        rid = repository["id"]
        if repository["trust"] != "unknown":
            raise ValueError(f"{rid}: trust cannot be elevated without signature verification")
        if repository["optional"] and repository["enabled_by_default"]:
            raise ValueError(f"{rid}: optional source must be disabled by default")
    audit = catalog["mirror_audit"]
    if audit["user_fork_status"] == "synchronized" and audit["canonical_upstream_commit"] != audit["user_fork_commit"]:
        raise ValueError("user fork is marked synchronized but its pinned commit differs from canonical upstream")
    if audit["gitlab_mirror_behind_by"] > 0 and audit["gitlab_mirror_status"] != "stale":
        raise ValueError("GitLab mirror has upstream commits missing but is not marked stale")
    if audit["gitlab_mirror_behind_by"] == 0 and audit["gitlab_mirror_status"] == "stale":
        raise ValueError("GitLab mirror is marked stale despite zero commits behind")
    if audit["gitlab_mirror_behind_by"] > 0 and not audit["gitlab_mirror_changed_files"]:
        raise ValueError("GitLab mirror drift must include the observed changed-file list")
    print(f"JSON Schema and edition validation passed: {len(repositories)} sources, {len(MANIFESTS)} editions; mirror audit consistent")


if __name__ == "__main__":
    try:
        main()
    except (OSError, json.JSONDecodeError, yaml.YAMLError, ValueError, KeyError, TypeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
