# REALITY OS v0.1 — Design

**One goal: inspect an Agent Skill before you install it.**

This is the working design for the first public release. It replaces the long planning documents for day-to-day work. Those stay in [`docs/architecture/`](architecture/README.md) as background.

Decisions here are marked **PM DECISION (delegated)**: made by the project manager under the owner's delegation of 2026-12-07. Earlier owner decisions are not changed.

## 1. User story

> "I found a skill on GitHub. Before I give it to my AI agent, I want to know exactly what it is, what it can make my agent do, and where it came from."

## 2. Scope

| In v0.1 | Not in v0.1 |
|---|---|
| `reality inspect <github-url>` → a **Trust Report** | personal intelligence and learning |
| Commit-pinned import of every file | automatic evolution |
| Static scan of **every** file (including `references/` and `assets/`) | dashboard |
| `reality install <skill> --agent claude-code` after explicit confirmation | MCP server |
| `reality export <skill>` → ZIP for manual upload to Claude.ai / ChatGPT | remote services of any kind |
| Text and JSON output | Windows support (planned next) |

## 3. Trust Report (text and JSON)

1. **Source:** owner/repo, path, the exact **commit SHA**, retrieval time.
2. **License:** repository license, the SKILL.md `license` field, a LICENSE file in the skill.
3. **Files:** every file, with its SHA-256 and size. Files that cannot be scanned are listed with the reason.
4. **Capabilities:** what the skill can make an agent do:
   - scripts;
   - `` !`command` `` lines;
   - `allowed-tools`;
   - `hooks`;
   - network hosts;
   - credential paths.
5. **Findings:** security rules that matched, with file and line.
6. **Quality:** the existing 37 validator rules.
7. **Reach:** which agents would load the skill from each install path.
8. **Verdict:** `BLOCKED`, `NEEDS_REVIEW` or `NO_KNOWN_ISSUES`, always followed by: *"Static inspection only. Not proof of safety."*

## 4. PM decisions (delegated)

| # | Decision | Why |
|---|---|---|
| D1 | Public repository on GitHub, MIT license | community contributions (owner request) |
| D2 | v0.1 scope is exactly section 2 | ship fast; one clear value |
| D3 | Fetch every file at **one commit SHA** and check its Git blob SHA | fixes a known mixing risk in the prototype |
| D4 | Scan every file. A file that cannot be read or scanned → `NEEDS_REVIEW` at least, never `NO_KNOWN_ISSUES` | fail closed |
| D5 | Reject symlinks, submodules and paths with `..` | path safety |
| D6 | `install` copies files (never links), only after the user types a confirmation, and refuses if the target already exists | no silent overwrite |
| D7 | Nothing imported is ever executed by REALITY OS | owner decision D-C1 |
| D8 | Python 3.10+, standard library only, no network except `api.github.com` and `raw.githubusercontent.com` | zero cost, simple install |
| D9 | No telemetry | owner decision CU-10 |

Larger design questions in `docs/architecture/` stay open until a later release needs them.

## 5. Milestones

| Milestone | Done when |
|---|---|
| M1 Commit-pinned fetch | tests show the tree and files come from one commit |
| M2 Full scan + capabilities | nested `references/` injection, `!`-commands and hooks are detected in tests |
| M3 `inspect` + Trust Report | text and JSON output on fixture skills; documented |
| M4 `install` (Claude Code) + `export` | confirmation, no overwrite, reach shown; ZIP passes the structure check |
| M5 Release v0.1 | README demo, changelog, tagged release, CI green |

Each milestone is split into small GitHub issues. Contributors are welcome on any of them.
