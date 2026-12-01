[update-readmes]   Mode: rewrite — migrating to template structure...
# kde-neon-editions

[![AI agent ready](https://img.shields.io/badge/AI_agent-ready-2ea44f?style=flat-square)](https://github.com/Interested-Deving-1896/fork-sync-all/blob/main/DOCS/ai-agent-badges.md)
[![Open in Codex](https://img.shields.io/badge/Open_in-Codex-000000?style=flat-square&logo=openai&logoColor=white)](https://chatgpt.com/codex)
[![Open in Claude Code](https://img.shields.io/badge/Open_in-Claude_Code-d97757?style=flat-square&logo=anthropic&logoColor=white)](https://claude.ai/code)
[![Open in GitHub Copilot](https://img.shields.io/badge/Open_in-GitHub_Copilot-181717?style=flat-square)](https://github.com/copilot)
[![Open in Cursor](https://img.shields.io/badge/Open_in-Cursor-111111?style=flat-square)](https://cursor.com/agents)

<!-- AI:start:what-it-does -->
KDE Neon Editions maintains edition manifests, scripts, and CI workflows for building and qualifying KDE Neon variants.
<!-- AI:end:what-it-does -->

## Architecture

The repository owns KDE Neon package composition and edition build workflows. It consumes external subsystems through explicit, versioned contracts rather than embedding their implementation.

## Incus Engine Subsystem

KDE Neon Editions is a candidate Linux userspace development/build-host context for the Linux lane of [Incus Engine Subsystem](https://github.com/Interested-Deving-1896/Incus-Engine-Subsystem). This does not make KDE Neon the runtime host for every IES component.

## Kapsule Incus Manager

[Kapsule Incus Manager (KIM)](https://github.com/Interested-Deving-1896/kapsule-incus-manager) is the intended **primary guest lifecycle and orchestration provider** consumed by KDE Neon Editions after qualification.

`IES -> KIM -> KDE Neon Editions`

KIM owns Incus-facing guest management and provisioning. KDE Neon Editions retains ownership of edition package composition, ISO builds, signing, and publication. The integration is currently contract-defined; it does not automatically install Incus, create guests, or alter a host. See [the KIM integration contract](docs/integrations/kapsule-incus-manager.md) and [the consumer manifest](kde-neon-editions/integrations/kapsule-incus-manager.yml).

## Install

```bash
git clone https://github.com/Interested-Deving-1896/kde-neon-editions.git
cd kde-neon-editions
```

## Usage

Use the edition-specific manifests and scripts under `kde-neon-editions/`. KIM-backed guest operations remain disabled until an operator configures a compatible KIM API endpoint, explicit image, architecture, and disposable Incus target.

## Configuration

Edition package manifests remain authoritative for KDE Neon package composition. KIM integration configuration is separate and must not silently change ISO build or publication behavior.

## CI

Offline manifest validation and regression tests run through GitHub Actions. Live Incus operations are not part of ordinary ISO build CI.

## Mirror chain

```
Interested-Deving-1896/kde-neon-editions -> OpenOS-Project-OSP/kde-neon-editions -> OpenOS-Project-Ecosystem-OOC/kde-neon-editions
```

## Resources

| File | Description |
|---|---|
| [KIM consumer manifest](kde-neon-editions/integrations/kapsule-incus-manager.yml) | Versioned KIM consumer relationship and edition intent mapping |
| [KIM integration guide](docs/integrations/kapsule-incus-manager.md) | Ownership, activation gates, and safety requirements |
| [IES integration context](docs/integrations/incus-engine-subsystem.md) | Linux build-host context and platform boundaries |
| [Edition manifests](kde-neon-editions/) | Maintained KDE Neon edition definitions |

## License

See the repository license files and SPDX metadata.
