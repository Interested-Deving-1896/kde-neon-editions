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
