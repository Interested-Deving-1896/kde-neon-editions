# KDE Neon editions — MicroG Android userspace integration

This is an optional Android userspace/companion target profile for the KDE
Neon editions ecosystem. It does not add Android APKs to the ordinary KDE
Neon desktop package lists and does not change the default desktop ISO.

## Architecture

- BDFS owns the Android target, environment/userspace directory bindings,
  MicroG planning, artifact provenance, verification, and Btrfs/DwarFS
  blended namespace.
- KPort consumes only BDFS-qualified APK artifacts and owns package metadata
  and package delivery.
- kde-neon-editions declares the downstream edition/companion target and
  coordinates its build profile; it does not duplicate either engine.
- The Android ROM/userspace owner defines install partitions, signing and
  privileged-permission policy, and device acceptance.
- FSA remains responsible for source orchestration, authorization, workflow
  lifecycle, and evidence correlation.

## Profile

android-userspace.example.yaml is a disabled-by-default declaration for a
LineageOS arm64 companion userspace. It binds the same target ID and BDFS
namespace used by the BDFS MicroG planner and points to the KPort package-set
contract.

The profile is intentionally separate from developer-stable.yaml,
developer-unstable.yaml, testing.yaml, and user.yaml. KDE Neon desktop
editions remain ordinary desktop editions; the Android profile is an optional
downstream target and must not silently add APKs to desktop root filesystems.

## Current status and gates

The profile is contract-only and disabled. No APK is built, signed, published,
installed, or staged by this repository. Enablement requires:
1. BDFS environment/userspace binding and runtime namespace adapter;
2. verified APK artifacts with reproducible source provenance and signer
   fingerprints;
3. KPort package-set validation and delivery support;
4. ROM-specific partition, signing, and privileged permission mapping;
5. emulator and separately authorized device compatibility evidence.

No attestation bypass or integrity-control circumvention is part of this
integration.
