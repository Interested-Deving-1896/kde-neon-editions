"""Adversarial tests for KDE Neon trusted evidence envelope."""
import unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).parents[1] / "scripts" / "repository-evidence-envelope.py"
SPEC = importlib.util.spec_from_file_location("repository_evidence_envelope", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
validate_evidence_envelope = MODULE.validate_evidence_envelope

NOW = datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc)
BINDINGS = {
    "endpoint_identity": "https://archive.neon.kde.org",
    "repository_origin": "https://archive.neon.kde.org",
    "neon_channel": "user", "ubuntu_base": "noble", "suite": "noble",
    "component": "main", "architecture": "amd64",
    "metadata_digest": "sha256:" + "a" * 64, "snapshot_identity": "neon-user-noble-20261230",
}

def fixture():
    stamp = (NOW - timedelta(minutes=2)).isoformat()
    return {
        "schema_version": "repository-evidence-envelope/v1", "evidence_id": "neon-evidence-001",
        "producer": {"id": "fixture-producer", "version": "1"},
        "verifier_attestation": {
            "verifier_id": "approved-neon-verifier", "verification_result": "valid",
            "trust_policy_id": "neon-test-policy/v1", "trust_anchor_digest": "sha256:" + "b" * 64,
            "attestation_ref": "fixture://attestation/neon-001", "verified_at": stamp,
            "expires_at": (NOW + timedelta(hours=1)).isoformat(),
        },
        "subject": dict(BINDINGS),
        "observation": {"observed_at": stamp, "transport_status": "success",
            "http_status": 200, "metadata_status": "valid", "signature_status": "valid",
            "hash_size_status": "valid", "snapshot_status": "coherent"},
        "provenance": {"source_record": "fixture://source/neon-001", "collection_method": "offline-fixture"},
    }

class NeonEvidenceEnvelopeTests(unittest.TestCase):
    def check(self, item, trusted=("approved-neon-verifier",), bindings=BINDINGS):
        return validate_evidence_envelope(item, expected_bindings=bindings,
            trusted_verifiers=trusted, now=NOW)

    def test_valid_architecture_evidence_does_not_enable_edition(self):
        result = self.check(fixture())
        self.assertTrue(result["qualified"])
        self.assertFalse(result["edition_ready"])

    def test_empty_allowlist_fails_closed(self):
        self.assertFalse(self.check(fixture(), trusted=())["qualified"])

    def test_unknown_verifier_fails_closed(self):
        self.assertFalse(self.check(fixture(), trusted=("other",))["qualified"])

    def test_invalid_attestation_fails_closed(self):
        item = fixture(); item["verifier_attestation"]["verification_result"] = "invalid"
        self.assertFalse(self.check(item)["qualified"])

    def test_wrong_neon_channel_fails_closed(self):
        item = fixture(); item["subject"]["neon_channel"] = "testing"
        self.assertFalse(self.check(item)["qualified"])

    def test_wrong_ubuntu_base_fails_closed(self):
        item = fixture(); item["subject"]["ubuntu_base"] = "jammy"
        self.assertFalse(self.check(item)["qualified"])

    def test_cross_architecture_reuse_fails_closed(self):
        item = fixture(); item["subject"]["architecture"] = "arm64"
        self.assertFalse(self.check(item)["qualified"])

    def test_snapshot_mismatch_fails_closed(self):
        item = fixture(); item["subject"]["snapshot_identity"] = "different"
        self.assertFalse(self.check(item)["qualified"])

    def test_expired_attestation_fails_closed(self):
        item = fixture(); item["verifier_attestation"]["expires_at"] = (NOW - timedelta(seconds=1)).isoformat()
        self.assertFalse(self.check(item)["qualified"])

    def test_stale_observation_fails_closed(self):
        item = fixture(); item["observation"]["observed_at"] = (NOW - timedelta(hours=2)).isoformat()
        self.assertFalse(self.check(item)["qualified"])

    def test_hash_size_mismatch_fails_closed(self):
        item = fixture(); item["observation"]["hash_size_status"] = "mismatch"
        self.assertFalse(self.check(item)["qualified"])

    def test_partial_snapshot_fails_closed(self):
        item = fixture(); item["observation"]["snapshot_status"] = "partial"
        self.assertFalse(self.check(item)["qualified"])

    def test_incomplete_binding_fails_closed(self):
        self.assertFalse(self.check(fixture(), bindings={"architecture": "amd64"})["qualified"])

    def test_non_mapping_fails_closed(self):
        self.assertFalse(self.check([])["qualified"])

if __name__ == "__main__":
    unittest.main()
