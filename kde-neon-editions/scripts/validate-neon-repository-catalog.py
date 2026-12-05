#!/usr/bin/env python3
"""Validate catalog mappings against all maintained KDE Neon manifests."""
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "repositories/apt-repositories.yml"
MANIFESTS = {
    "user": ROOT / "neon-user/manifests/user.yaml",
    "testing": ROOT / "neon-testing/manifests/testing.yaml",
    "developer-stable": ROOT / "neon-developer-stable/manifests/developer-stable.yaml",
    "developer-unstable": ROOT / "neon-developer-unstable/manifests/developer-unstable.yaml",
}

def load(path):
    with path.open(encoding="utf-8") as stream:
        value = yaml.safe_load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return value

def main():
    catalog = load(CATALOG)
    repositories = catalog.get("repositories", [])
    ids = [item.get("id") for item in repositories]
    if catalog.get("schema_version") != 1 or catalog.get("catalog_id") != "kde-neon-apt-repositories":
        raise ValueError("invalid catalog identity")
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate repository IDs")
    by_id = {item["id"]: item for item in repositories}
    profiles = catalog.get("edition_profiles", {})
    if set(profiles) != set(MANIFESTS):
        raise ValueError("catalog must map exactly four editions")
    for edition, path in MANIFESTS.items():
        manifest = load(path)
        profile = profiles[edition]
        expected = (manifest.get("upstream_branch"), manifest.get("ubuntu_series"), manifest.get("neon_archive"))
        actual = (profile.get("upstream_branch"), profile.get("ubuntu_series"), profile.get("archive_uri"))
        if expected != actual:
            raise ValueError(f"{edition}: catalog/profile drift")
        for repository_id in profile.get("repository_ids", []):
            repository = by_id.get(repository_id)
            if repository is None or edition not in repository.get("editions", []):
                raise ValueError(f"{edition}: invalid repository mapping {repository_id}")
    for repository in repositories:
        if repository.get("trust") != "unknown":
            raise ValueError(f"{repository.get('id')}: trust cannot be elevated without signature verification")
        if repository.get("optional") and repository.get("enabled_by_default") is not False:
            raise ValueError(f"{repository.get('id')}: optional source must be disabled")
    print(f"Validated {len(repositories)} sources against {len(MANIFESTS)} edition manifests")

if __name__ == "__main__":
    try:
        main()
    except (OSError, yaml.YAMLError, ValueError, KeyError, TypeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
