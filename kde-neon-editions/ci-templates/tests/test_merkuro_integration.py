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

    def test_package_and_runtime_gates_remain_closed(self):
        self.assertEqual(self.record["status"], "candidate-not-enabled")
        self.assertEqual(self.record["package_available_in_neon_archive"], "unknown")
        self.assertFalse(self.record["dependency_closure_verified"])
        self.assertEqual(self.record["build_state"], "not-built")
        self.assertEqual(self.record["runtime_qualification"], "not-run")
        self.assertFalse(self.record["activation_authorized"])
        self.assertFalse(self.record["default_manifests_modified"])

    def test_all_three_app_components_are_tracked(self):
        self.assertEqual(set(self.record["components"]), {"mail", "calendar", "contacts"})
        self.assertEqual(len(self.record["appstream_ids"]), 3)
        self.assertEqual(len(self.record["desktop_ids"]), 3)


if __name__ == "__main__":
    unittest.main()
