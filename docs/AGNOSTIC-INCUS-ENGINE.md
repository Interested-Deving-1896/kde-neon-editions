# Agnostic Incus Engine integration

## Purpose

KDE Neon Editions is the first concrete consumer integration for the Agnostic Incus Engine (AIE). This repository remains responsible for KDE Neon edition composition, manifests, build scripts, edition-specific validation and ISO release intent. It does not become the owner of generic Incus lifecycle management or BDFS environment construction.

This document proposes an integration boundary. It does not claim that AIE or a disposable Incus project is already configured for this repository.

## Ownership

- **KDE Neon Editions** owns edition definitions, package manifests, upstream Neon channel/archive selection, ISO build intent, KDE-specific validation and release artifacts.
- **BDFS** owns target resolution, environment/userspace selection, blended-namespace composition, filesystem/artifact semantics and verification of its outputs.
- **AIE / IES** own the shared Incus lifecycle contract, image-format negotiation, disposable workload provisioning, leases, evidence and cleanup.
- **FSA** owns immutable source admission, CI event authentication, scheduling/orchestration and workflow evidence.
- **KIM** remains the managed guest-operations path for KDE Neon Editions. CI build/test workloads must not bypass KIM when operating on managed KDE Neon guests.

## Existing assets to reuse and assess

The repository already contains relevant Incus-oriented assets:

- `kde-neon-editions/deploy/incus-profile-iso-builder.yaml`: a VM profile for ISO build workloads, including declared CPU/memory/disk sizing and optional KVM access.
- `kde-neon-editions/deploy/garm-pool-iso-builder.yaml`: a GARM pool configured to provision Incus VMs for privileged ISO builds.
- `kde-neon-editions/deploy/RUNNER-SETUP.md`: runner setup paths and the existing GARM/Incus workflow.
- Edition manifests and validation scripts under the edition directories.
- CI templates for manifest validation, ISO build and publication.

These are existing integration inputs, not proof of a fully isolated, AIE-compatible disposable runtime. Before adoption, inventory their current use, privilege requirements, credentials, resource bounds, idle-runner policy and failure cleanup. Do not silently reuse an existing default Incus project or remote.

## Proposed data flow

`FSA immutable source/job → KDE Neon edition intent → BDFS target + environment/userspace + blended namespace → AIE disposable Incus VM/workload → KDE Neon build/validation → evidence/artifacts → cleanup`

1. FSA supplies the immutable repository revision, CI job identity and authenticated workload request.
2. KDE Neon Editions resolves the selected edition and its declared manifest, upstream channel/archive, build parameters and validation plan.
3. BDFS resolves the declared target and provides a versioned environment/userspace/namespace descriptor with immutable provenance and integrity digests.
4. AIE validates the descriptor, supported image/export format, resource policy and isolated Incus project. Planning must be side-effect free.
5. AIE creates a unique lease-bound VM workload only when the declared environment can be represented by a supported Incus image or explicit conversion path.
6. The existing ISO build scripts run inside that workload; KDE-specific validation and artifact naming remain here.
7. Evidence binds the source revision, edition/manifest digest, BDFS environment and namespace digests, Incus image fingerprint, instance/job identity, execution mode, artifact digests and result.
8. AIE cleans up on success, failure, cancellation and timeout. Cleanup failure is surfaced for reconciliation rather than hidden.

The current ISO builder uses Ubuntu Noble/live-build and requires VM capabilities such as loop-device/chroot access. Those requirements must be declared as workload capabilities and qualified against the selected BDFS environment and Incus host. Do not assume a generic container can satisfy them, or that a BDFS namespace is directly bootable as an Incus VM image.

## Security and isolation requirements

- Use a dedicated disposable Incus project and a dedicated endpoint/identity for AIE CI workloads.
- Do not fall back to the developer's default Incus remote or a production KIM-managed guest.
- Treat privileged ISO building as a separately gated workload class; do not generalize privileged settings to ordinary jobs.
- Do not accept raw host paths, devices, profiles, endpoint names, aliases or resource sizes directly from untrusted CI variables.
- Bound CPU, memory, disk, concurrency and lease duration; use unique per-job names.
- Keep runner registration tokens, Incus credentials and CI secrets out of logs, instance metadata and artifacts.
- Require idempotent cleanup and retain redacted evidence for any cleanup failure.
- Live testing requires an explicitly designated disposable host/project and scoped credentials. Until then, use mock-provider and plan-only tests.

## Implementation sequence

1. Inventory edition manifests, build scripts, CI templates, artifact formats and current runner workflows.
2. Map the existing ISO-builder VM requirements to explicit BDFS target capabilities; identify any required BDFS export/conversion support.
3. Define the KDE Neon consumer adapter contract without duplicating BDFS environment construction or AIE Incus lifecycle.
4. Add mock-based tests for target resolution, image negotiation, resource/profile allow-lists, workload planning, artifact evidence and cleanup.
5. Adapt the existing GARM/Incus pool only after confirming isolation, project selection, credentials and cleanup semantics.
6. Run CI-only conformance; qualify live disposable Incus operation only after explicit host/project authorization.

## Non-goals

- Replacing BDFS environments, userspaces or blended namespaces.
- Replacing Incus or creating another Incus client in this repository.
- Replacing KIM for managed KDE Neon guest lifecycle.
- Declaring every KDE Neon edition or every CPU architecture supported before a passing capability/conformance result.
- Enabling privileged or live host operations by default.

## Executable target-intent slice

The consumer-side generator is available at
`deploy/generate-aie-target.py`. It emits the version-1 IES target descriptor
for the current Ubuntu Noble amd64 ISO-builder workload. The descriptor pins
the KDE Neon repository commit and a SHA-256 digest of its Git archive, asks
for a VM with chroot/live-build/loop-device capabilities, and uses bounded
resources matching the existing ISO-builder VM sizing. It deliberately does
not select an Incus endpoint, project, profile, host path or device.

Run it in CI after checking out the immutable source revision:

```bash
SOURCE_DIGEST="sha256:$(git archive --format=tar "$GITHUB_SHA" | sha256sum | cut -d' ' -f1)"
python3 deploy/generate-aie-target.py \
  --edition user --ubuntu-series noble --ubuntu-version 24.04 \
  --source-commit "$GITHUB_SHA" --source-digest "$SOURCE_DIGEST"
```

The existing Edition Manifest and Offline Compatibility workflow now tests the
generator and emits a descriptor for each maintained edition (user, testing,
developer-stable and developer-unstable) from immutable CI provenance.
This is target-intent generation only; it does not contact Incus or start a workload.
