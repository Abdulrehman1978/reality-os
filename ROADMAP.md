# Roadmap

REALITY OS is in **early development**. This roadmap shows priorities, not dates.

## Now: v0.1, "inspect a skill before you install it"

Full design: [docs/DESIGN-v0.1.md](docs/DESIGN-v0.1.md).

- [x] **M1** Commit-pinned fetch: the tree and every file come from one commit and are checked (#1)
- [x] **M2** Scan every file (including `references/` and `assets/`) and detect capabilities: scripts, `` !`command` `` lines, `allowed-tools`, `hooks`, network hosts (#2, #3)
- [x] **M3** `inspect <github-url>`: a Trust Report in text and JSON (#4)
- [x] **M4** `install` for Claude Code (with confirmation) and `export` (ZIP for manual upload to Claude.ai / ChatGPT) (#5, #6)
- [x] **M5** Release v0.1: README demo, changelog, tagged release (v0.1.0)

## Next

- Update checks with a diff of what changed, plus rollback
- More agents (Codex, Cursor, Gemini CLI, Antigravity), each with tests of its documented paths
- Windows support
- More real-world skills (currently 1 of 15)

## Later

- A read-only local MCP server for approved skills
- Optional local personal features (private, never sent anywhere)
- A local dashboard

## Not planned

- Paid services, telemetry, or running third-party scripts

Planning background: [docs/architecture/](docs/architecture/README.md).
