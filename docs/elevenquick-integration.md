# Eleven Quick Settings in KDE Neon editions

[Eleven Quick Settings](https://github.com/Interested-Deving-1896/elevenquick) is registered as an optional third-party Plasma 6 applet in all four edition manifests.

## Edition policy

The manifests record a pinned source revision, upstream package ID, release version, license, minimum Plasma API, and explicit opt-in status. This is an admission/selection record only. The current ISO build scripts consume the existing OS package lists; they do not yet resolve or install this `plasma_addons` metadata.

The applet is **not automatically included** in any ISO until the package is built and verified. In particular, the metadata must not be interpreted as proof that a Debian package exists in the Neon archive or that the applet has passed a Plasma session test.

## Source and runtime

- Repository: `https://github.com/Interested-Deving-1896/elevenquick`
- Pinned source revision: `22152151ebec4164774ff8ec6603d67f52b4c9ff`
- Upstream package ID: `com.github.flesheatingbug.elevenquick`
- Version: `1.5.0`
- License: `GPL-2.0-or-later`
- Minimum Plasma API: `6.0`
- Package structure: `Plasma/Applet`

It offers quick-setting tiles, Wi-Fi/Bluetooth controls, audio and brightness sliders, application shortcuts, configurable custom tiles, and a D-Bus-backed system-tray view. Optional host tools and services determine which features are available.

## Security and qualification gates

- Install and update in the logged-in user's context; never run its installer, updater, or custom tile commands as root.
- Custom tile commands are opt-in user code and must not be enabled by image defaults.
- Preserve the upstream license and attribution.
- Before image inclusion, produce a reproducible package with an immutable source/artifact URL and verified SHA-256; audit package contents; test install, upgrade, removal, and clean-user session startup; and qualify optional host commands/services.
- Do not use placeholder checksums or claim package availability from source registration alone.

KPort owns package admission and eventual package delivery. This repository owns edition policy and later image integration. The current manifest change is intentionally non-installing.
