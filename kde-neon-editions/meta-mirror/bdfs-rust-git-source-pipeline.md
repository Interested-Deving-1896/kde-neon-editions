# KPort BDFS Rust Git-Source Consumption Pipeline

## Purpose

KPort consumes the same immutable source lineage as FSA and BDFS. It does not create a parallel Git ingestion path and does not treat a successful upstream pipeline as permission to build, publish, or activate packages.

## Evidence chain

1. **FSA source release:** require a verified `fsa-rust-git-source-v1` manifest bound to the exact repository identity, 40-character source revision, source-release ID, Rust artifact SHA-256, and a successful *live* Full Chain Flush attestation.
2. **BDFS BTRFS handoff:** require a `bdfs-btr-fs-git-source-plan-v1` record naming the existing `integrations/btr-fs-git` backend and its `local_commit` operation. The source revision must match the FSA source revision.
3. **BDFS namespace qualification:** before KPort can treat a source as package input, BDFS must later provide an independently verified snapshot receipt and namespace object identity. A plan-only record is not a completed snapshot and is not ingest evidence.
4. **KPort package qualification:** KPort must independently validate package recipe and dependency locks, target KDE Neon edition/base release/architecture, build environment, reproducibility result, SBOM/license data, package metadata, artifact digest, and trust/provenance.
5. **Catalog projection:** only a BDFS-eligible package manifest may be projected into KPort's read-only catalog/AppStream-compatible metadata. Discover registration and repository publication remain separately gated.

## Current implementation boundary

The schema in this directory is a **plan-only handoff contract**. It validates the expected lineage and deliberately requires the BDFS snapshot record to remain `plan_only`. It does not execute BFG, create a BTRFS snapshot, fetch a remote Git repository, ingest namespace objects, build a package, register a Discover backend, activate APT sources, or publish an AppStream/repository endpoint.

This accurately reflects the current BDFS `btr-fs-git` pipeline contract: it reuses the local BTRFS snapshot/commit integration; it is not asserted to be a general-purpose remote Git clone/fetch client.

## Required future transition

A future executor must accept only a verified BDFS snapshot receipt with exact subvolume identity, source revision, snapshot/object digest and trusted verifier evidence. It must then pass the package-specific qualification gates above. Filesystem writes, namespace ingestion, package builds, package signing, Discover registration, repository activation and publication each require their own implementation, CI evidence and applicable #1011 authorization. A source manifest, snapshot plan, or successful Full Chain Flush cannot authorize those actions.

## Contract

- `source.revision == bdfs_snapshot.source_revision`.
- The Rust artifact digest and Full Chain Flush attestation are carried forward, not regenerated or guessed by KPort.
- A plan-only BTRFS record cannot be presented as a completed snapshot or an installable package.
- KPort remains a consumer: it cannot upgrade BDFS trust state or make an ineligible component eligible.
