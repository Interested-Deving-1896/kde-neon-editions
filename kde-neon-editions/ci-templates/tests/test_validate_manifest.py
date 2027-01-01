"""Offline regression tests for the KDE Neon edition manifest validator."""
import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate-manifest.py"
SPEC = importlib.util.spec_from_file_location("validate_manifest", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


def valid_manifest():
    return {
        "edition": "test", "upstream_branch": "Neon/release", "ubuntu_series": "noble",
        "neon_archive": "https://archive.example.invalid/test",
        "neon_archive_key": "0x0123456789ABCDEF", "base_packages": ["ubuntu-minimal"],
        "plasma_packages": ["plasma-desktop"], "application_packages": ["dolphin"],
        "neon_packages": ["neon-desktop"], "installer_packages": ["calamares"],
    }


def valid_addon():
    return {
        "id": "com.github.flesheatingbug.elevenquick", "name": "Eleven Quick Settings",
        "source_repository": "https://github.com/Interested-Deving-1896/elevenquick",
        "source_revision": "22152151ebec4164774ff8ec6603d67f52b4c9ff",
        "version": "1.5.0", "license": "GPL-2.0-or-later", "minimum_plasma_api": "6.0",
        "default_enabled": False, "delivery_status": "awaiting-verified-package-artifact",
    }


class ManifestValidationTests(unittest.TestCase):
    def test_valid_manifest_passes_offline(self):
        self.assertEqual(validator.validate_manifest(valid_manifest(), offline=True), [])

    def test_offline_mode_never_performs_network_request(self):
        with patch.object(validator.urllib.request, "urlopen", side_effect=AssertionError("network access")):
            self.assertEqual(validator.validate_manifest(valid_manifest(), offline=True), [])

    def test_missing_required_key_is_reported(self):
        manifest = valid_manifest()
        del manifest["ubuntu_series"]
        self.assertIn("Missing required key: 'ubuntu_series'", validator.validate_manifest(manifest, offline=True))

    def test_missing_series_does_not_trigger_online_probe(self):
        manifest = valid_manifest()
        del manifest["ubuntu_series"]
        with patch.object(validator.urllib.request, "urlopen", side_effect=AssertionError("unexpected probe")):
            self.assertIn("Missing required key: 'ubuntu_series'", validator.validate_manifest(manifest))

    def test_non_string_package_is_rejected(self):
        manifest = valid_manifest()
        manifest["plasma_packages"] = ["plasma-desktop", 42]
        self.assertTrue(any("plasma_packages[1]" in e for e in validator.validate_manifest(manifest, offline=True)))

    def test_empty_package_name_is_rejected(self):
        manifest = valid_manifest()
        manifest["base_packages"] = ["   "]
        self.assertTrue(any("base_packages[0]" in e for e in validator.validate_manifest(manifest, offline=True)))

    def test_non_http_archive_url_is_rejected(self):
        manifest = valid_manifest()
        manifest["neon_archive"] = "file:///tmp/archive"
        self.assertIn("'neon_archive' must be an absolute HTTP(S) URL", validator.validate_manifest(manifest, offline=True))

    def test_archive_probe_uses_manifest_ubuntu_series(self):
        class Response:
            status = 200
            def __enter__(self):
                return self
            def __exit__(self, *_args):
                return False
        with patch.object(validator.urllib.request, "urlopen", return_value=Response()) as request:
            self.assertEqual(validator.check_archive_reachable("https://archive.example.invalid", "oracular"), [])
        self.assertIn("/dists/oracular/Release", request.call_args.args[0].full_url)

    def test_valid_plasma_addon_is_accepted_as_metadata(self):
        manifest = valid_manifest()
        manifest["plasma_addons"] = [valid_addon()]
        self.assertEqual(validator.validate_manifest(manifest, offline=True), [])

    def test_invalid_plasma_addon_revision_is_rejected(self):
        manifest = valid_manifest()
        addon = valid_addon()
        addon["source_revision"] = "main"
        manifest["plasma_addons"] = [addon]
        self.assertTrue(any("source_revision" in e for e in validator.validate_manifest(manifest, offline=True)))

    def test_plasma_addons_must_be_a_list_of_mappings(self):
        manifest = valid_manifest()
        manifest["plasma_addons"] = ["elevenquick"]
        self.assertTrue(any("must be a mapping" in e for e in validator.validate_manifest(manifest, offline=True)))


if __name__ == "__main__":
    unittest.main()
