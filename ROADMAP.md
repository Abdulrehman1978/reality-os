# Roadmap

REALITY OS is in **early development**. This roadmap shows priorities, not dates.

## Now: v0.2, "keep skills safe after they are installed"

Full design: [docs/DESIGN-v0.2.md](docs/DESIGN-v0.2.md).

- [x] **N1** `inspect <local-folder>`: the Trust Report for a skill on disk, with no network (#17)
- [x] **N2** Install record and backups (`~/.reality-os/`) (#18)
- [ ] **N3** `audit`: every skill in the agents' folders, with verdict, origin and drift (read-only) (#19)
- [ ] **N4** `update`: what changed upstream (files, capabilities, verdict), then install after confirmation (#20)
- [x] **N5** `rollback` and `uninstall`, refused when the user changed the files (#21)
- [ ] **N6** Install target `.agents/skills/` (Codex, Gemini CLI, Copilot CLI, Grok Build), reach shown first (#22)
- [ ] **N7** Release v0.2.0

## Done: v0.1.0, "inspect a skill before you install it"

Released 2026-12-08. Design: [docs/DESIGN-v0.1.md](docs/DESIGN-v0.1.md). Notes: [CHANGELOG.md](CHANGELOG.md).

- [x] Commit-pinned fetch (#1)
- [x] Scan every file and detect capabilities (#2, #3)
- [x] `inspect`: the Trust Report (#4)
- [x] `export` and `install` for Claude Code (#5, #6)

## Next

- Windows support (after research on safe file handling)
- More real-world skills (currently 1 of 15)

## Later

- A read-only local MCP server for approved skills
- Optional local personal features (private, never sent anywhere)
- A local dashboard

## Not planned

- Paid services, telemetry, automatic updates, or running third-party scripts

Planning background: [docs/architecture/](docs/architecture/README.md).
