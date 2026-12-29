# KDE Neon Editions: repository availability and recovery

**Status:** edition/build qualification contract only; active monitoring, failover, and upstream infrastructure control are not implemented.

## Context and evidence

The supplied KDE Discuss and Reddit links are community reliability signals concerning KDE Neon archive/repository availability. Accessible related reports describe recurring 502 gateway errors, transient missing-Release-file messages, metadata-size mismatches during synchronization, and delays in architecture-specific package/build availability. These reports do not establish a single root cause.

References supplied for this assessment:
- https://discuss.kde.org/t/kde-neon-repos-down-again/52908
- https://discuss.kde.org/t/kde-neon-repos-down-again/52908/10
- https://www.reddit.com/r/kdeneon/s/P3qrfwdDp3j
- https://www.reddit.com/r/kde/s/RLBabtDp3j

The exact supplied Discuss topic and Reddit short links could not all be independently retrieved during this change. They remain user-provided references, not verified incident records. APT's “no Release file” wording can result from a failed gateway response and must not automatically be interpreted as intentional repository removal.

## Ownership boundary

KDE Neon Editions owns edition composition, build qualification, image generation, and release readiness. It does not control KDE's upstream archive, reverse proxies, signing infrastructure, or build servers.

- KDE Neon remains authoritative for archive layout, channels, signing keys, package publication, and official recovery notices.
- BDFS owns reproducible userspace/root-tree construction and artifact integrity.
- KDE Neon Editions consumes qualified, pinned inputs and owns edition-level readiness and publication gates.
- KPort owns package/catalogue semantics; it does not become a second userspace builder.
- FSA may coordinate provider-neutral evidence and repository mirrors under its own governance, but a Git mirror is not automatically an APT mirror and cannot be promoted to an archive source by this project.

## Required edition/build health dimensions

Each edition candidate must track these independently:

1. **Archive reachability:** canonical endpoint transport outcome and observation time.
2. **Metadata integrity:** authenticated Release/InRelease metadata, signature validity, hashes, sizes, and expiry.
3. **Snapshot consistency:** indexes and referenced package artifacts belong to one coherent repository snapshot.
4. **Channel identity:** suite, component, Neon channel, Ubuntu base, and repository origin match the edition profile.
5. **Architecture completeness:** required package indexes and artifacts exist for each qualified architecture; amd64 success cannot imply arm64/i386/riscv64 success.
6. **Build capacity:** source/build service availability is separate from binary archive reachability.
7. **Recovery evidence:** upstream status/maintenance notice, last-known-good snapshot identity, and verified return-to-service observation.

## State model and gate behavior

| State | Qualification behavior |
|---|---|
| healthy | Continue only when required channel, integrity, snapshot, and architecture checks pass |
| degraded | Preserve diagnostics; pause freshness-dependent qualification and publication |
| unavailable | Stop archive-dependent builds/qualification; retain last-known-good evidence as historical only |
| stale | Do not qualify an edition against stale repository metadata |
| inconsistent | Reject affected snapshot; prevent mixing indexes or artifacts from different snapshots |
| untrusted | Hard fail on invalid/missing required signatures, digest mismatch, origin mismatch, or expired metadata |

A transient 502/503/504 or timeout is a transport availability failure. It must not trigger automatic repository removal, source-list rewriting, channel changes, or an unverified mirror switch.

## Recovery and continuity requirements

- Probe only explicitly configured canonical endpoints using bounded, read-only requests.
- Retry idempotent reads with bounded exponential backoff and jitter; honour valid Retry-After values and cap total retry time.
- Record observations per channel, suite, component, architecture, and metadata snapshot. Do not collapse all architectures into one green status.
- Preserve the last-known-good snapshot and hashes/signature evidence for diagnostics and reproducibility. Historical cache is not current repository availability.
- Do not combine metadata from partial or different synchronization generations.
- A fallback endpoint may be used only if KDE Neon officially documents or explicitly configures it and it is proven equivalent for repository origin, suite, component, architecture, snapshot identity, and signature policy.
- If no verified fallback exists, remain clearly degraded/unavailable and wait for upstream recovery.
- After recovery, require complete metadata refresh and integrity/consistency checks before resuming qualification. HTTP success alone is insufficient.
- Keep ISO/image publication and release promotion gated on the exact pinned input set and all required architecture evidence.

## User communication

Provide a concise status surface distinguishing upstream archive unavailable, metadata refresh/synchronization incomplete, signature/hash/origin verification failure, package/build service unavailable, architecture-specific artifacts delayed/absent, and recovery detected but not yet requalified. Include last observation time, affected channel and architecture, and the source of any upstream status notice. Do not imply KDE Neon endorsement of this project's status display or recovery procedure.

## Safety and non-goals

This work does not authorize APT source rewriting, key installation/rotation, apt update/refresh, package transactions, build-server mutation, upstream infrastructure changes, mirror promotion, or release publication. It does not weaken apt-secure or substitute a locally generated archive for KDE Neon. KDE Neon Editions remains a consumer of upstream package trust and a producer of its own edition artifacts.

## Acceptance criteria

- Offline tests cover transport errors, missing Release responses, stale metadata, signature/hash failures, inconsistent snapshots, and per-architecture absence.
- Edition readiness reports each required architecture independently.
- Exact source/channel/base/suite/component/architecture tuple is pinned in build evidence.
- Cached metadata is visibly historical and cannot satisfy current readiness.
- Recovery requires fresh, complete, authenticated metadata and consistent indexes.
- No unverified fallback, source mutation, key operation, or publication can occur through the health path.
- Build/publication gates consume this evidence without duplicating BDFS userspace build responsibilities.

**Current implementation status:** contract and integration manifest only. No live repository probe, source edit, key operation, package transaction, mirror promotion, ISO build, or publication was performed by this change.
