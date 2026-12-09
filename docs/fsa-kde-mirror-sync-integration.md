# FSA KDE mirror synchronization integration

KDE Neon Editions consumes the KDE mirror synchronization work coordinated by
Fork-Sync-All (FSA). It does not reimplement the mirror writer.

## Workflow mapping

| FSA workflow | Upstream and mirror scope | KDE Neon Editions responsibility |
|---|---|---|
| [Sync KDE Neon Mirrors](https://github.com/Interested-Deving-1896/fork-sync-all/actions/workflows/sync-kde-neon-mirrors.yml) | KDE Invent `/neon/` projects to the configured `neon-deving` GitLab group | Track canonical project path, edition-relevant branch, immutable upstream commit, mirror commit, and observed drift |
| [Sync KDE Groups Mirrors](https://github.com/Interested-Deving-1896/fork-sync-all/actions/workflows/sync-kde-groups-mirrors.yml) | KDE Invent group projects to the configured `kde-groups` GitLab hierarchy | Consume KDE project metadata and provenance where an edition build actually depends on it; do not equate group membership with an edition package source |
| [Update kde-builder vendor](https://github.com/Interested-Deving-1896/fork-sync-all/actions/workflows/update-kde-builder-vendor.yml) | FSA's own vendored kde-builder subtree | No direct vendor-tree ownership: kde-builder is a KPort build-tool dependency and remains independently pinned/reviewed there |

## Data and trust rules

- KDE Invent is the canonical source. GitHub and GitLab copies are mirrors or
  downstream working copies; record each role explicitly.
- A mirror workflow's successful status is synchronization evidence only. It
  does not prove every ref is present, complete history is retained, archive
  metadata is authentic, or package signatures are valid.
- Record the exact source commit and mirror commit for each audited project and
  branch. Never infer parity from branch names, timestamps, or a successful
  workflow badge.
- Keep edition channel mapping in the shared repository catalog. The four
  edition tracks (User, Testing, Developer Stable, Developer Unstable) must
  remain explicit and must not be inferred from KDE group membership.
- Preserve the distinction between KDE Neon archive channels, Ubuntu base
  repositories, and optional third-party/debug-symbol repositories.
- Signing trust remains `unknown` until Release/InRelease signatures are
  independently verified against an authenticated trust root. Mirror parity
  and AppStream metadata are not signature verification.

## Operational boundary

FSA retains GitLab mirror-write credentials and synchronization authority.
KDE Neon Editions consumes pinned metadata and produces edition-specific
configuration/build inputs. It must not acquire FSA's mirror token, force-push
mirror refs, activate APT sources, install keys, refresh package indexes, or
perform privileged package transactions as part of mirror auditing.

The `update-kde-builder-vendor` workflow is intentionally not copied into
KDE Neon Editions: the editions project consumes repository/edition metadata,
whereas KPort owns its separately pinned kde-builder vendor dependency.
