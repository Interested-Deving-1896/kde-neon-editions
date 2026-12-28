# Calamares integration: UltraSwitch and KIM

## Purpose

KDE Neon editions may eventually offer an optional migration experience during installation. Calamares coordinates the user experience; it does not own data migration or Incus lifecycle.

## Component wiring

`Calamares Qt ViewStep → authenticated local KIM API → BDFS/UltraSwitch → IES → Incus guest`

- **Calamares Qt ViewStep**: present source selection, capability/compatibility results, a reviewed immutable plan, explicit consent, progress, cancellation and safe failure. The interactive page must be implemented as a supported Calamares ViewStep (C++/Qt Widgets or QML, according to the exact packaged Calamares version).
- **Calamares Python job module**: orchestration-only glue. The existing `ultraswitchmigration` Python job is a disabled-by-default fail-closed scaffold; it is not an interactive page and must not be represented as one.
- **BDFS**: source inventory, backup staging, integrity verification and recovery metadata.
- **UltraSwitch**: optional source/transfer adapter, only after protocol, implementation and license review.
- **IES**: versioned guest capability, lifecycle and import contracts.
- **KIM**: authenticated application-facing guest lifecycle and migration API.
- **System Settings**: post-install desktop entry point using the same contract and KIM authorization model.

The canonical message schema is the [IES Desktop Migration Contract v1](https://github.com/Interested-Deving-1896/Incus-Engine-Subsystem/blob/main/schemas/desktop-migration/v1/contract.schema.json). The schema is a transport-neutral contract, not a live migration service.

## Implementation and packaging boundary

The source repository's ISO build script clones `seeds`, `livecd-rootfs`, `calamares-settings` and `settings` from the configured internal GitLab group. It copies the cloned `calamares-settings` tree into `/etc/calamares`; the edition manifests currently install the `calamares` and `calamares-settings-neon` packages.

Consequently, adding a ViewStep source file or Python module to this repository does not, by itself, make it part of a built ISO. A complete packaging change must:
1. Pin and qualify the Calamares/Qt version actually installed by each supported edition.
2. Build the ViewStep against that exact Calamares plugin ABI and Qt version.
3. Package and install the plugin binary, descriptor/configuration and any required resources through the actual package/build source used by the ISO pipeline (including the configured `calamares-settings` source where appropriate).
4. Add fixture-backed UI and package-install tests, plus a test proving the module is absent/disabled in every edition until all gates pass.
5. Verify the built ISO contains the intended files without enabling the migration path.

Do not change the active edition `settings.conf` files or add the plugin to a release image while KIM authentication, backend conformance, independent review and isolated restore testing remain incomplete.

## ViewStep requirements

The eventual interactive page should:
1. Discover only a documented, authenticated local KIM service.
2. Validate capability, plan, progress and result messages against contract version 1.0.
3. Show source selection, portability class, destination, capacity estimates and warnings.
4. Present an immutable plan and bind explicit user approval to its plan ID and selected actions.
5. Request progress and cancellation through the service API; never call Incus directly.
6. Treat service absence, incompatibility, authorization failure, cancellation, timeout and backend failure as non-fatal to ordinary OS installation.

No privileged operation may occur before explicit consent. Migration failure or cancellation must never block ordinary OS installation.

## KDE Neon edition policy

- **Stable/User**: keep the ViewStep absent/disabled until supported backends pass conformance, independent security review and isolated restore tests.
- **Developer**: may expose opt-in diagnostics and fixture-backed test mode, without live data movement.
- **Testing/Unstable**: may exercise newer contract versions only behind explicit opt-in and the same authorization gates.
- No edition may silently select source disks, repartition disks, overwrite guests or delete source data.

## Current status

The merged Python job scaffold performs no discovery, provisioning, transfer, restore, shell execution or network access. No interactive Qt ViewStep, authenticated KIM migration API or production import path is available. Do not advertise migration as functional until the complete source-to-guest path is independently reviewed and tested in a genuinely isolated disposable VM.
