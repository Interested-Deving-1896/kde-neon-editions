# Kapsule Incus Manager integration

KDE Neon Editions consumes [Kapsule Incus Manager (KIM)](https://github.com/Interested-Deving-1896/kapsule-incus-manager) as its **primary guest lifecycle and orchestration provider**, once the integration passes its qualification gates.

The intended provider chain is:

`Incus-Engine-Subsystem (IES) -> KIM -> KDE Neon Editions`

- **IES** owns authoritative shared Incus engine contracts and capabilities.
- **KIM** owns the Incus-facing application API, guest provisioning, lifecycle, profiles, image/instance operations, and orchestration.
- **KDE Neon Editions** owns KDE Neon package composition, edition manifests, ISO build/signing/publication, and the consumer-side edition intent and tests.

## What KIM provides to this repository

KDE Neon workflows should consume KIM's documented API at `/api/v1` for instance lifecycle, image and profile operations, asynchronous operations, and events. KIM's OpenAPI specification is maintained in the KIM repository at `kapsule-incus-manager/api/schema/openapi.yaml`.

KDE Neon build scripts must not call the Incus CLI/API directly for managed guest operations, embed an Incus client, or vendor KIM's implementation. They should call KIM's supported interface. KIM does not replace the edition build system and does not own package selection, ISO generation, signing, or publication.

## Edition intent mapping

`kapsule-incus-manager.yml` records the intended mapping for User, Testing, Developer Stable, and Developer Unstable editions. Each entry is a guest intent only. No image alias or fingerprint is assumed, because the maintained edition manifests describe package composition and do not currently publish qualified Incus images.

A guest operation is eligible only when an operator explicitly supplies a compatible image reference, architecture, target KIM endpoint, and disposable Incus environment. The mapping does not create guests automatically.

## Activation and safety

- This contract is declarative; no daemon is installed or started by KDE Neon builds.
- No Incus socket, privileged host access, credentials, or production endpoint is injected into build jobs.
- No host mutation, guest creation, image import, or publication occurs as a side effect of building an ISO.
- Live tests must target uniquely named disposable instances and verify cleanup.
- KIM API major version, required capabilities, profile availability, image fingerprint, and architecture must be checked before provisioning.
- The consumer must fail closed on incompatible or missing provider capabilities.

## Current status

**Contract-defined; runtime integration not yet connected.** This change establishes ownership, version/capability expectations, edition intent mapping, and safety gates. It does not yet add a running KIM client, provision a guest, or claim live Incus compatibility. The KIM integration becomes the active default only after runtime wiring, contract tests, disposable end-to-end lifecycle tests, and cleanup verification pass.
