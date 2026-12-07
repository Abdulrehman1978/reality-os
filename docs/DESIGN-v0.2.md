# REALITY OS v0.2 — Design

**One goal: keep skills safe after they are installed.**

v0.1 answers "is this skill safe to install?". v0.2 answers the next questions users have:
- *What is already installed on my machine, and is it still what I approved?*
- *What changed upstream, and should I take the update?*
- *How do I undo it?*

Decisions are marked **PM DECISION (delegated)**, under the owner's delegation of 2026-12-07. Earlier owner decisions are not changed.

## 1. Scope

| In v0.2 | Not in v0.2 |
|---|---|
| `inspect` a **local folder** (no network) | MCP server |
| A local **install record** for skills REALITY OS installs | Windows support (research issue only) |
| `audit`: inspect every skill already in the agents' folders, including skills installed by other tools; detect drift | dashboard, personal features |
| `update`: show what changed upstream (files, capabilities, verdict), then apply after confirmation | automatic updates of any kind |
| `rollback` and `uninstall` (only what REALITY OS installed, only if unchanged) | remote or account integrations |
| Install target `.agents/skills/` (Codex, Gemini CLI, Copilot CLI, Grok Build; Antigravity for project scope) | — |

## 2. PM decisions (delegated)

| # | Decision | Why |
|---|---|---|
| E1 | The install record is a JSON file at `~/.reality-os/installs.json` (schema version, atomic write). SQLite comes later, when queries need it. | standard library, easy to read and repair |
| E2 | Every install keeps a **backup copy** of the installed version under `~/.reality-os/versions/<name>/<commit>/` | rollback must work offline |
| E3 | `audit` never changes anything. It reads skill folders, does not follow symlinks, and reports a symlinked skill as "symlink, not inspected" with its target. | a read-only audit is safe to run any time |
| E4 | **Drift** = an installed file whose SHA-256 differs from the install record, or a file added or removed. It is reported, never "fixed" silently. | the user decides |
| E5 | `update` never replaces a skill automatically. It fetches the new commit, inspects it fully, shows a diff of files, capabilities and verdict, and installs only after the typed confirmation (same rules as `install`). | no silent replacement |
| E6 | `uninstall` and `rollback` touch only folders recorded by REALITY OS, and only if they have no drift. With drift: report and stop. | never delete the user's own changes |
| E7 | `.agents/skills/` is offered as an install target with its reach shown first: it is read by more agents than `.claude/skills/`. | users of Codex, Gemini CLI and Copilot CLI |
| E8 | Windows stays unsupported in v0.2. A research issue documents a safe no-follow method first. | do it right, not fast |

## 3. Milestones

| # | Milestone | Done when |
|---|---|---|
| N1 | `inspect <local-folder>` | same Trust Report from a local folder, with no network; symlinks and special files flagged |
| N2 | Install record + backups | `install` writes the record and a backup; tests for atomic writes and an unreadable record |
| N3 | `audit` | lists every skill in known folders with verdict, origin (REALITY OS or other) and drift; read-only (tested) |
| N4 | `update` | update available → diff → confirmation → install; old version kept |
| N5 | `rollback` + `uninstall` | restore the previous version or remove it, refused on drift |
| N6 | `.agents/skills/` target | install there with reach shown; tests as for `.claude/skills/` |
| N7 | Release v0.2.0 | changelog, tagged release, CI green |

Each milestone is a GitHub issue. Contributors are welcome on any of them.
