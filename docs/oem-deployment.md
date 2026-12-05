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


## Display-manager strategy: Plasma Login Manager and SDDM

The OEM profile must treat the display manager as a separately selected system component. It must not couple the OEM first-boot/account lifecycle to either display manager.

### Current upstream direction

KDE's Plasma Login Manager (PLM) is a new Plasma-integrated display manager forked from SDDM. It provides its own greeter, wallpaper-plugin integration and System Settings KCM. KDE's stated rationale is tighter integration with Plasma facilities that are awkward to reproduce inside SDDM's desktop-neutral greeter architecture. KDE has described PLM as a replacement for SDDM, but the transition is distribution-controlled rather than mandatory for every Plasma 6.6 installation. KDE's Plasma 6.6 beta announcement explicitly said distributions may transition on their own schedule and may remain on SDDM where PLM's systemd requirement is unsuitable.

The Fedora KDE 44 change proposal is useful evidence that a major distribution is planning/implementing the switch, including package, SELinux, service-preset and QA work. It is not evidence that KDE neon has already packaged, enabled or qualified PLM. KDE neon must make and verify its own decision.

### Components are not interchangeable

- **plasma-login-manager** is the display-manager daemon/backend and service integration.
- **Plasma Login frontend/KCM** is the new greeter and Plasma System Settings integration delivered with the PLM project; it is not the old `sddm-kcm` package.
- **sddm-kcm** is only the SDDM System Settings configuration module. It configures SDDM themes, wallpaper, autologin and session preferences; it is not SDDM itself and it is not a generic login-manager settings interface.
- **Plasma Setup** is a separate KDE project specifically intended for OEM recipient setup. It is not Plasma Login Manager. KDE's Plasma 6.6 announcement warns that enabling Plasma Setup on an already configured/upgrade-path system can cause a temporary-user setup screen at next boot. This makes it a candidate for a dedicated OEM integration audit, not something to enable casually or conflate with the greeter.

### Proposed policy for kde-neon-editions

1. Keep the OEM contract display-manager-neutral. The first profile remains disabled/design-only.
2. Add a future explicit selection such as `display_manager.provider` with values `plasma-login-manager` or `sddm`, plus a pinned package/source revision and qualification record. Do not infer the choice from the presence of a package.
3. Prefer PLM for a new KDE neon OEM image only after KDE neon confirms package availability and the full boot/login/greeter/session/lock/recovery matrix passes on the exact edition image.
4. Retain SDDM as a compatibility/fallback option for editions, hardware, deployment environments or downstreams that are not yet qualified for PLM. Do not label it removed or unsupported merely because PLM is the strategic direction.
5. Install/configure only the KCM that matches the selected provider. PLM selection must not carry `sddm-kcm` as its settings UI; SDDM selection may use `sddm-kcm` where the matching package is supported.
6. Never enable both display-manager services as competing boot display managers. A migration must explicitly select one service, verify the target/service symlinks and rollback path, and test reboot recovery in a disposable VM.
7. Treat systemd as a hard PLM prerequisite. Any target without a supported systemd environment remains on the separately qualified SDDM path or is marked unsupported; do not shim around the requirement.
8. Keep autologin disabled outside a narrowly scoped, temporary and audited OEM staging flow. If an OEM staging identity is required, its creation, authorization, expiration, cleanup and reboot behavior must be proven independently of the selected display manager.

### Security and qualification gates

PLM must receive a dedicated privileged-helper and D-Bus policy audit before it becomes the default in a factory image. In particular, openSUSE's published review of PLM 6.6.2 identified defense-in-depth weaknesses in `plasmaloginauthhelper` (CVE-2026-25710). This is not a reason to reject PLM categorically; it is a concrete reason to pin a reviewed release, verify upstream fixes and downstream security advisories, and test the installed helper's authorization boundaries before enabling it. No OEM image may ship a vulnerable/unreviewed helper simply because the greeter launches successfully.

The qualification matrix for each provider must cover: package provenance and signatures; systemd unit and display-manager selection; cold boot and reboot; Wayland session startup and logout; multi-user/session selection; keyboard layout and accessibility; multi-monitor and HiDPI behavior; suspend/resume and power controls; autologin disabled-by-default; greeter theme/wallpaper policy; failure recovery and fallback; and removal/rollback without leaving conflicting services or privileged staging identities.

### Repository integration

- `plasma-login-manager`: upstream source mirror and build/provenance input for PLM. The current Interested-Deving-1896 fork is behind KDE upstream and its README is still a template; synchronize/audit it before using it as a production source pin.
- `sddm-kcm`: SDDM-only settings UI source. Its current fork README describes a Qt 5 / KDE Frameworks 5 dependency set, so verify its actual branch and package compatibility before using it for a Plasma 6 KDE neon build. Do not use it to configure PLM.
- `kde-neon-editions`: selects one qualified provider per image and owns the edition/OEM policy and test matrix.
- `KPort`: pins and builds the selected source/package set with provenance; it must not silently switch the active display manager.
- `BDFS/KIM`: transports and tests disposable images/VMs; a successful VM test is not physical hardware certification.

No provider is selected in the current JSON profile. The existing design-only status remains unchanged until the exact KDE neon ISO/package inputs, source revisions, security review and boot/login qualification are complete.

### References

- [KDE Plasma Login Manager upstream README](https://github.com/KDE/plasma-login-manager)
- [KDE roadmap for a modern Plasma Login Manager](https://planet.kde.org/david-edmundson-2025-03-26-a-roadmap-for-a-modern-plasma-login-manager/)
- [KDE Plasma 6.6 beta announcement and distribution guidance](https://mail.kde.org/pipermail/plasma-devel/2026-January/123857.html)
- [Fedora KDE 44 Plasma Login Manager change proposal](https://fedoraproject.org/wiki/Changes/PlasmaLoginManager)
- [openSUSE security review of plasma-login-manager 6.6.2](https://security.opensuse.org/2026/04/27/plasma-login-manager.html)
- [KDE sddm-kcm upstream README](https://github.com/KDE/sddm-kcm)
- [KDE Plasma Setup announcement context](https://mail.kde.org/pipermail/plasma-devel/2026-January/123857.html)
