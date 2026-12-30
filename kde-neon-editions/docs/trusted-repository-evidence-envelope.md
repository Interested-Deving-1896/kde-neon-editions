# Trusted KDE Neon repository evidence envelope

Status: **contract and offline structural gate only**. It does not probe archive endpoints or perform cryptographic verification.

Each envelope binds a single observation to the exact endpoint, repository origin, Neon channel, Ubuntu base, suite, component, architecture, metadata digest, and snapshot identity. A separate verifier attestation records verifier identity, trust-policy ID, trust-anchor digest, attestation reference, verification time, and expiry. Provenance records the source record and collection method.

## Fail-closed requirements

- The trusted-verifier allowlist is supplied by a separately governed caller; the default is empty, so no verifier qualifies by default.
- The caller must authenticate the attestation and trust-anchor digest out of band. This validator checks structure and exact identity binding only; it does not validate signatures or compute hashes.
- Evidence cannot be reused across Neon channels, Ubuntu bases, suites, components, architectures, endpoints, origins, or snapshots.
- Evidence must be fresh and covered by a currently valid verifier attestation.
- Transport, Release metadata, signature, hash/size, and snapshot coherence must all qualify.
- A qualified observation qualifies one architecture only. It never sets edition readiness; the aggregate edition gate must require every architecture declared by the authoritative edition manifest to share the same coherent channel/base/snapshot identity.

KDE Neon remains the authority for archive and signing policy. BDFS owns userspace/root-tree construction. KPort consumes qualified repository evidence for package discovery but retains package identity and dependency-closure gates. FSA may coordinate provider-neutral evidence only.

No APT source or key changes, package transactions, mirror failover/promotion, upstream infrastructure changes, ISO builds, or release publication are performed.
