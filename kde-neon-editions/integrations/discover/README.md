# KDE Discover integration

**Status: existing distro package remains default; user fork and KPort backend are separate candidates.**

The KDE Neon edition manifests already include the distribution-provided Discover package and optional Flatpak/Snap backends. This integration records the maintained Discover fork as a separately testable source candidate and defines how a future KPort backend could be selected by an edition without changing current defaults.

## Discover application fork

- Maintained fork: https://github.com/Interested-Deving-1896/discover
- Upstream parent: https://github.com/KDE/discover
- Homepage: https://invent.kde.org/plasma/discover
- Observed fork version: 6.6.80
- Source branch: master
- Immutable source revision: not yet pinned

## Integration policy

1. Keep the distro-provided plasma-discover package in all current edition manifests.
2. Do not replace it with the fork until its source revision, upstream divergence, license, package dependencies, and backend compatibility are audited.
3. Build the fork as a separate candidate package in an isolated build environment.
4. Verify PackageKit, Flatpak, Snap, and other enabled backends independently; backend availability depends on the target image and build dependencies.
5. Keep the candidate package distinguishable from the distro package to avoid file ownership and upgrade conflicts.
6. Only promote it to an edition manifest after install/upgrade/remove tests and booted-image smoke tests pass.

## KPort as a Discover backend

KPort itself is intended to become a native package-provider backend for KDE Discover. This is distinct from packaging the Discover application or the maintained Discover fork.

- KPort remains the authoritative package source, metadata owner, dependency resolver and transaction coordinator.
- Discover remains the graphical frontend.
- A KPort-owned backend plugin translates Discover's backend API to a versioned, narrow KPort service/API.
- The backend must coexist with PackageKit, Flatpak and Snap and must not replace or shadow their package ownership.
- Repository search results are data, not executable instructions. The plugin must never scrape or execute pacscripts.
- Install/update/remove remain disabled until KPort has a reviewed authorization boundary, dependency/conflict planning, explicit privilege handling, cancellation, audit and recovery semantics.
- The initial implementation should be read-only (capabilities, repository health, package search/details and updates), followed by dry-run transaction planning, then controlled mutations after end-to-end tests.

See the KPort-owned architecture contract: https://github.com/Interested-Deving-1896/KPort/pull/51

## Edition policy

This repository owns edition selection and image-level inclusion. A future optional backend package record may be added only after KPort publishes a reproducible, integrity-verified package and the plugin passes install/upgrade/remove tests plus booted Plasma session tests for each supported Discover/KF6 target.

The existing manifests and current build scripts must not install or enable the backend merely because a metadata record exists. Keep the distro Discover backend set and all current edition defaults intact until qualification is complete.

## Current state

- Existing Neon Discover package: retained.
- User-maintained Discover fork: candidate only; source pin and divergence audit pending.
- KPort native backend plugin: not implemented.
- Stable KPort read API / local service: not yet demonstrated.
- KPort transaction operations through Discover: disabled.
- Automatic replacement or default enablement in edition manifests: disabled.
