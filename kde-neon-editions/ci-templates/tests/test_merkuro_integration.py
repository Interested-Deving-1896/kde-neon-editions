import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CANDIDATE = ROOT / "integrations" / "merkuro" / "merkuro-26.12.0.json"


class MerkuroIntegrationCandidateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = json.loads(CANDIDATE.read_text(encoding="utf-8"))

    def test_identity_and_release_are_explicit(self):
        self.assertEqual(self.record["schema_version"], "kde-neon-merkuro-integration/v1")
        self.assertEqual(self.record["application"], "merkuro")
        self.assertEqual(self.record["release"]["version"], "26.12.0")
        self.assertTrue(self.record["upstream"]["project"].startswith("https://invent.kde.org/"))

    def test_source_is_not_claimed_verified(self):
        release = self.record["release"]
        self.assertTrue(release["source_url"].endswith("/merkuro-26.12.0.tar.xz"))
        self.assertTrue(release["signature_url"].endswith("/merkuro-26.12.0.tar.xz.sig"))
        self.assertIsNone(release["sha256"])
        self.assertFalse(release["signature_verified"])

    def test_neon_release_package_is_confirmed_but_not_fully_qualified(self):
        evidence = self.record["neon_package_evidence"]
        self.assertEqual(evidence["channel"], "release")
        self.assertEqual(evidence["ubuntu_base"], "noble")
        self.assertEqual(evidence["binary_package"], "merkuro")
        self.assertEqual(evidence["version"], "26.12.0-0zneon+24.04+noble+release+build65")
        self.assertEqual(evidence["architecture"], "amd64")
        self.assertEqual(evidence["availability"], "confirmed-by-neon-appstream")
        self.assertTrue(self.record["package_available_in_neon_archive"])
        self.assertEqual(self.record["architecture_qualification"], ["amd64"])
        self.assertFalse(self.record["dependency_closure_verified"])

    def test_edition_and_runtime_gates_remain_closed(self):
        self.assertEqual(self.record["status"], "candidate-not-enabled")
        self.assertEqual(self.record["build_state"], "neon-binary-present-bdfs-build-not-required-for-existing-package")
        self.assertEqual(self.record["runtime_qualification"], "not-run")
        self.assertFalse(self.record["activation_authorized"])
        self.assertFalse(self.record["default_manifests_modified"])

    def test_all_three_app_components_are_tracked(self):
        self.assertEqual(set(self.record["components"]), {"mail", "calendar", "contacts"})
        self.assertEqual(len(self.record["appstream_ids"]), 3)
        self.assertEqual(len(self.record["desktop_ids"]), 3)


if __name__ == "__main__":
    unittest.main()
