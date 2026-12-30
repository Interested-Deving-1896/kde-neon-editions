"""Offline regression tests for the KDE Neon repository-resilience contract."""
import copy
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate-repository-resilience.py"
SPEC = importlib.util.spec_from_file_location("validate_repository_resilience", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class RepositoryResiliencePolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import yaml
        cls.policy = yaml.safe_load(validator.POLICY.read_text(encoding="utf-8"))

    def test_committed_policy_is_valid(self):
        self.assertEqual(validator.validate(self.policy), [])

    def test_rejects_http_success_as_sufficient(self):
        policy = copy.deepcopy(self.policy)
        policy["qualification"]["http_success_alone_is_sufficient"] = True
        self.assertIn("qualification.http_success_alone_is_sufficient must be false", validator.validate(policy))

    def test_rejects_stale_cache_as_readiness(self):
        policy = copy.deepcopy(self.policy)
        policy["qualification"]["stale_cache_satisfies_readiness"] = True
        self.assertIn("qualification.stale_cache_satisfies_readiness must be false", validator.validate(policy))

    def test_rejects_architecture_aggregation(self):
        policy = copy.deepcopy(self.policy)
        policy["qualification"]["qualify_each_architecture_independently"] = False
        self.assertIn("qualification.qualify_each_architecture_independently must be true", validator.validate(policy))

    def test_rejects_arbitrary_mirror_failover(self):
        policy = copy.deepcopy(self.policy)
        policy["recovery"]["arbitrary_mirror_failover"] = True
        self.assertIn("arbitrary mirror failover must be disabled", validator.validate(policy))

    def test_rejects_missing_full_revalidation(self):
        policy = copy.deepcopy(self.policy)
        policy["recovery"]["require_full_revalidation_after_recovery"] = False
        self.assertIn("recovery.require_full_revalidation_after_recovery must be true", validator.validate(policy))

    def test_rejects_apt_source_mutation(self):
        policy = copy.deepcopy(self.policy)
        policy["safety"]["apt_source_mutation"] = True
        self.assertIn("safety.apt_source_mutation must remain disabled", validator.validate(policy))

    def test_rejects_missing_architecture_binding(self):
        policy = copy.deepcopy(self.policy)
        policy["required_observation_binding"].remove("architecture")
        self.assertIn("required_observation_binding is incomplete", validator.validate(policy))

    def test_rejects_changed_upstream_authority(self):
        policy = copy.deepcopy(self.policy)
        policy["upstream_authority"] = "local-mirror"
        self.assertIn("KDE Neon must remain upstream authority", validator.validate(policy))

    def test_rejects_non_mapping_document(self):
        self.assertEqual(validator.validate([]), ["policy must be a YAML mapping"])


if __name__ == "__main__":
    unittest.main()
