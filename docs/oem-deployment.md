# KDE neon OEM deployment profile

## Purpose

OEM is a deployment mode layered over an existing KDE neon edition, not a fifth software edition. It describes the controlled handoff from factory preparation to the recipient's first-run setup.

The initial profile is deliberately **design-only and disabled**. It does not modify Calamares configuration, partition disks, create accounts, activate remote management, publish images, or provision hardware. Calamares module names and configuration must be verified against the exact upstream version before an executable installer profile is introduced.

## Two-stage experience

### Factory stage

The integrator selects an existing edition and qualified target, builds the image, applies approved non-secret customizations, verifies provenance/signatures and runs QA. The factory stage must not create the recipient's personal account or embed credentials.

### Recipient stage

The recipient completes locale, keyboard, timezone, hostname and personal account setup through the supported installer/first-boot flow. If upstream's OEM implementation requires a temporary staging account, its lifecycle must be verified against the pinned Calamares version: it must not use a shared default password, must not retain privileged access after handoff, and must be removed or securely disabled before delivery.

## Profile contract

The JSON profile in `kde-neon-editions/configs/oem/desktop-user.json` is a declarative contract, not a Calamares configuration file.

- It composes with the existing `user` edition and does not change edition defaults.
- Initial architecture is `amd64`, matching the currently published 64-bit KDE neon live images. Other architectures require explicit upstream image and installer qualification.
- Calamares module configuration remains unresolved until pinned-version verification. Do not copy guessed module names into production config.
- Network-dependent account enrollment, telemetry, cloud registration and remote management are disabled by default.
- Disk encryption is an explicit recipient/factory policy choice and must be reported only when actually verified.
- Image build, signature verification, VM boot, hardware QA and recipient handoff are separate result states.

## Lifecycle and safety gates

1. Validate the profile offline.
2. Resolve the edition and source revisions without modifying the host.
3. Build an artifact in an isolated builder.
4. Verify checksums, signatures, package/source manifests and license metadata.
5. Boot a disposable VM when supported; record that this is not hardware qualification.
6. Perform hardware-specific QA through a separately authorized test process.
7. Verify factory state and remove/disable all staging identities and factory-only material.
8. Generate a handoff report; recipient setup is an explicit interactive step.
9. Provide an explicit recovery/reinstall path. Never auto-wipe a host or write firmware/bootloader state.

No passwords, tokens, private keys, recovery secrets, user data or credential-bearing cloud-init content may appear in profile files, logs, CI artifacts or image metadata.

## Integration boundaries

- **KDE neon / Calamares:** authoritative installer implementation and module semantics.
- **This repository:** edition composition, OEM profile, release/handoff contract and edition-specific QA.
- **KPort:** source provenance, dependency/build orchestration and artifact metadata; it must not bypass installer policy.
- **BDFS:** artifact staging, filesystem verification, image import/export and lifecycle evidence.
- **KIM / Incus:** optional disposable VM qualification and image transport; VM success is not physical hardware certification.
- **AAME:** future provider-neutral account capability metadata only; it is not an account authority, credential store or enrollment agent.

## Qualification matrix

| Target | Initial status | Reason |
|---|---|---|
| Desktop User, amd64 | Design-only | Initial profile target; Calamares version/module path still requires verification |
| Desktop Testing / Developer Stable / Developer Unstable | Not qualified | Must be independently tested against their edition and installer inputs |
| Mobile | Not qualified | Separate shell, hardware and installer qualification |
| Bigscreen | Not qualified | Separate shell, hardware and installer qualification |
| Non-amd64 | Not qualified | Requires published upstream image and installer support evidence |
| Incus VM | Planned test target | Useful for lifecycle smoke tests, not hardware certification |

## References

- [KDE neon OEM installation guide](https://userbase.kde.org/Neon/Installation/OEM)
- [KDE neon live images and signatures](https://neon.kde.org/download/download)
- [KDE neon historical Calamares OEM implementation note](https://blog.neon.kde.org/2020/08/10/kde-neon-rebased-on-20-04/)

The historical implementation note is evidence that KDE neon has implemented OEM mode before; it is not proof that a particular current ISO or Calamares version has the same behavior.
