"""Pure offline classifier for KDE Neon edition repository evidence.

Consumes assertions from independent transport/signature/metadata verifiers. It
does not perform cryptographic verification, network probes, APT operations,
mirror selection, edition activation, or release authorization.
"""
from __future__ import annotations

from typing import Any

REQUIRED = {
    "endpoint_identity", "repository_origin", "neon_channel", "ubuntu_base",
    "suite", "component", "architecture", "metadata_digest", "snapshot_identity",
    "observed_at", "observed_age_seconds", "transport_status", "http_status",
    "metadata_status", "signature_status", "hash_size_status", "snapshot_status",
    "build_capacity_status",
}


def classify_observation(observation: Any, *, max_age_seconds: int = 3600) -> dict[str, Any]:
    """Qualify one architecture-bound observation; never enables an edition."""
    if not isinstance(observation, dict):
        return {"health_state": "inconsistent", "architecture_qualified": False,
                "edition_ready": False, "reasons": ["observation must be a mapping"]}
    missing = sorted(REQUIRED - observation.keys())
    if missing:
        return {"health_state": "inconsistent", "architecture_qualified": False,
                "edition_ready": False, "reasons": ["missing bindings: " + ", ".join(missing)]}
    string_fields = REQUIRED - {"observed_age_seconds", "transport_status", "http_status",
                                "metadata_status", "signature_status", "hash_size_status",
                                "snapshot_status", "build_capacity_status"}
    for key in string_fields:
        if not isinstance(observation.get(key), str) or not observation[key].strip():
            return {"health_state": "inconsistent", "architecture_qualified": False,
                    "edition_ready": False, "reasons": [f"{key} must be a non-empty string"]}
    age = observation["observed_age_seconds"]
    if not isinstance(age, int) or isinstance(age, bool) or age < 0:
        return {"health_state": "inconsistent", "architecture_qualified": False,
                "edition_ready": False, "reasons": ["observed_age_seconds must be a non-negative integer"]}
    transport, http = observation["transport_status"], observation["http_status"]
    if transport in {"timeout", "connection_error", "dns_error"} or transport != "success" or not isinstance(http, int) or not 200 <= http < 300:
        return {"health_state": "unavailable", "architecture_qualified": False,
                "edition_ready": False, "reasons": ["archive transport/HTTP observation failed"]}
    if observation["signature_status"] == "invalid" or observation["hash_size_status"] == "mismatch" or observation["metadata_status"] == "digest_mismatch":
        return {"health_state": "untrusted", "architecture_qualified": False,
                "edition_ready": False, "reasons": ["signature, hash, or size integrity failed"]}
    if observation["signature_status"] != "valid" or observation["hash_size_status"] != "valid" or observation["metadata_status"] != "valid":
        return {"health_state": "degraded", "architecture_qualified": False,
                "edition_ready": False, "reasons": ["metadata authenticity/integrity is not fully verified"]}
    if observation["snapshot_status"] != "coherent":
        return {"health_state": "inconsistent", "architecture_qualified": False,
                "edition_ready": False, "reasons": ["repository snapshot is incomplete or mixed"]}
    if age > max_age_seconds:
        return {"health_state": "stale", "architecture_qualified": False,
                "edition_ready": False, "reasons": ["observation exceeds freshness limit"]}
    if observation["build_capacity_status"] not in {"available", "not_required"}:
        return {"health_state": "degraded", "architecture_qualified": False,
                "edition_ready": False, "reasons": ["build capacity is not qualified"]}
    return {"health_state": "healthy", "architecture_qualified": True,
            "edition_ready": False,
            "reasons": ["this architecture's evidence is qualified; edition readiness requires separate aggregate gates"]}
