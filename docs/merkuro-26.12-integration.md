# Merkuro 26.12 integration and testing

## Purpose

Track the KDE Merkuro suite as an optional KDE Neon application and establish a reproducible testing path for the improvements highlighted by Carl Schwan's 2026-12-27 post, [Merkuro: Testing welcome](https://carlschwan.eu/2026/12/27/merkuro-testing-welcome/).

Merkuro is KDE's integrated mail, calendar, and contacts suite. KDE Gear 26.12.0 source archive and detached signature are published in the KDE release-service directory:

- Source: https://download.kde.org/stable/release-service/26.12.0/src/merkuro-26.12.0.tar.xz
- Detached signature: https://download.kde.org/stable/release-service/26.12.0/src/merkuro-26.12.0.tar.xz.sig
- Upstream project: https://invent.kde.org/pim/merkuro
- Application information: https://apps.kde.org/merkuro/

The blog post is a testing and prioritization signal, not a substitute for upstream source, release, packaging, or signature evidence.

## Verified KDE Neon package availability

The KDE Neon release AppStream report for Ubuntu Noble was checked on 2026-12-27. It lists package merkuro at version **26.12.0-0zneon+24.04+noble+release+build65**, architecture **amd64**, in noble/main. The report includes all three components (Calendar, Contacts and Mail), their AppStream IDs, and the corresponding desktop launchers. The package provides merkuro-calendar, merkuro-contact and merkuro-mail.

Evidence: https://metadata.neon.kde.org/appstream/release_noble/html/noble/main/metainfo/merkuro.html

This establishes that the suite is already built and published in the Neon release/Noble/amd64 package channel. It does not establish availability in every Neon channel, base release or architecture, nor does it prove dependency closure or runtime behavior. The integration should consume the existing repository package rather than duplicate binaries or add a separate userspace build.

Metadata caveat: the AppStream record lists Mail as part of stable 26.12.0, but some Mail descriptive translations still contain older beta/read-only wording. The 2026-12-27 upstream testing post describes newer functionality. Keep Mail feature qualification open until the actual Noble package is tested and this metadata inconsistency is reconciled.

## 26.12 feature areas to validate

- **Merkuro Mail:** reply, reply-all, forward, scheduled sending, queued/manual sending, conversation threading, signature verification/signing, message encryption/decryption, account configuration, and calendar-invitation handling.
- **Merkuro Calendar:** attendee completion from contacts, invitation sending, organizer selection, location/map assistance, time-zone correctness, recurring events, and event editing.
- **Merkuro Contacts:** vCard import/export, moving contacts between address books, sharing integrations, accessibility/keyboard navigation, birthdays, and recent activity.
- **Shared services:** Akonadi startup, resource synchronization, account setup, performance, and recovery after service restart.

Merkuro depends on the KDE PIM/Akonadi stack. Validate the matching akonadi and kdepim-runtime versions and KDE PIM libraries from the same target release. Do not treat a successful package build as proof that remote account synchronization or every service integration works.

## Edition policy

This is an opt-in candidate only.

- Do not add Merkuro to default User, Testing, Developer Stable or Developer Unstable package lists until the target edition's repository/channel and dependency closure are verified.
- Prefer an isolated Developer Unstable/Testing qualification lane first. Promote to User only after release-channel availability, upgrade behavior and the test matrix are accepted.
- Keep the suite optional; do not replace Kontact, KMail, KOrganizer or KAddressBook. Merkuro should coexist with the established KDE PIM suite.
- Do not copy application binaries or build logic into edition overlays. The edition consumes repository packages and AppStream metadata; KPort owns package identity and package recipe semantics.
- The Neon package evidence currently confirms amd64 only. Keep all other architecture claims unchanged and unqualified.

The machine-readable candidate record lives at kde-neon-editions/integrations/merkuro/merkuro-26.12.0.json. It is deliberately not referenced by any active edition manifest.

## Safe test plan

Use disposable test accounts and synthetic calendars/address books. Do not import a user's real mailbox or contact database into CI, and do not store credentials or tokens in fixtures.

1. Package qualification: inspect exact Neon package metadata and resolve dependencies for the target edition; source tarball signature verification remains a separate source-build provenance gate.
2. First-run: start Akonadi and the Merkuro applications; exercise local-only accounts before any network-backed resource.
3. Mail: use a controlled IMAP/SMTP test service; test reply/forward, threading, scheduled and queued sends, signatures, message encryption/decryption, attachments and invitations. Confirm no message is sent outside the controlled test accounts.
4. Calendar: test local and CalDAV calendars, invitation generation/acceptance, attendee completion, time zones, recurring-event edits and location handling.
5. Contacts: test vCard import/export round trips, address-book moves and sharing only against disposable endpoints.
6. Accessibility and reliability: test keyboard navigation, screen-reader labels, large datasets, service restart/recovery and application shutdown.
7. Regression: compare against the same target edition's existing KDE PIM applications; retain the ability to use the existing suite.

Record failures as upstream KDE Bugzilla issues with minimal synthetic reproductions. Do not claim a feature is qualified solely because it appears in the release announcement or blog post.

## Activation gates

The candidate remains not-enabled until all of the following are evidenced:

- exact target channel/package availability and complete dependency closure;
- a disposable image build using the existing Neon package, with no duplicate Merkuro build;
- application-level test results for Mail, Calendar, Contacts and shared services;
- AppStream IDs and desktop entries verified against the repository package;
- upgrade/removal behavior tested without replacing Kontact components;
- reconciliation of the Mail metadata discrepancy and feature status.

No package source, APT configuration, signing key, edition manifest, ISO build, publication or deployment is activated by this candidate record.
