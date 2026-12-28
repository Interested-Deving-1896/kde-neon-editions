# Kapsule Incus Manager integration

KDE Neon Editions consumes [Kapsule Incus Manager (KIM)](https://github.com/Interested-Deving-1896/kapsule-incus-manager) as its **primary guest lifecycle and orchestration provider**, once the integration passes its qualification gates.

The intended provider chain is:

`Incus-Engine-Subsystem (IES) -> KIM -> KDE Neon Editions`

- **IES** owns authoritative shared Incus engine contracts and capabilities.
- **KIM** owns the Incus-facing application API, guest provisioning, lifecycle, profiles, image/instance operations, and orchestration.
- **KDE Neon Editions** owns KDE Neon package composition, edition manifests, ISO build/signing/publication, and the consumer-side edition intent and tests.

## What KIM provides to this repository

KDE Neon workflows are intended to consume KIM's documented API at `/api/v1`. The current OpenAPI specification version is `0.1.0` (pre-1.0), so consumers must pin the exact specification and must not assume stable external compatibility.

The current OpenAPI server is `http://127.0.0.1:8765`, a loopback/local-daemon endpoint. KIM does not yet define authenticated remote transport or service discovery. Cross-host build runners and remote automation must remain disabled until a secure transport and authorization contract exists.

KDE Neon build scripts must not call the Incus CLI/API directly for managed guest operations, embed an Incus client, or vendor KIM's implementation. They should call KIM's supported interface when the endpoint and compatibility requirements are satisfied. KIM does not replace the edition build system and does not own package selection, ISO generation, signing, or publication.

## Edition intent mapping

`kapsule-incus-manager.yml` records the intended mapping for User, Testing, Developer Stable, and Developer Unstable editions. Each entry is a guest intent only. No image alias or fingerprint is assumed, because the maintained edition manifests describe package composition and do not currently publish qualified Incus images.

A guest operation is eligible only when an operator explicitly supplies a compatible image reference, architecture, target KIM endpoint, and disposable Incus environment. With the current loopback-only API, this means local execution on the configured KIM host; remote execution remains unsupported. The mapping does not create guests automatically.

## Activation and safety

- This contract is declarative; no daemon is installed or started by KDE Neon builds.
- No Incus socket, privileged host access, credentials, or production endpoint is injected into build jobs.
- No host mutation, guest creation, image import, or publication occurs as a side effect of building an ISO.
- Live tests must target uniquely named disposable instances and verify cleanup.
- Pin the exact KIM API spec, verify required capabilities and profile availability, and validate image fingerprint and architecture before provisioning.
- The consumer must fail closed on incompatible or missing provider capabilities.
- Do not enable remote access until authenticated transport and authorization are implemented.

## Current status

**Contract-defined; runtime integration not yet connected.** This change establishes ownership, version/capability expectations, edition intent mapping, and safety gates. The pre-1.0 API, loopback-only endpoint, missing authenticated remote contract, unpinned image references, and absent KDE Neon client prevent unattended cross-project activation. The KIM integration becomes the active default only after runtime wiring, contract tests, disposable end-to-end lifecycle tests, and cleanup verification pass.
