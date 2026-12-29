#!/usr/bin/env python3
"""Validate the KDE Neon Editions repository-resilience contract offline."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path
from typing import Any
import yaml

POLICY = Path(__file__).resolve().parents[2] / "integrations/repository-resilience.yml"
STATES = {"healthy", "degraded", "unavailable", "stale", "inconsistent", "untrusted"}
DIMENSIONS = {
    "archive_reachability", "metadata_integrity", "snapshot_consistency",
    "channel_identity", "architecture_completeness", "build_capacity",
    "recovery_evidence",
}
BINDINGS = {
    "endpoint_identity", "repository_origin", "neon_channel", "ubuntu_base",
    "suite", "component", "architecture", "metadata_digest",
    "snapshot_identity", "observed_at",
}

def validate(policy: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(policy, dict):
        return ["policy must be a YAML mapping"]
    def require(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)
    require(policy.get("schema_version") == "kde-neon-editions-repository-resilience/v1", "unsupported schema_version")
    require(policy.get("status") == "contract_only_not_enforced", "status must remain contract_only_not_enforced")
    require(policy.get("owner") == "kde-neon-editions", "owner must remain kde-neon-editions")
    require(policy.get("upstream_authority") == "kde-neon", "KDE Neon must remain upstream authority")
    require(set(policy.get("consumers", [])) == {"bdfs", "kport", "fsa_evidence_only"}, "consumer ownership boundary changed")
    require(set(policy.get("health_states", [])) == STATES, "health_states must contain the six defined states")
    require(set(policy.get("health_dimensions", [])) == DIMENSIONS, "health_dimensions are incomplete")
    require(BINDINGS.issubset(set(policy.get("required_observation_binding", []))), "required_observation_binding is incomplete")
    qualification = policy.get("qualification", {})
    for key in ("require_fresh_metadata", "require_valid_release_signature", "require_hash_and_size_consistency", "require_single_coherent_snapshot", "qualify_each_architecture_independently"):
        require(qualification.get(key) is True, f"qualification.{key} must be true")
    for key in ("http_success_alone_is_sufficient", "stale_cache_satisfies_readiness", "partial_snapshot_satisfies_readiness"):
        require(qualification.get(key) is False, f"qualification.{key} must be false")
    recovery = policy.get("recovery", {})
    for key in ("bounded_read_only_probes", "bounded_exponential_backoff", "jitter", "honor_retry_after", "require_explicit_trust_equivalent_fallback", "require_full_revalidation_after_recovery"):
        require(recovery.get(key) is True, f"recovery.{key} must be true")
    require(recovery.get("arbitrary_mirror_failover") is False, "arbitrary mirror failover must be disabled")
    safety = policy.get("safety", {})
    for key in ("apt_source_mutation", "signing_key_install_or_rotation", "apt_refresh_or_package_transaction", "upstream_infrastructure_mutation", "mirror_promotion", "release_publication_from_degraded_state"):
        require(safety.get(key) is False, f"safety.{key} must remain disabled")
    references = policy.get("references")
    require(isinstance(references, list) and len(references) == 4 and all(isinstance(item, str) and item.startswith("https://") for item in references), "references must retain all four HTTPS source URLs")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("policy", nargs="?", type=Path, default=POLICY)
    args = parser.parse_args()
    try:
        with args.policy.open(encoding="utf-8") as stream:
            policy = yaml.safe_load(stream)
    except (OSError, yaml.YAMLError) as exc:
        print(f"repository resilience policy: {exc}", file=sys.stderr)
        return 2
    errors = validate(policy)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Validated KDE Neon repository resilience policy: {args.policy}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
