# KDE Neon Tri-Kernel Profile

**Status:** proposed, opt-in integration contract. Existing KDE Neon defaults remain unchanged.

## Ordered kernel set

1. **Liqxanmod** — primary/default kernel.
2. **Liquorix Unified Kernel** — first fallback.
3. **XanMod Unified Kernel** — second fallback.

These are three independently built and packaged kernel families. This is not a merged kernel binary or patch stack.

## Ownership

- BDFS owns the versioned profile manifest, immutable artifact identity, compatibility evidence and lifecycle policy.
- Each kernel repository owns its source, patches, configuration, build and packages.
- KDE Neon Editions owns Ubuntu/Neon package resolution, edition composition, bootloader integration and image tests.

## Requirements

- Resolve image, matching headers and module packages independently for every Neon base release and architecture.
- Validate dependency closure, package coexistence, kernel ABI, initramfs pairing, firmware dependencies, signing and Secure Boot/lockdown without weakening platform policy.
- Keep all three kernels installed where supported; protect both fallbacks and preserve a separate known-good distro recovery kernel.
- Select Liqxanmod as preferred only after package and boot-entry validation.
- Distinguish preferred, installed, boot-entry-verified, currently-running, boot-verified and workload-validated states.
- Use separate GRUB/systemd-boot adapters and automatic rollback only where reliable boot-success accounting is supported and tested.
- Keep the profile opt-in until disposable-VM boot, fallback, recovery and desktop tests pass.

## kexec boundary

kexec is a warm handoff while a host is already running. It cannot recover a machine whose primary kernel failed to boot. Keep KDE Neon #22 and BDFS #132/#133 separate from this bootloader fallback chain. Never invoke kexec from image builds, CI or automatic fallback logic.

## Validation and safety

Test package coexistence, primary boot, fallback to Liquorix, fallback to XanMod, and recovery to the distro entry in disposable VMs. Validate BDFS module compatibility separately for each exact kernel build. No host package installation, bootloader/EFI mutation, Secure Boot change, firmware flashing, release publication or mirror propagation is part of this documentation contract.

## Related work

- KDE Neon tracking: [#26](https://github.com/Interested-Deving-1896/kde-neon-editions/issues/26)
- BDFS orchestration: [#146](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/issues/146)
- kexec evaluation: [#22](https://github.com/Interested-Deving-1896/kde-neon-editions/issues/22)
