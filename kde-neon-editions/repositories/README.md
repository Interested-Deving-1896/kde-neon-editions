# KDE Neon APT repository catalog

The shared metadata-only catalog is `kde-neon-editions/repositories/apt-repositories.yml`; the matching JSON Schema is in `repositories/schemas/`. The validator compares its profile mapping against all four existing edition manifests.

| Edition | Branch | Archive |
|---|---|---|
| User | `Neon/release` | `http://archive.neon.kde.org/user` |
| Testing | `Neon/release` | `http://archive.neon.kde.org/testing` |
| Developer Stable | `Neon/stable` | `http://archive.neon.kde.org/dev/stable` |
| Developer Unstable | `Neon/unstable` | `http://archive.neon.kde.org/dev/unstable` |

All existing manifests declare Ubuntu Noble and Neon key ID `0x45F4C354638D1F29`; this integration does not modify package selections, defaults, or build scripts. Ubuntu base sources and each Neon channel are explicit catalog entries. Mozilla Firefox and Ubuntu ddebs remain optional and disabled by default, as the inspected upstream Debian package defines them as optional integrations rather than core Neon archive channels.

KDE Invent is recorded as canonical upstream, KDE GitHub as public mirror, the user fork as downstream working copy, and OpenOS GitLab as downstream mirror. A point-in-time Neon/unstable comparison records the KDE GitHub upstream and user fork at the same commit (0324e72), while the OpenOS GitLab mirror is one commit behind (301199c). The only observed delta is Japanese localized names and summaries in the two AppStream metainfo files. This does not imply parity on other branches. Direct Invent contents were not independently fetched. Trust remains `unknown` pending independent key fingerprint and Release/InRelease signature verification; empty architecture lists make no support claim.

The source snapshot is vendored once under KPort at vendor/neon-neon-repositories, pinned to KDE upstream commit 0324e725ec4cab8469a435d00b183dd8d448056a with an upstream-blob verification manifest. This edition repository consumes the normalized catalog and points to that KPort-owned source snapshot rather than maintaining a second divergent copy. The source files remain inert; maintainer scripts are never executed by validators or edition builds.

No APT sources are activated or written, no keys installed, and no package manager commands run.
