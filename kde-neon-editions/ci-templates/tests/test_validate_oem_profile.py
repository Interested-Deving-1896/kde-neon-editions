#!/usr/bin/env python3
"""Regression tests for the offline KDE neon OEM profile contract."""

import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROFILE_PATH = ROOT / "configs/oem/desktop-user.json"
VALIDATOR_PATH = ROOT / "scripts/validate-oem-profile.py"

spec = importlib.util.spec_from_file_location("validate_oem_profile", VALIDATOR_PATH)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class OemProfileContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.valid_profile = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))

    def assert_invalid(self, mutate, expected):
        profile = copy.deepcopy(self.valid_profile)
        mutate(profile)
        with self.assertRaises(SystemExit):
            with self.assertLogs(level="ERROR") if False else _NullContext():
                validator.validate(profile)

    def test_reference_profile_is_valid(self):
        validator.validate(copy.deepcopy(self.valid_profile))

    def test_enabled_profile_is_rejected(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["enabled"] = True
        with self.assertRaises(SystemExit):
            validator.validate(profile)

    def test_non_design_status_is_rejected(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["status"] = "production"
        with self.assertRaises(SystemExit):
            validator.validate(profile)

    def test_guessed_calamares_modules_are_rejected(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["installer"]["module_configuration"] = ["users", "locale"]
        with self.assertRaises(SystemExit):
            validator.validate(profile)

    def test_calamares_phase_zero_is_not_claimed(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["installer"]["oem_mode"] = "phase-0"
        with self.assertRaises(SystemExit):
            validator.validate(profile)

    def test_missing_staging_cleanup_is_rejected(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["lifecycle"][4]["requires_staging_identity_cleanup"] = False
        with self.assertRaises(SystemExit):
            validator.validate(profile)

    def test_factory_must_not_create_recipient_account(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["lifecycle"][0]["creates_recipient_account"] = True
        with self.assertRaises(SystemExit):
            validator.validate(profile)

    def test_hardware_qualification_cannot_be_claimed(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["qualification"]["hardware_qa"] = "passed"
        with self.assertRaises(SystemExit):
            validator.validate(profile)

    def test_shared_default_password_is_rejected(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["security"]["shared_default_password"] = True
        with self.assertRaises(SystemExit):
            validator.validate(profile)

    def test_token_material_is_rejected(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["provenance"]["note"] = "ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ123456"
        with self.assertRaises(SystemExit):
            validator.validate(profile)

    def test_out_of_order_lifecycle_is_rejected(self):
        profile = copy.deepcopy(self.valid_profile)
        profile["lifecycle"].reverse()
        with self.assertRaises(SystemExit):
            validator.validate(profile)


class _NullContext:
    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


if __name__ == "__main__":
    unittest.main()
