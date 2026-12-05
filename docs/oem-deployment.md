# KDE neon OEM deployment profile

## Purpose

OEM is a deployment mode layered over an existing KDE neon edition, not a fifth software edition. It describes the controlled handoff from factory image preparation to the recipient's first-run setup.

The initial profile is deliberately **design-only and disabled**. It does not modify Calamares configuration, partition disks, create accounts, activate remote management, publish images, or provision hardware.

## Important Calamares distinction

Calamares documents two separate OEM concerns:

- **Pre-delivery imaging (phase-0):** the upstream Calamares OEM guide explicitly says this phase is not implemented by Calamares. Factory image creation must therefore remain an independent, isolated image-build/provisioning pipeline; this project must not claim that Calamares performs it.
- **Post-delivery setup (phase-1):** Calamares supports a setup-program mode for a system already installed on the device. Its settings.conf uses dont-chroot: true; the current configuration model also exposes oem-setup. The exact module sequence and KDE neon integration still require verification against the pinned package/source revision.

Calamares configuration belongs in a distribution-owned configuration package (normally under /etc/calamares), not in edits to upstream sample configuration. This repository will only add executable Calamares configuration after the exact KDE neon package version, module set, settings, branding, and first-boot integration have been inspected and tested.

KDE neon's own 2024 development notes reported that OEM mode had stopped working during the Plasma 6 transition and required porting. This is a concrete reason not to infer current functionality from the older 2020 announcement that OEM mode had once been implemented.

### Source-level evidence found (historical, not a current package pin)

The KDE neon `calamares-settings` commit archive exposes a concrete implementation on the `slideshow-refactor` branch in April 2024:

