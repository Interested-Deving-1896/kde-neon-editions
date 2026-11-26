# KDE Neon Tri-Kernel Profile

**Status:** proposed, opt-in integration contract. No existing KDE Neon edition default is changed.

## Ordered kernel set

The profile consumes the BDFS tri-kernel contract with this exact priority:

1. **Liqxanmod** — primary/default kernel.
2. **Liquorix Unified Kernel** — first fallback.
3. **XanMod Unified Kernel** — second fallback.

These remain three independently built and packaged kernel families. The profile does not merge their source trees, patch stacks or binaries.

## Responsibility split

- BDFS provides the authoritative profile manifest, immutable artifact identity, compatibility evidence and lifecycle policy.
- Each kernel repository owns its own source, patches, configuration, package names, headers and release provenance.
- KDE Neon Editions resolves and composes Ubuntu/Neon-native package sets, initramfs integration, bootloader entries and image tests.
- KDE Neon must not reimplement kernel build orchestration or infer compatibility from a package filename.

## Composition requirements

For every supported Neon base release and architecture:

- Resolve separate image, headers and module packages for all three kernel families.
- Verify package dependency closure, package naming/coexistence, architecture, kernel release, initramfs generation and firmware dependencies.
- Validate signing and Secure Boot/shim/lockdown behavior without weakening platform policy.
- Keep all three installed where supported; cleanup must not remove either fallback or the known-good distro recovery kernel.
- Select Liqxanmod as preferred only after package and boot-entry validation.
- Report preferred, installed, boot-entry-verified, currently-running, boot-verified and workload-validated as distinct states.

## Bootloader behavior

GRUB and systemd-boot require separate adapters and independent qualification. Use automatic boot-attempt rollback only where reliable boot-success accounting is supported and tested. Preserve the distro recovery entry outside the three-kernel rotation.

A failed boot is not equivalent to an application failing to respond after boot. Define and test the boot-success signal, timeout, retry count and recovery path for each supported bootloader/platform combination.

## kexec boundary

kexec is an optional warm handoff while a host is already running. It cannot recover a machine whose primary kernel failed to boot. Keep KDE Neon #22 and BDFS #132/#133 separate from this bootloader fallback chain. Do not invoke kexec from image builds, CI, or automatic fallback logic.

## Validation gates

- Validate BDFS profile schema and immutable source/artifact identities.
- Test package coexistence and removal protection in disposable Neon VMs.
- Demonstrate primary Liqxanmod boot, fallback to Liquorix, fallback to XanMod, and recovery to the distro entry after simulated failures.
- Validate BDFS module compatibility separately for each exact kernel build.
- Test suspend/resume, storage, networking, graphics and desktop startup on suitable VM/hardware targets.
- Keep the profile experimental and opt-in until the relevant evidence exists.

No host package installation, bootloader edits, EFI/NVRAM writes, Secure Boot changes, firmware flashing, image publication or mirror propagation is part of this documentation contract.

## Related work

- KDE Neon implementation tracking: [#26](https://github.com/Interested-Deving-1896/kde-neon-editions/issues/26)
- BDFS orchestration contract: [#146](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/issues/146)
- Optional kexec evaluation: [#22](https://github.com/Interested-Deving-1896/kde-neon-editions/issues/22)
