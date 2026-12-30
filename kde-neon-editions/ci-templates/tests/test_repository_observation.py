"""Deterministic tests for per-architecture KDE Neon repository evidence."""
import copy
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "repository-observation.py"
SPEC = importlib.util.spec_from_file_location("repository_observation", SCRIPT)
observation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(observation)

VALID = {
    "endpoint_identity": "https://archive.neon.kde.org",
    "repository_origin": "https://archive.neon.kde.org",
    "neon_channel": "user",
    "ubuntu_base": "noble",
    "suite": "noble",
    "component": "main",
    "architecture": "amd64",
    "metadata_digest": "sha256:" + "b" * 64,
    "snapshot_identity": "neon-user-noble-20261229T180000Z",
    "observed_at": "2026-12-29T18:00:00-07:00",
    "observed_age_seconds": 30,
    "transport_status": "success",
    "http_status": 200,
    "metadata_status": "valid",
    "signature_status": "valid",
    "hash_size_status": "valid",
    "snapshot_status": "coherent",
    "build_capacity_status": "available",
}


class NeonRepositoryObservationTests(unittest.TestCase):
    def test_valid_architecture_is_qualified_but_edition_is_not_enabled(self):
        result = observation.classify_observation(VALID)
        self.assertEqual(result["health_state"], "healthy")
        self.assertTrue(result["architecture_qualified"])
        self.assertFalse(result["edition_ready"])

    def test_http_success_without_signature_is_not_qualified(self):
        item = copy.deepcopy(VALID)
        item["signature_status"] = "unverified"
        self.assertFalse(observation.classify_observation(item)["architecture_qualified"])

    def test_signature_failure_is_untrusted(self):
        item = copy.deepcopy(VALID)
        item["signature_status"] = "invalid"
        self.assertEqual(observation.classify_observation(item)["health_state"], "untrusted")

    def test_hash_size_mismatch_is_untrusted(self):
        item = copy.deepcopy(VALID)
        item["hash_size_status"] = "mismatch"
        self.assertEqual(observation.classify_observation(item)["health_state"], "untrusted")

    def test_partial_snapshot_is_inconsistent(self):
        item = copy.deepcopy(VALID)
        item["snapshot_status"] = "partial"
        self.assertEqual(observation.classify_observation(item)["health_state"], "inconsistent")

    def test_stale_observation_fails_readiness(self):
        item = copy.deepcopy(VALID)
        item["observed_age_seconds"] = 3601
        result = observation.classify_observation(item)
        self.assertEqual(result["health_state"], "stale")
        self.assertFalse(result["architecture_qualified"])

    def test_transport_failure_is_unavailable(self):
        item = copy.deepcopy(VALID)
        item["transport_status"] = "timeout"
        self.assertEqual(observation.classify_observation(item)["health_state"], "unavailable")

    def test_build_capacity_is_separate_gate(self):
        item = copy.deepcopy(VALID)
        item["build_capacity_status"] = "unknown"
        self.assertEqual(observation.classify_observation(item)["health_state"], "degraded")

    def test_architecture_binding_is_mandatory(self):
        item = copy.deepcopy(VALID)
        del item["architecture"]
        self.assertEqual(observation.classify_observation(item)["health_state"], "inconsistent")

    def test_invalid_age_fails_closed(self):
        item = copy.deepcopy(VALID)
        item["observed_age_seconds"] = -1
        self.assertEqual(observation.classify_observation(item)["health_state"], "inconsistent")

    def test_non_mapping_fails_closed(self):
        self.assertEqual(observation.classify_observation([])["health_state"], "inconsistent")


if __name__ == "__main__":
    unittest.main()
