[update-readmes]   Mode: rewrite — migrating to template structure...
# kde-neon-editions

[![AI agent ready](https://img.shields.io/badge/AI_agent-ready-2ea44f?style=flat-square)](https://github.com/Interested-Deving-1896/fork-sync-all/blob/main/DOCS/ai-agent-badges.md)
[![Open in Codex](https://img.shields.io/badge/Open_in-Codex-000000?style=flat-square&logo=openai&logoColor=white)](https://chatgpt.com/codex)
[![Open in Claude Code](https://img.shields.io/badge/Open_in-Claude_Code-d97757?style=flat-square&logo=anthropic&logoColor=white)](https://claude.ai/code)
[![Open in GitHub Copilot](https://img.shields.io/badge/Open_in-GitHub_Copilot-181717?style=flat-square&logo=githubcopilot&logoColor=white)](https://github.com/copilot)
[![Open in Cursor](https://img.shields.io/badge/Open_in-Cursor-111111?style=flat-square)](https://cursor.com/agents)
[![Use with Gemini CLI](https://img.shields.io/badge/Use_with-Gemini_CLI-4285f4?style=flat-square&logo=googlegemini&logoColor=white)](https://github.com/google-gemini/gemini-cli)
[![KDE Eco](https://img.shields.io/badge/KDE%20Eco-certified-brightgreen?logo=kde&logoColor=white&style=flat-square)](https://eco.kde.org/) [![Blue Angel](https://img.shields.io/badge/Blue%20Angel-DE--UZ%20215-0055a4?style=flat-square)](https://www.blauer-engel.de/en/certification/criteria)




<!-- AI:start:what-it-does -->
This project provides a set of scripts and configurations for managing KDE Neon editions, focusing on streamlining development and customization workflows. It is used by developers and maintainers working on KDE-based operating systems to automate tasks and ensure consistency across builds.
<!-- AI:end:what-it-does -->

## Architecture

<!-- AI:start:architecture -->
The project is structured to manage and build KDE Neon editions using shell scripts and CI workflows. The key components include the `kde-neon-editions` directory, which contains scripts and configurations for building and maintaining KDE Neon variants, and the `.github` directory, which houses the `mirror-osp-to-ooc.yaml` workflow for syncing repositories. The `README.md` provides project documentation. The components interact through the CI pipeline, which automates tasks like mirroring and building.

```
.
├── .github
│   └── workflows
│       └── mirror-osp-to-ooc.yaml
├── kde-neon-editions
│   ├── build-scripts
│   ├── configs
│   └── tools
├── README.md
```
<!-- AI:end:architecture -->

## Incus Engine Subsystem

KDE Neon Editions is the proposed Linux userspace development/build-host context for the Linux lane of the [Incus Engine Subsystem](https://github.com/Interested-Deving-1896/Incus-Engine-Subsystem). Other platform lanes remain separate. See [the integration and build qualification contract](docs/integrations/incus-engine-subsystem.md) for ownership boundaries, BDFS relationships, and current implementation status.

## Kapsule Incus Manager

[Kapsule Incus Manager (KIM)](https://github.com/Interested-Deving-1896/kapsule-incus-manager) is the intended **primary guest lifecycle and orchestration provider** consumed by KDE Neon Editions after qualification.

`IES -> KIM -> KDE Neon Editions`

KIM owns Incus-facing guest management and provisioning. KDE Neon Editions retains ownership of edition package composition, ISO builds, signing, and publication. The integration is currently contract-defined; it does not automatically install Incus, create guests, or alter a host. See [the KIM integration contract](docs/integrations/kapsule-incus-manager.md) and [the consumer manifest](kde-neon-editions/integrations/kapsule-incus-manager.yml).

## Install

<!-- Add installation instructions here. This section is yours — the AI will not modify it. -->

```bash
git clone https://github.com/Interested-Deving-1896/kde-neon-editions.git
cd kde-neon-editions
```

## Usage

<!-- Add usage examples here. This section is yours — the AI will not modify it. -->

## Configuration

<!-- Document configuration options here. This section is yours — the AI will not modify it. -->

## CI

<!-- AI:start:ci -->
The repository uses GitHub Actions for continuous integration.

- **mirror-osp-to-ooc.yaml**: Syncs the repository with the upstream source at `https://gitlab.com/openos-project/kde-ecosystem-deving/neon-deving/kde-neon-editions`. It triggers on a schedule or manual dispatch.
  - **Required secrets**:
    - `UPSTREAM_REPO_URL`: URL of the upstream repository.
    - `GITLAB_TOKEN`: Personal access token for authenticating with GitLab.
    - `GITHUB_TOKEN`: Automatically provided by GitHub for authentication with the repository.
<!-- AI:end:ci -->

## TUXEDO hardware support

Optional TUXEDO driver and vendor-kernel integration is documented in [TUXEDO hardware support](kde-neon-editions/TUXEDO-HARDWARE-SUPPORT.md). The GitHub source repositories are read-only mirrors; see that document for upstream contribution destinations and compatibility safeguards.

## Mirror chain

<!-- AI:start:mirror-chain -->
This repo is maintained in [`Interested-Deving-1896/kde-neon-editions`](https://github.com/Interested-Deving-1896/kde-neon-editions) and mirrored through:

```
Interested-Deving-1896/kde-neon-editions  ──►  OpenOS-Project-OSP/kde-neon-editions  ──►  OpenOS-Project-Ecosystem-OOC/kde-neon-editions
```

Changes flow downstream automatically via the hourly mirror chain in
[`fork-sync-all`](https://github.com/Interested-Deving-1896/fork-sync-all).
Direct commits to OSP or OOC are detected and opened as PRs back to `Interested-Deving-1896`.
<!-- AI:end:mirror-chain -->

## Contributors

<!-- AI:start:contributors -->
| Contributor | Commits |
|---|---|
| [@Interested-Deving-1896](https://github.com/Interested-Deving-1896) | 38 |
<!-- AI:end:contributors -->

## Origins

<!-- AI:start:origins -->
_Original project — no upstream influences recorded._
<!-- AI:end:origins -->

## Resources

<!-- AI:start:resources -->
| File | Description |
|---|---|
| [KIM consumer manifest](kde-neon-editions/integrations/kapsule-incus-manager.yml) | Versioned KIM consumer relationship and edition intent mapping |
| [KIM integration guide](docs/integrations/kapsule-incus-manager.md) | Ownership, activation gates, and safety requirements |
| [IES integration context](docs/integrations/incus-engine-subsystem.md) | Linux build-host context and platform boundaries |
<!-- AI:end:resources -->

## Accessibility

<!-- AI:start:accessibility -->
This repo uses automated accessibility auditing via `check-accessibility.yml`.

Checks include: CODEOWNERS ownership coverage, README screen-reader compatibility,
WCAG 2.1 AA HTML compliance, audio overview (espeak-ng), and Braille output (liblouis).




Run the [Check Accessibility](https://github.com/Interested-Deving-1896/kde-neon-editions/actions/workflows/check-accessibility.yml)
workflow to generate the first report and accessibility artifacts.
See the [W3C Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/standards-guidelines/wcag/)
for the underlying accessibility reference.
<!-- AI:end:accessibility -->

## License

<!-- AI:start:license -->
<!-- License not detected — add a LICENSE file to this repo. -->
<!-- AI:end:license -->


## Framework hardware support

Optional Framework Computer hardware support and source provenance are documented in [Framework hardware support](kde-neon-editions/FRAMEWORK-HARDWARE-SUPPORT.md). Firmware/EC operations remain separate protected workflows.
