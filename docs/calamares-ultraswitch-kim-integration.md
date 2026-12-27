# Calamares integration: UltraSwitch and KIM

## Purpose

KDE Neon editions may offer an optional migration step during installation. Calamares coordinates the user experience; it does not own data migration or Incus lifecycle.

## Component wiring

`Calamares → local migration service → BDFS/UltraSwitch → IES → KIM`

- **Calamares**: discover service, present capabilities and a reviewed plan, collect consent, show progress and result.
- **BDFS**: source inventory, backup, integrity verification and recovery metadata.
- **UltraSwitch**: pluggable source/transfer adapter after protocol and security review.
- **IES**: backend capability discovery, guest provisioning and import adapters.
- **KIM**: persistent guest lifecycle and the post-install management API.
- **System Settings**: later desktop entry point using the same contract and KIM service.

The canonical message schema is the [IES Desktop Migration Contract v1](https://github.com/Interested-Deving-1896/Incus-Engine-Subsystem/blob/feat/ultraswitch-ies-migration-contract/schemas/desktop-migration/v1/contract.schema.json).

## Calamares module requirements

The eventual module should be an optional Python module, with a small configuration file and no direct Incus access. It should:
1. Detect the service using a documented local IPC endpoint.
2. Validate capability and plan messages against contract version 1.0.
3. Show source selection, portability class, destination, capacity estimate and warnings.
4. Request explicit approval bound to the plan ID and selected actions.
5. Start backup, verify, provision and import only through the service API.
6. Display progress and persist a report reference for KIM to resume after reboot.

The module must be skipped cleanly if the service is missing, incompatible, unauthorized or unavailable. Migration failure must not make OS installation fail.

## KDE Neon edition policy

- Stable/User: enable the module only after supported backends pass conformance and restore tests.
- Developer: may expose opt-in diagnostics and fixture-backed test mode.
- Testing/Unstable: may exercise newer contract versions behind explicit opt-in.
- No edition may silently select source disks, repartition disks, overwrite guests or delete source data.

## Current status

This PR is contract and integration planning only. No Calamares module is registered or shipped, and no live migration API exists yet. Do not advertise migration as functional until the full source-to-guest path is tested.
