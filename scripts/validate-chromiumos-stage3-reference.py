#!/usr/bin/env python3
"""Offline validation for the KDE Neon and ChromiumOS-stage3 reference contract."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "integrations/chromiumos-stage3.json"
TEMPLATES = ROOT / "kde-neon-editions/ci-templates/chromiumos-stage3"

def main() -> int:
    errors = []
    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot load reference manifest: {exc}", file=sys.stderr)
        return 2

    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("defaults", {}).get("reference_edition") != "neon-developer-stable":
        errors.append("Developer Stable must remain the default reference edition")
    editions = {item.get("id"): item for item in data.get("edition_matrix", [])}
    expected = {"neon-user", "neon-testing", "neon-developer-stable", "neon-developer-unstable"}
    if set(editions) != expected:
        errors.append("edition matrix must contain exactly the four Neon editions")
    if editions.get("neon-developer-stable", {}).get("default_for") != "reference":
        errors.append("Developer Stable must be the reference edition")
    if editions.get("neon-developer-unstable", {}).get("default_for") != "none":
        errors.append("Developer Unstable must not be the default")

    boundaries = data.get("boundaries", {})
    required = (
        "neon_is_host_reference_not_chromiumos_base_image",
        "chromiumos_repo_gn_ninja_portage_board_and_release_authority_preserved",
        "bdfs_blended_unified_namespace_remains_authoritative_for_bdfs_objects",
        "no_automatic_install_to_host_or_chromiumos",
        "no_device_mutation_firmware_flash_enrollment_or_vboot_signing",
    )
    for key in required:
        if boundaries.get(key) is not True:
            errors.append(f"required safety boundary must be true: {key}")

    required_files = (
        "README.md",
        "qt6-kf6-readonly-tool/CMakeLists.txt",
        "qt6-kf6-readonly-tool/main.cpp",
        "source-lock.example.json",
        "bdfs-artifact-descriptor.example.json",
        "kport-package-catalog.example.json",
    )
    for relative in required_files:
        if not (TEMPLATES / relative).is_file():
            errors.append(f"missing template file: {relative}")

    for relative in ("source-lock.example.json", "bdfs-artifact-descriptor.example.json", "kport-package-catalog.example.json"):
        try:
            sample = json.loads((TEMPLATES / relative).read_text(encoding="utf-8"))
            if relative != "source-lock.example.json" and sample.get("trust_state") != "quarantined":
                errors.append(f"{relative} must remain quarantined")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"invalid JSON template {relative}: {exc}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("ChromiumOS-stage3 KDE Neon reference contract and templates: valid")
    print("Reference edition: neon-developer-stable")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
