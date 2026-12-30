# Trusted KDE Neon repository evidence producer interface

Status: **normative integration contract; no live producer is implemented by this document**.

## Authority and scope

KDE Neon remains authoritative for archive endpoints, channel identity, Ubuntu base, suite/component policy, signing policy, and the supported architecture set for each edition. This interface defines how a future producer can collect evidence without changing those policies. It does not authorize probing or mutation of upstream infrastructure.

## Producer output

A producer MUST emit one immutable evidence envelope per exact endpoint, Neon channel, Ubuntu base, suite, component, and architecture, conforming to `kde-neon-editions/ci-templates/schemas/repository-evidence-envelope-v1.schema.json`. Each envelope MUST bind:

- canonical endpoint and repository origin;
- Neon channel, Ubuntu base, suite, component, and one architecture;
- digest of the exact Release/InRelease metadata bytes and immutable snapshot identity;
- observed time, transport/HTTP result, metadata/signature/hash-size status, and snapshot-coherence status;
- producer identity/version, source-record/collection provenance, and verifier attestation identity/policy/anchor/expiry.

The architecture value MUST be taken from the authoritative edition manifest/policy, not inferred from whichever mirror happens to respond. An observation for one architecture MUST never qualify another architecture.

## Verification boundary

A verifier MUST apply the KDE Neon-authorized signing policy and independently governed trust anchors. It MUST authenticate the signed Release metadata and verify hashes/sizes for the exact metadata/index objects used to establish the snapshot. Trust anchors are read-only inputs; this contract does not install or rotate keys, change APT sources, or override KDE Neon policy.

The producer MUST distinguish archive reachability from signature validity, snapshot consistency, per-architecture completeness, and build capacity. A successful HTTP response alone is never sufficient. Empty, unknown, expired, revoked, or mismatched verifier trust fails closed.

The existing envelope validator checks structure and asserted bindings only. It does not perform cryptographic verification, compute metadata digests, establish trustworthy time, or authenticate the attestation reference.

## Edition qualification

Per-architecture evidence remains `edition_ready: false`. The aggregate gate MUST compare the exact architecture set from the authoritative edition manifest and require coherent channel, Ubuntu base, suite, component, and immutable snapshot identity across all required architectures. Missing, extra, duplicate, stale, untrusted, or mixed-snapshot evidence blocks qualification.

Archive evidence does not prove build capacity. Build readiness remains an independent gate. Qualification does not authorize edition activation, image builds, publication, or release.

## Failure semantics and non-goals

Transport errors, HTTP errors, invalid signatures, metadata/hash-size mismatch, incomplete or mixed snapshots, stale observations, trust-policy failures, and build-capacity failures remain distinct. No arbitrary mirror failover or silent trust downgrade is allowed.

This contract does not implement a live monitor, cryptographic verifier, trust-anchor distribution/rotation, verifier registry, mirror promotion, APT mutation, package transactions, ISO builds, or release publication. BDFS owns userspace/root-tree construction; KPort consumes qualified evidence for package discovery and retains exact package/dependency gates; FSA may coordinate provider-neutral evidence without duplicating KDE Neon policy or trust governance.
