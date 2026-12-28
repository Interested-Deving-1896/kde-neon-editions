# Merkuro 26.12 integration and testing

## Purpose

Track the KDE Merkuro suite as an optional KDE Neon application candidate and establish a reproducible testing path for the improvements highlighted by Carl Schwan's 2026-12-27 post, [Merkuro: Testing welcome](https://carlschwan.eu/2026/12/27/merkuro-testing-welcome/).

Merkuro is KDE's integrated mail, calendar, and contacts suite. KDE Gear 26.12.0 is the first release candidate for this integration; the upstream source archive and detached signature are published in the KDE release-service directory:

- Source: https://download.kde.org/stable/release-service/26.12.0/src/merkuro-26.12.0.tar.xz
- Detached signature: https://download.kde.org/stable/release-service/26.12.0/src/merkuro-26.12.0.tar.xz.sig
- Upstream project: https://invent.kde.org/pim/merkuro
- Application information: https://apps.kde.org/merkuro/

The blog post is a testing and prioritization signal, not a substitute for upstream source, release, packaging, or signature evidence.

## 26.12 feature areas to validate

- **Merkuro Mail:** reply, reply-all, forward, scheduled sending, queued/manual sending, conversation threading, signature verification/signing, message encryption/decryption, account configuration, and calendar-invitation handling.
- **Merkuro Calendar:** attendee completion from contacts, invitation sending, organizer selection, location/map assistance, time-zone correctness, recurring events, and event editing.
- **Merkuro Contact:** vCard import/export, moving contacts between address books, sharing integrations, accessibility/keyboard navigation, birthdays, and recent activity.
- **Shared services:** Akonadi startup, resource synchronization, account setup, performance, and recovery after service restart.

Merkuro depends on the KDE PIM/Akonadi stack. In particular, validate the matching `akonadi` and `kdepim-runtime` versions and the KDE PIM libraries from the same target release. Do not treat a successful application build as proof that remote account synchronization or every service integration works.

## Edition policy

This is an opt-in candidate only.

- Do not add Merkuro to the default User, Testing, or Developer edition package lists until the exact package is present in the corresponding Neon archive and its dependency closure is verified for that edition's Ubuntu base.
- Prefer an isolated Developer Unstable / Testing qualification lane first. Promote to User only after release-channel availability, upgrade behavior, and the test matrix are accepted.
- Keep the suite optional; do not replace Kontact, KMail, KOrganizer, or KAddressBook. Upstream describes Merkuro and Kontact as coexisting choices with different feature scopes.
- Do not copy application binaries or build logic into edition overlays. The edition consumes repository packages and AppStream metadata; KPort owns package identity and package recipe semantics.
- Keep the current architecture support claims unchanged. The existing ISO build path is amd64-specific; this candidate does not expand that matrix.

The machine-readable candidate record lives at `kde-neon-editions/integrations/merkuro/merkuro-26.12.0.json`. It is deliberately not referenced by any active edition manifest.

## Safe test plan

Use disposable test accounts and synthetic calendars/address books. Do not import a user's real mailbox or contact database into CI, and do not store credentials or tokens in fixtures.

1. Build/install qualification: verify the signed upstream source and exact target archive package; record the resolved package versions and dependency closure.
2. First-run: start Akonadi and the Merkuro applications; exercise local-only accounts before any network-backed resource.
3. Mail: use a controlled IMAP/SMTP test service; test reply/forward, threading, scheduled and queued sends, signatures, message encryption/decryption, attachments, and invitations. Confirm no message is sent outside the controlled test accounts.
4. Calendar: test local and CalDAV calendars, invitation generation/acceptance, attendee completion, time zones, recurring-event edits, and location handling.
5. Contacts: test vCard import/export round trips, address-book moves, and sharing only against disposable endpoints.
6. Accessibility and reliability: test keyboard navigation, screen-reader labels, large datasets, service restart/recovery, and application shutdown.
7. Regression: compare against the same target edition's existing KDE PIM applications; retain the ability to use the existing suite.

Record failures as upstream KDE Bugzilla issues with minimal synthetic reproductions. Do not claim a feature is qualified solely because it appears in the release announcement or blog post.

## Activation gates

The candidate remains `not-enabled` until all of the following are evidenced:

- source archive SHA-256 and detached signature verification against an independently established KDE release key;
- package availability in the target Neon archive;
- exact target-release dependency closure, including Akonadi and KDE PIM runtime components;
- offline manifest validation plus a disposable image build;
- application-level test results for Mail, Calendar, Contacts, and shared services;
- AppStream IDs and desktop entries verified against the built package;
- upgrade/removal behavior tested without replacing Kontact components.

No package source, APT configuration, signing key, edition manifest, ISO build, publication, or deployment is activated by this candidate record.
