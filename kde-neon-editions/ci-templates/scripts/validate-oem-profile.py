#!/usr/bin/env python3
"""Offline contract validator for KDE neon OEM deployment profiles."""

import json
import re
import sys
from pathlib import Path

FORBIDDEN_KEYS = re.compile(r"^(?:password|passwd|token|secret|private[_-]?key|credential|access[_-]?key)$", re.I)
SAFE_POLICY_KEYS = {"shared_default_password", "embedded_credentials"}
REQUIRED_STAGES = [
    "factory-prepare",
    "assemble-verify",
    "factory-qa",
    "recipient-first-boot",
    "factory-cleanup-handoff",
    "recovery",
]


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def walk(value, path="$"):
    if isinstance(value, dict):
        for key, child in value.items():
            normalized = str(key).lower()
            if FORBIDDEN_KEYS.search(normalized) or (
                re.search(r"(?:password|passwd|token|secret|private[_-]?key|credential|access[_-]?key)", normalized, re.I)
                and normalized not in SAFE_POLICY_KEYS
            ):
                fail(f"secret-bearing field name is forbidden at {path}.{key}")
            walk(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            walk(child, f"{path}[{index}]")
    elif isinstance(value, str):
        if re.search(r"-----BEGIN (?:OPENSSH |RSA |EC )?PRIVATE KEY-----", value):
            fail(f"private key material is forbidden at {path}")
        if re.search(r"(?i)(?:gh[pousr]_[A-Za-z0-9]{20,}|glpat-[A-Za-z0-9_-]{20,})", value):
            fail(f"token-like material is forbidden at {path}")


def validate(data):
    if not isinstance(data, dict):
        fail("profile root must be an object")
    walk(data)
    if data.get("schema_version") != 1:
        fail("schema_version must equal 1")
    if data.get("profile_type") != "oem-deployment":
        fail("profile_type must be oem-deployment")
    if data.get("enabled") is not False or data.get("status") != "design-only":
        fail("initial OEM profile must remain disabled and design-only")
    if data.get("edition") not in {"user", "testing", "developer-stable", "developer-unstable"}:
        fail("edition must reference a known KDE neon edition")
    target = data.get("target", {})
    if target.get("product") not in {"desktop", "mobile", "bigscreen"}:
        fail("target.product must be desktop, mobile or bigscreen")
    architectures = target.get("architectures")
    if not isinstance(architectures, list) or not architectures or any(a not in {"amd64", "arm64", "i386", "riscv64"} for a in architectures):
        fail("target.architectures must be a non-empty list of known architecture identifiers")
    installer = data.get("installer", {})
    if installer.get("name") != "calamares":
        fail("installer.name must be calamares")
    if installer.get("version") is not None:
        fail("installer.version must remain null until pinned-version verification")
    if installer.get("oem_mode") != "post-delivery-setup-only":
        fail("Calamares may only be designated for post-delivery setup")
    if installer.get("factory_imaging") != "external-image-build-not-calamares-phase-0":
        fail("factory imaging must remain external to Calamares phase-0")
    if installer.get("module_configuration_status") != "not-qualified" or installer.get("module_configuration") != []:
        fail("unqualified Calamares module configuration must remain empty")
    lifecycle = data.get("lifecycle")
    if not isinstance(lifecycle, list):
        fail("lifecycle must be an array")
    ids = [step.get("id") for step in lifecycle if isinstance(step, dict)]
    stages = [step.get("stage") for step in lifecycle if isinstance(step, dict)]
    if ids != REQUIRED_STAGES:
        fail("lifecycle stages are missing, duplicated or out of order")
    if stages != list(range(1, len(REQUIRED_STAGES) + 1)):
        fail("lifecycle stage numbers must be contiguous and ordered")
    if lifecycle[0].get("creates_recipient_account") is not False:
        fail("factory preparation must not create the recipient account")
    if lifecycle[3].get("recipient_controls_identity") is not True:
        fail("recipient must control first-boot identity")
    if lifecycle[4].get("requires_staging_identity_cleanup") is not True:
        fail("handoff must require staging identity cleanup")
    security = data.get("security", {})
    required_false = [
        "shared_default_password", "embedded_credentials", "remote_account_enrollment",
        "telemetry_opt_in", "automatic_disk_wipe", "firmware_or_bootloader_write",
        "secure_boot_bypass",
    ]
    for field in required_false:
        if security.get(field) is not False:
            fail(f"security.{field} must be false")
    if security.get("staging_identity_cleanup") != "required-before-handoff":
        fail("staging identity cleanup must be required before handoff")
    if data.get("qualification", {}).get("hardware_qa") != "not-run":
        fail("profile must not claim hardware qualification")
    print("OEM deployment profile valid (offline contract only; not installer qualification).")


def main():
    if len(sys.argv) != 2:
        fail(f"usage: {Path(sys.argv[0]).name} PROFILE.json")
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(str(exc))
    validate(data)


if __name__ == "__main__":
    main()
