# Incus Engine Subsystem integration context

KDE Neon Editions is proposed as the **Linux userspace development/build-host context** for the Linux lane of the [Incus Engine Subsystem](https://github.com/Interested-Deving-1896/Incus-Engine-Subsystem).

This is a host/build-context relationship, not a claim that KDE Neon is the runtime host for every subsystem component or that all components are already buildable on KDE Neon.

## Platform boundaries

The upstream Incus Engine Subsystem maintains its own authoritative [`components.yml`](https://github.com/Interested-Deving-1896/Incus-Engine-Subsystem/blob/main/components.yml) registry. It separates:

- Linux-specific Incus tooling and guest integration — candidate KDE Neon userspace/build context, subject to release, architecture, dependency, and Incus API checks.
- Android and Waydroid guest integration — separate Android build/runtime target.
- macOS-specific tooling — separate macOS target.
- Windows-specific tooling — separate Windows target.
- Incus Image Server — cross-platform image infrastructure with its own deployment and publication controls.

KDE Neon Editions must not become the owner or vendor of these component repositories. Their source, release lifecycle, and compatibility metadata remain in their respective upstream repositories.

## BDFS relationship

BDFS provides the environment/workspace, filesystem snapshot, artifact manifest, integrity, provenance, and safe import/export layer. Its KDE Neon Editions profile references the Incus Engine Subsystem project/userspace profile:

- [BDFS Incus Engine Subsystem environment profile](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/tree/main/environments/incus-engine-subsystem)
- [BDFS KDE Neon Editions profile](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/environments/kde-neon-editions/profile.json)

BDFS keeps the Incus Engine Subsystem integration separate from the specialized IncusOS integration. The profile relationship does not add Incus Engine Subsystem to KDE Neon package sources or automatically install, launch, or configure Incus.

## Build qualification gates

Before enabling a KDE Neon build lane:

1. Pin the KDE Neon base edition/release and the Incus Engine Subsystem source revision.
2. Validate host architecture, package availability, compiler/toolchain versions, and required development libraries.
3. Resolve the Linux toolkit's actual build and runtime dependencies from its own repository.
4. Build in a disposable, least-privilege workspace with no ambient production credentials or Incus host socket.
5. Record source revision, toolchain identity, dependency provenance, build logs, artifact digests, and test results.
6. Exercise the resulting tooling against a disposable Incus test environment before describing runtime compatibility as supported.

Android/Waydroid, macOS, Windows, and image-server lanes require separate target-specific qualification. A successful Linux build must not be generalized to those platforms.

## Current status

This document records an intended integration boundary only. It does not claim a successful KDE Neon build, installable package, Incus runtime test, image import, image publication, or deployment. Those capabilities remain disabled until their respective tests and compatibility evidence exist.

No mirror propagation, host mutation, instance creation, or image publication is part of this documentation change.
