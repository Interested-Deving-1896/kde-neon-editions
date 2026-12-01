# TUXEDO hardware support in KDE Neon editions

## Source repositories

- [tuxedo-drivers](https://github.com/Interested-Deving-1896/tuxedo-drivers) is a read-only GitHub mirror of [TUXEDO's GitLab driver package](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers). The project builds external modules and provides Debian/RPM package targets.
- [tuxedo_linux](https://github.com/Interested-Deving-1896/tuxedo_linux) is a read-only mirror of TUXEDO's vendor Linux kernel source. The current default branch is `tuxedo-6.5-22.04`; upstream contributions belong at [TUXEDO's GitLab Linux project](https://gitlab.com/tuxedocomputers/development/packages/linux).

## KDE Neon integration

KDE Neon editions should consume TUXEDO support as an optional, hardware-specific package/repository layer. Keep the standard Neon kernel and base image unchanged unless a selected edition explicitly opts into a validated TUXEDO kernel/driver combination.

- Detect and record TUXEDO hardware without installing or loading modules.
- Resolve driver package availability for the exact Neon/Ubuntu base release, architecture and kernel ABI.
- Keep driver packages separate from desktop/Plasma packages and make installation opt-in.
- Verify package origin, signatures, dependencies, licensing and rollback behavior.
- Do not assume that the vendor's 6.5/22.04 kernel branch is compatible with every current Neon edition.

## Status

This document records the source relationship and integration contract. No APT repository, package build, kernel switch, automatic installation, or hardware validation is enabled by this change.
