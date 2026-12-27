# Calamares UltraSwitch / KIM migration integration

## Relationship to KDE System Settings

The merged `systemsettings` Virtualization category is the post-install desktop
surface. Calamares is the pre-install counterpart: it may eventually let a user
select source data, inspect portability capabilities, review a migration plan,
explicitly approve it, and follow progress before handing the resulting guest to
Kapsule Incus Manager (KIM). The two surfaces must consume the same IES Desktop
Migration Contract v1; they must not implement competing migration protocols.

## Ownership

- Calamares owns installer presentation, ordering, explicit user consent, and
  ensuring that migration is optional.
- BDFS owns source inventory, backup staging, and integrity verification.
- UltraSwitch is an optional transfer adapter; it is not a policy authority.
- IES defines transport-neutral capability, plan, approval, and status messages.
- KIM owns authenticated guest provisioning, lifecycle, and the migration API.
- KDE System Settings exposes post-install virtualization and guest controls.

## Current implementation

`calamares/modules/ultraswitchmigration/` is a Python **job-module scaffold**
with a `module.desc`, a disabled-by-default configuration, and a fail-closed
entry point. It performs no source discovery, command execution, network access,
provisioning, data transfer, or restore. It is intentionally not registered in
any edition's `settings.conf` or shipped as an enabled installer step.

Calamares Python modules are job modules, not interactive installer pages. A
real user-facing selection/review/progress page must be implemented as a
Calamares Qt view module (C++/QML) or another supported view integration. This
scaffold is not that UI and must not be presented as a completed migration.

## Activation gates

Do not register or enable the module until all of the following exist and are
independently reviewed:

1. A user-facing Calamares view with accessible source selection, capability
   explanation, immutable plan review, explicit approval, and cancellation.
2. An authenticated KIM API/D-Bus implementation backed by IES contract
   validation and authorization checks.
3. BDFS backup staging and integrity verification with safe handling of
   symlinks, special files, encryption, and partial failures.
4. UltraSwitch adapter conformance and non-destructive fixture-based import
   and restore tests.
5. A genuinely isolated disposable VM test environment, failure injection,
   rollback/recovery tests, and independent security review.
6. Installer integration tests proving migration failure or cancellation never
   prevents normal OS installation.

Until those gates pass, keep the module disabled and unregistered. Never run a
migration automatically, never treat a plan as approval, and never imply that
source data has been transferred when the backend is unavailable.
