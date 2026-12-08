# ChromiumOS-stage3 reference target: KDE Neon

## Decision

Use **KDE Neon Developer Edition Stable** as the default host-side development, planning, template and primary CI reference for ChromiumOS-stage3's Qt 6/KDE 6 work. The canonical edition matrix and policy are in [`integrations/chromiumos-stage3.json`](../integrations/chromiumos-stage3.json).

This is an integration target, not a decision to rebase ChromiumOS on KDE Neon or to replace ChromiumOS system components.

## Why Developer Stable is the default

The Neon project already separates four meaningful tracks:

| Edition | Intended use in this integration |
|---|---|
| neon-developer-stable | Default development host, interface planning, templates and primary CI baseline |
| neon-testing | Pre-release regression and upgrade testing |
| neon-user | End-user desktop compatibility and smoke testing |
| neon-developer-unstable | Forward-compatibility testing against upcoming Qt/KDE changes |

The stable developer edition gives the project a predictable KDE/Qt baseline. Testing and unstable remain explicit compatibility lanes rather than silently changing the default toolchain.

## Responsibility split

- **KDE Neon:** host OS, Plasma 6/KF6/Qt 6 runtime, developer tools, host-side application packaging, UI prototypes and desktop integration templates.
- **ChromiumOS-stage3:** ChromiumOS manifests, boards, cross-toolchains, GN/Ninja, Portage/eBuild, image composition, boot/recovery/update contracts and platform-specific validation.
- **BDFS:** BDFS Blended Unified Namespace, content-addressed objects, source qualification, provenance and artifact trust lifecycle.
- **KPort:** downstream package catalog and compatibility metadata. It does not replace Portage or install Pacstall packages into a ChromiumOS system image.

Neon packages and root filesystem assumptions must not be copied directly into ChromiumOS images. Cross-target packaging requires a ChromiumOS board/sysroot and native platform dependency metadata.

## Development and test workflow

1. Plan Qt/KDE interfaces and host-side tools against Developer Stable.
2. Maintain reusable Qt/KDE app, service, packaging and CI templates in this repository.
3. Run offline schema, static, unit and unprivileged integration tests on the stable Neon host baseline.
4. Run the same compatibility suite on Neon Testing and User; run forward-compatibility checks on Developer Unstable.
5. Resolve Chromium Browser source through its canonical source/dependency model. Qt WebEngine must use the Chromium snapshot and patchset matched to that exact Qt WebEngine release.
6. Keep ChromiumOS source/build execution in Stage3's pinned manifest, board, toolchain and Portage workflows. Neon is a host environment, not a substitute for those workflows.
7. Exchange only versioned, typed and provenance-bearing descriptors with BDFS and KPort. Artifacts remain quarantined until BDFS independently qualifies them.
8. Promote any cross-build or image test only after board-specific reproducibility, license, SBOM, digest and compatibility gates pass.

## CI and operational safety

This reference contract does not activate the repository's scheduled ISO build orchestration, privileged runner, signing, publishing or upstream mirroring. Initial CI is restricted to offline manifest/schema validation and unprivileged tests. Existing Neon edition pipelines remain separately governed.

No automatic host installation, ChromiumOS image installation, device mutation, firmware flashing, enrollment, vboot signing, production key access or BDFS trust promotion is enabled.

## Relationship to the wider project

- [ChromiumOS-stage3](https://github.com/Interested-Deving-1896/chromiumos-stage3)
- [Btrfs-DwarFS Framework](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework)
- [KPort](https://github.com/Interested-Deving-1896/KPort)
- [Qt WebEngine integration](https://github.com/Interested-Deving-1896/qtwebengine)
- [ChromiumOS-stage3 KDE source engines](https://github.com/Interested-Deving-1896/chromiumos-stage3/blob/main/docs/chromium-kde-source-engines.md)

**Status:** draft reference architecture and machine-readable contract. It does not claim that ChromiumOS can already be built or run as a KDE Neon edition.
