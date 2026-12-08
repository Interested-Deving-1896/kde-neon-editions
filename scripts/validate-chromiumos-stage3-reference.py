#!/usr/bin/env python3
"""Offline validation for the KDE Neon ↔ ChromiumOS-stage3 reference contract."""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "integrations/chromiumos-stage3.json"

def main() -> int:
    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot load reference manifest: {exc}", file=sys.stderr)
        return 2
    errors: list[str] = []
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("defaults", {}).get("reference_edition") != "neon-developer-stable":
        errors.append("reference_edition must remain neon-developer-stable")
    editions = {item.get("id"): item for item in data.get("edition_matrix", [])}
    expected = {"neon-user", "neon-testing", "neon-developer-stable", "neon-developer-unstable"}
    if set(editions) != expected:
        errors.append("edition_matrix must contain exactly the four declared Neon editions")
    if editions.get("neon-developer-stable", {}).get("default_for") != "reference":
        errors.append("Developer Stable must be the sole reference edition")
    if editions.get("neon-developer-unstable", {}).get("default_for") != "none":
        errors.append("Developer Unstable must not be the default")
    boundaries = data.get("boundaries", {})
    for key in (
        "neon_is_host_reference_not_chromiumos_base_image",
        "chromiumos_repo_gn_ninja_portage_board_and_release_authority_preserved",
        "bdfs_blended_unified_namespace_remains_authoritative_for_bdfs_objects",
        "no_automatic_install_to_host_or_chromiumos",
        "no_device_mutation_firmware_flash_enrollment_or_vboot_signing",
    ):
        if boundaries.get(key) is not True:
            errors.append(f"required safety boundary must be true: {key}")
    if data.get("status") != "draft-reference-contract-no-build-or-deployment-enabled":
        errors.append("status must remain non-deploying until explicit qualification")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("ChromiumOS-stage3 KDE Neon reference contract: valid")
    print(f"Reference edition: {data['defaults']['reference_edition']}")
    print(f"Edition matrix: {', '.join(sorted(editions))}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
