# KPort Meta Mirror Backend — KDE First

This directory defines KPort's consumer-side integration with the Meta Mirror BDFS Blended Namespace.

KPort is the KDE-first discovery and delivery surface. It consumes package manifests and immutable objects accepted by BDFS; it does not independently qualify repositories or verify mirror success.

## KDE integration flow

1. Discover the BDFS namespace catalog through the shared read-only client API.
2. Validate package-manifest schema and compare the package identity/digests.
3. Translate eligible package metadata into AppStream-compatible component records where the payload type supports it.
4. Expose the catalog through KPort's package-provider interface so KDE Discover can search and display it.
5. Before installation, ask the BDFS client for the immutable package object and verify its digest.
6. Route install/update/remove operations through the appropriate package/runtime adapter. Those operations remain unimplemented until the BDFS storage and transaction lifecycle is ready.

## KDE-first policy

- KDE Discover is the primary user-facing catalog.
- KDE Neon edition, architecture, runtime, and compatibility metadata are first-class filters.
- Provenance and trust state are visible, not hidden behind generic package labels.
- Blocked, incomplete, stale, or untrusted packages are never listed as installable.
- Native KDE packaging conventions take precedence where they are appropriate; this catalog does not replace Debian packages, AppStream, or upstream KDE Neon repositories.

## Scope

This is a versioned contract and metadata adapter specification. It does not register a live Discover backend, publish an AppStream repository, change KDE Neon repositories, install software, or activate a package source.


## KDE-style metapackages

KPort can present explicit BDFS metapackages as curated collections in KDE Discover, similar to KDE metapackages. Each collection references a deterministic set of immutable component package IDs. Every component must already be individually eligible and trusted; a collection cannot make a blocked repository installable. The catalog entry contract is in metapackage-entry.schema.json. Compatibility filters and visible provenance remain first-class, and package installation stays disabled until BDFS implements the transactional client/server lifecycle.