- Commit [7a7a2c643a1b0747764ead89afec51c051d9be60](https://invent.kde.org/neon/neon/calamares-settings/-/commit/7a7a2c643a1b0747764ead89afec51c051d9be60) ports the OEM preparation UI from Plasma 5 tooling to Plasma 6 tooling: `kwriteconfig6`, `kpackagetool6`, and the Qt 6 `qdbus` path.
- Commit [b02286fd01a5fded1095c0ed1914a68b13af2dde](https://invent.kde.org/neon/neon/calamares-settings/-/commit/b02286fd01a5fded1095c0ed1914a68b13af2dde) shows separate `oem-prepare` and `oem-config` trees, shell-process modules, an OEM UID helper, SDDM autologin configuration for an `oem` account (UID 900 in the shown helper), and an undo path that removes OEM SDDM configuration, disables the OEM SDDM service, restores the normal SDDM service and graphical target, and writes a completion marker.
- Commit [e20c59080054524cf3971014240a1943ef11abf8](https://invent.kde.org/neon/neon/calamares-settings/-/commit/e20c59080054524cf3971014240a1943ef11abf8) changes the OEM configuration target dependency from `basic.target` to `multi-user.target` after a blank-screen failure.
- A later `Neon/release` commit [004495653a5dc165f03c86afda574abb3e9d1b27](https://invent.kde.org/neon/neon/calamares-settings/-/commit/004495653a5dc165f03c86afda574abb3e9d1b27) demonstrates that the Calamares settings repository continued to receive release-branch maintenance in 2025. It does not establish that the historical OEM flow remains enabled or unchanged.

This is enough to identify the real integration surface, but **not** enough to copy the old module list or enable OEM mode. The commits are historical branch evidence, not a verified commit of the exact Calamares-settings package installed in a current KDE neon ISO.

Before implementation, pin and inspect the actual ISO's package versions and source revision, then trace both OEM trees end-to-end: account creation/UID allocation, password and sudo policy, autologin scope, first-run launch, every cleanup/undo branch, service/target transitions, error handling, logs, and reboot behavior. In particular, prove cleanup is idempotent and fail-closed, removes factory-only identity and material, and cannot leave an autologin or privileged staging account behind. A successful cleanup marker alone is not proof that these conditions hold.


### Package archive candidate identified

The official KDE neon archive currently exposes a User/release source package named `calamares-settings_0.0+p24.04+vrelease+git20260616.1154` (source tarball and binary package dated 2026-06-16) in the [User package archive](https://origin.archive.neon.kde.org/user/pool/main/c/calamares-settings/). The Unstable archive separately exposes `calamares-settings_0.0+p24.04+vunstable+git20261202.0323` (2026-12-02) in its [Unstable package archive](https://origin.archive.neon.kde.org/unstable/pool/main/c/calamares-settings/).

These are useful source/package candidates for the next audit, not proof of the package installed in any particular ISO. The profile must not select one based only on channel naming or archive recency: the exact edition ISO build manifest and installed package metadata must establish the package version, and the corresponding source tarball must be inspected before module configuration is authored.

## Two-stage experience

### Factory stage

The integrator selects an existing edition and qualified target, builds the image in an isolated pipeline, applies approved non-secret customizations, verifies provenance/signatures and runs QA. Factory imaging is not represented as a Calamares phase-0 operation. The factory stage must not create the recipient's personal account or embed credentials.

### Recipient stage

The recipient completes locale, keyboard, timezone, hostname and personal account setup through a verified post-delivery first-run flow. If the pinned KDE neon implementation requires a temporary staging account, its lifecycle must be verified: it must not use a shared default password, must not retain privileged access after handoff, and must be removed or securely disabled before delivery. The current configuration remains non-executable until this is proven.

## Profile contract

The JSON profile in kde-neon-editions/configs/oem/desktop-user.json is a declarative contract, not a Calamares configuration file.

- It composes with the existing user edition and does not change edition defaults.
- Initial architecture is amd64; other architectures require explicit upstream image and installer qualification.
- Calamares is designated for post-delivery setup only. Factory imaging is external to Calamares phase-0.
- Calamares module configuration remains unresolved until pinned-version verification. Do not copy guessed module names into production config.
- Network-dependent account enrollment, telemetry, cloud registration and remote management are disabled by default.
- Disk encryption is an explicit recipient/factory policy choice and must be reported only when actually verified.
- Image build, signature verification, VM boot, hardware QA and recipient handoff are separate result states.

## Lifecycle and safety gates

1. Validate the profile offline.
2. Resolve edition and source revisions without modifying the host.
3. Build an artifact in an isolated builder; do not label this a Calamares phase-0 workflow.
4. Verify checksums, signatures, package/source manifests and license metadata.
5. Boot a disposable VM when supported; record that this is not hardware qualification.
6. Perform hardware-specific QA through a separately authorized test process.
7. Verify factory state and remove/disable all staging identities and factory-only material.
8. Generate a handoff report; recipient setup is an explicit interactive step.
9. Provide an explicit recovery/reinstall path. Never auto-wipe a host or write firmware/bootloader state.

No passwords, tokens, private keys, recovery secrets, user data or credential-bearing cloud-init content may appear in profile files, logs, CI artifacts or image metadata.

## Integration boundaries

- **KDE neon / Calamares:** authoritative post-delivery setup implementation and module semantics.
- **This repository:** edition composition, OEM profile, release/handoff contract and edition-specific QA.
- **KPort:** source provenance, dependency/build orchestration and artifact metadata; it must not bypass installer policy.
- **BDFS:** artifact staging, filesystem verification, image import/export and lifecycle evidence.
- **KIM / Incus:** optional disposable VM qualification and image transport; VM success is not physical hardware certification.
- **AAME:** future provider-neutral account capability metadata only; it is not an account authority, credential store or enrollment agent.

## Qualification matrix

| Target | Initial status | Reason |
|---|---|---|
| Desktop User, amd64 | Design-only | Initial profile target; current KDE neon Calamares package and first-run integration are not pinned/qualified |
| Desktop Testing / Developer Stable / Developer Unstable | Not qualified | Must be independently tested against their edition and installer inputs |
| Mobile | Not qualified | Separate shell, hardware and installer qualification |
| Bigscreen | Not qualified | Separate shell, hardware and installer qualification |
| Non-amd64 | Not qualified | Requires published upstream image and installer support evidence |
| Incus VM | Planned test target | Useful for lifecycle smoke tests, not hardware certification |

## References

- [KDE neon OEM installation guide](https://userbase.kde.org/Neon/Installation/OEM)
- [Calamares OEM deployment guide](https://github-wiki-see.page/m/calamares/calamares/wiki/Deploy-OEM)
- [Calamares configuration guide](https://calamares.codeberg.page/docs/deploy-configuration/)
- [KDE neon 2024 development notes](https://blog.neon.kde.org/2024/)
- [KDE neon historical OEM implementation note](https://blog.neon.kde.org/2020/08/10/kde-neon-rebased-on-20-04/)

These sources establish upstream concepts and historical behavior, not current qualification of a specific KDE neon ISO or Calamares package.
