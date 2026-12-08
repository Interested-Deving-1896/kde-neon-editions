# ChromiumOS-stage3 Qt/KDE integration templates

These templates are for host-side developer tools and metadata adapters developed on KDE Neon Developer Stable. They are deliberately separate from the existing Neon ISO build, mirror and publishing templates.

## Contents

- `qt6-kf6-readonly-tool/`: minimal Qt 6 + KF6 host application skeleton; no privileged operations.
- `source-lock.example.json`: immutable source/dependency lock shape for a future Stage3 source adapter.
- `bdfs-artifact-descriptor.example.json`: quarantined BDFS artifact descriptor; digest/provenance are examples, not trusted evidence.
- `kport-package-catalog.example.json`: quarantined KPort package metadata envelope.

## Rules

1. Use Developer Stable as the default developer and primary CI host. Run compatibility tests on Neon Testing/User and forward-compatibility tests on Developer Unstable.
2. Do not run these templates through `build-iso.sh` or the scheduled ISO orchestration.
3. Never source arbitrary upstream shell scripts or execute package hooks during source discovery.
4. Keep ChromiumOS source/build authority in Stage3: repo manifests, boards, sysroots, GN/Ninja and Portage/eBuild.
5. BDFS is authoritative for its Blended Unified Namespace, provenance and artifact qualification. A quarantined descriptor is not installable.
6. KPort metadata is not a Portage/eBuild replacement and does not authorize Pacstall installation into ChromiumOS.
7. Do not add device flashing, firmware, enrollment, vboot signing, privileged runner, production secret or host-install behavior to this template set.

These are scaffolds for interface planning and offline tests, not a working ChromiumOS build or artifact installer.
