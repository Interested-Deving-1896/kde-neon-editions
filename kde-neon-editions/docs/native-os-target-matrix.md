# Native OS target matrix

This project currently contains KDE Neon edition manifests built around Ubuntu package archives and Ubuntu package names. Those manifests describe the Ubuntu-based Neon editions; they are not generic package manifests for every OS that can run KDE software.

## Separate build lanes

| Lane | Base system and packaging | Integration rule |
|---|---|---|
| KDE Neon Linux editions | Ubuntu base, Neon archive and Debian package tooling | Continue using the existing edition manifests and Linux image/installer pipeline |
| FreeBSD KDE desktop | Native FreeBSD base, ports/packages and FreeBSD boot/service model | Create a native FreeBSD build and packaging adapter; do not reuse Ubuntu package lists or Linux boot scripts |
| ravynOS KDE desktop | Native ravynOS/Darwin-XNU base and ravynOS build, SDK and EFI lifecycle | Integrate against ravynOS-native interfaces and its own source/build graph; do not treat it as a Linux Neon derivative |
| Linux-hosted XNU experiment | Linux host with xnulinux modules | Optional Linux-hosted experiment only; not a dependency or runtime lane for FreeBSD or ravynOS |

## Shared upstream, separate platform adapters

The reusable layer should be KDE upstream source identity, immutable revisions, source signatures/checksums, build metadata, patch provenance, package manifests expressed in platform-neutral metadata, and test result records.

Each operating-system lane owns:
- dependency resolution and package naming;
- compiler, SDK and ABI constraints;
- kernel-facing components and drivers;
- service management and desktop integration;
- bootloader, installer and image assembly;
- signing, release and hardware qualification.

A shared source manifest must not imply shared binary compatibility. Linux ELF binaries, FreeBSD binaries and Darwin/Mach-O binaries are separate artifacts unless a specific compatibility layer is explicitly designed and tested.

## Manifest requirements

Every target manifest should declare:
- target OS and release/version;
- target architecture and ABI;
- native package/build backend;
- KDE source branch or immutable revision;
- required SDK/toolchain versions;
- kernel-facing feature requirements;
- artifact formats and installer/boot integration;
- validation jobs and evidence references.

Unknown capabilities must remain unknown and block release qualification. A successful source fetch or package-manifest parse is not evidence that a native image boots or that hardware support works.

## xnulinux boundary

xnulinux is an XNU-on-Linux architecture. It must not be used as a FreeBSD kernel port, a ravynOS bootloader, or a substitute for native ravynOS XNU integration. Do not create freebsd-xnu or RavynOS-xnu forks from xnulinux. A future FreeBSD-native XNU experiment would be a separately scoped kernel-port project with its own host-services, ABI, interrupt, memory and boot architecture.
