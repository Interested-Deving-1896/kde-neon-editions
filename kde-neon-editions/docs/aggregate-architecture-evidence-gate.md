# KDE Neon aggregate architecture evidence gate

The aggregate architecture gate consumes per-architecture evidence results and the authoritative expected architecture set supplied by the edition manifest/policy owner. It requires exactly one qualified observation for every expected architecture, rejects missing/extra/duplicate architectures, and requires a common Neon channel, Ubuntu base, suite, component, and immutable snapshot identity.

Per-architecture metadata digests remain individually bound and may differ across architectures. Every input must remain a qualified per-architecture result with edition_ready=false. The aggregate result is evidence qualification only; edition_activation_authorized is always false.

This gate does not infer the authoritative architecture set, contact repositories, verify signatures, select mirrors, mutate APT configuration, build ISOs, or release editions. KDE Neon remains authoritative for archive/channel/signing policy.
