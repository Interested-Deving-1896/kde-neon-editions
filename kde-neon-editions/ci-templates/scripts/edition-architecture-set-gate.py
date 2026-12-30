"""Fail-closed aggregate gate for KDE Neon per-architecture evidence."""
from __future__ import annotations
from typing import Any
COMMON_FIELDS = ("neon_channel", "ubuntu_base", "suite", "component", "snapshot_identity")

def qualify_edition_architecture_set(observations: Any, *, expected_architectures: list[str]) -> dict[str, Any]:
    """Require exactly one qualified observation per declared architecture."""
    def reject(reason: str) -> dict[str, Any]:
        return {"aggregate_qualified":False,"edition_activation_authorized":False,"reasons":[reason]}
    if not isinstance(expected_architectures,list) or not expected_architectures:
        return reject("authoritative expected architecture set must be non-empty")
    if any(not isinstance(a,str) or not a.strip() for a in expected_architectures):
        return reject("expected architectures must be non-empty strings")
    if len(set(expected_architectures)) != len(expected_architectures):
        return reject("expected architecture set contains duplicates")
    if not isinstance(observations,list): return reject("architecture observations must be a list")
    by_arch={}
    for item in observations:
        if not isinstance(item,dict): return reject("each architecture observation must be an object")
        arch=item.get("architecture")
        if not isinstance(arch,str) or not arch: return reject("each observation must identify its architecture")
        if arch in by_arch: return reject(f"duplicate observation for architecture: {arch}")
        by_arch[arch]=item
    if set(by_arch)!=set(expected_architectures):
        missing=sorted(set(expected_architectures)-set(by_arch)); extra=sorted(set(by_arch)-set(expected_architectures))
        return reject(f"architecture set mismatch; missing={missing}, extra={extra}")
    reference=None
    for arch in expected_architectures:
        item=by_arch[arch]
        if item.get("qualified") is not True: return reject(f"architecture evidence is not qualified: {arch}")
        if item.get("edition_ready") is not False: return reject(f"per-architecture evidence must not assert edition readiness: {arch}")
        if not isinstance(item.get("evidence_id"),str) or not item["evidence_id"].strip(): return reject(f"evidence ID is required: {arch}")
        digest=item.get("metadata_digest")
        if not isinstance(digest,str) or len(digest)!=71 or not digest.startswith("sha256:"): return reject(f"metadata digest is missing or malformed: {arch}")
        identity=tuple(item.get(field) for field in COMMON_FIELDS)
        if any(not isinstance(value,str) or not value.strip() for value in identity): return reject(f"common release identity is incomplete: {arch}")
        if reference is None: reference=identity
        elif identity!=reference: return reject(f"channel/base/suite/component/snapshot mismatch: {arch}")
    return {"aggregate_qualified":True,"edition_activation_authorized":False,
            "architectures":list(expected_architectures),"snapshot_identity":reference[-1],
            "evidence_ids":{arch:by_arch[arch]["evidence_id"] for arch in expected_architectures},
            "reasons":["all authoritative architectures have matching qualified evidence; edition activation remains a separate governed operation"]}
