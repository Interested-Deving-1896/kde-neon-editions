# KPort / KDE Neon identity-alignment adapter

Status: **design baseline; offline/read-only**. Coordinated by [FSA #1660](https://github.com/Interested-Deving-1896/fork-sync-all/issues/1660).

## Existing contracts to preserve

KDE Neon Editions already uses edition YAML manifests and offline structural validation. Preserve the existing edition, upstream_branch, ubuntu_series, archive/key fields and package lists. Do not silently change edition manifests or conflate an edition name with an immutable repository or artifact identity.

## KPort identity domains

| Domain | Identity evidence | Keep distinct from |
|---|---|---|
| Edition/profile | Stable edition key plus manifest provenance | Display label or branch |
| Source repository/feed | Provider-native repository ID where available, exact source revision | Feed URL or branch name |
| Package | Ecosystem-qualified package identity and source authority | Version string alone |
| Package build | Source package identity, build recipe, exact dependencies and build revision | Binary filename |
| AppStream component | Component ID plus origin/repository evidence | Package name unless mapping is explicit |
| Runtime | Runtime ecosystem, stable runtime identity and exact runtime ref | Human-readable runtime label |
| Artifact | SHA-256 digest of the exact artifact bytes and format | Archive path, URL or version |

## Adapter rules

- Keep package coordinates (ecosystem, namespace, name, architecture) typed and separate from package version.
- Preserve source and signing-key provenance; a key fingerprint identifies a key, not a package or repository.
- AppStream-to-package mappings are explicit, versioned relationships with evidence, never guessed from similar names.
- Bind generated outputs to the edition manifest digest, source revisions, build recipe and dependency pins.
- Distinguish archive reachability from identity validity; offline validation must remain genuinely offline.
- Unknown or ambiguous mappings return needs-review; do not invent stable IDs for ecosystems that do not provide them.

## Offline acceptance fixtures

Cover edition rename with stable edition key, reused edition label, package version changes, same package name across ecosystems, AppStream component/package mapping conflicts, changed signing key, stale archive locator, artifact digest mismatch and unpinned build inputs.

This contract does not publish packages, change repositories, promote editions, rotate keys or activate release workflows.
