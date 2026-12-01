"""Offline regression tests for the KDE Neon edition manifest validator."""
import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "validate-manifest.py"
)
SPEC = importlib.util.spec_from_file_location("validate_manifest", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


def valid_manifest():
    return {
        "edition": "test",
        "upstream_branch": "Neon/release",
        "ubuntu_series": "noble",
        "neon_archive": "https://archive.example.invalid/test",
        "neon_archive_key": "0x0123456789ABCDEF",
        "base_packages": ["ubuntu-minimal"],
        "plasma_packages": ["plasma-desktop"],
        "application_packages": ["dolphin"],
        "neon_packages": ["neon-desktop"],
        "installer_packages": ["calamares"],
    }


class ManifestValidationTests(unittest.TestCase):
    def test_valid_manifest_passes_offline(self):
        self.assertEqual(validator.validate_manifest(valid_manifest(), offline=True), [])

    def test_offline_mode_never_performs_network_request(self):
        with patch.object(
            validator.urllib.request, "urlopen",
            side_effect=AssertionError("offline validation attempted network access"),
        ):
            self.assertEqual(validator.validate_manifest(valid_manifest(), offline=True), [])

    def test_missing_required_key_is_reported(self):
        manifest = valid_manifest()
        del manifest["ubuntu_series"]
        self.assertIn(
            "Missing required key: 'ubuntu_series'",
            validator.validate_manifest(manifest, offline=True),
        )

    def test_missing_ubuntu_series_does_not_trigger_archive_probe(self):
        manifest = valid_manifest()
        del manifest["ubuntu_series"]
        with patch.object(
            validator.urllib.request, "urlopen",
            side_effect=AssertionError("archive probe should not run without a series"),
        ):
            errors = validator.validate_manifest(manifest, offline=False)
        self.assertIn("Missing required key: 'ubuntu_series'", errors)

    def test_non_string_package_is_rejected(self):
        manifest = valid_manifest()
        manifest["plasma_packages"] = ["plasma-desktop", 42]
        self.assertTrue(
            any("plasma_packages[1]" in error
                for error in validator.validate_manifest(manifest, offline=True))
        )

    def test_empty_package_name_is_rejected(self):
        manifest = valid_manifest()
        manifest["base_packages"] = ["   "]
        self.assertTrue(
            any("base_packages[0]" in error
                for error in validator.validate_manifest(manifest, offline=True))
        )

    def test_non_http_archive_url_is_rejected(self):
        manifest = valid_manifest()
        manifest["neon_archive"] = "file:///tmp/archive"
        self.assertIn(
            "'neon_archive' must be an absolute HTTP(S) URL",
            validator.validate_manifest(manifest, offline=True),
        )

    def test_archive_probe_uses_manifest_ubuntu_series(self):
        class Response:
            status = 200
            def __enter__(self):
                return self
            def __exit__(self, *_args):
                return False

        with patch.object(validator.urllib.request, "urlopen", return_value=Response()) as request:
            self.assertEqual(
                validator.check_archive_reachable("https://archive.example.invalid", "oracular"),
                [],
            )
        self.assertIn("/dists/oracular/Release", request.call_args.args[0].full_url)


if __name__ == "__main__":
    unittest.main()
