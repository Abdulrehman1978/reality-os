# Changelog

All notable changes to REALITY OS. Versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `python3 -m intel update NAME` (#20):
  - fetches the skill again from its recorded branch (or local folder) at one pinned commit, and inspects it with the install rules;
  - shows a diff first: files, scripts, load-time commands, hooks, tool permissions, and the verdict before and after;
  - typed confirmation; refused on drift; the current version keeps a verified backup for `rollback`;
  - staged, verified and swapped in; any failure puts the old version back and leaves the record unchanged;
  - never automatic. `--ref` follows another branch.
- The install record now keeps the branch a skill was installed from (`source.ref`). Older records follow the repository's default branch.
- `update`, `rollback` and `uninstall` stop if an interrupted operation left a staging folder behind, and say how to recover.
- `python3 -m intel rollback NAME` and `python3 -m intel uninstall NAME` (#21):
  - only for skills in the install record; other folders are refused;
  - refused on drift (a file added, removed, changed or made executable), so user edits are never deleted;
  - refused through symlinked folders; typed confirmation; backups are kept;
  - rollback re-inspects the backup with the install rules, stages and verifies it, and undoes itself if the record cannot be saved.
- The install record keeps the source, verdict and file hashes of earlier versions, so a rollback can check its backup.
- `install --agent agents`: install into `.agents/skills/` (user or project scope), with the same rules as Claude Code installs; the agents that read that folder are shown first (#22, thanks @Arks-06).

## [0.1.1] — 2026-12-08

### Added
- `inspect`, `export` and `install` accept a **local skill folder**, with no network (#17), for example:

  ```bash
  python3 -m intel inspect ~/.claude/skills/some-skill
  ```

  - Symlinks, FIFOs and devices are never followed or read; they are flagged (`SE017`, `SE018`).
  - Operating-system files (`.DS_Store`, `._*`, `Thumbs.db`, `.git/`) are listed as excluded, never hidden.

### Fixed
Two false positives, found by auditing the 293 skills of a real Claude Code plugin (#27):
- `SE015`: `!` inside a code span (Dart's `` `!` ``) or after a word (Rust's `` `assert_eq!` ``) is no longer taken for a load-time command. Real `` !`command` `` lines are still found.
- `SE011`: environment variables in code (`process.env`, `context.env`) are no longer taken for `.env` files. Real files (`.env`, `~/.env`, `secrets.env`) are still flagged.

On those 293 skills, `NEEDS_REVIEW` went from 11 to 5. A third rule, the injection phrase quoted inside a warning, is open for discussion in #26.

## [0.1.0] — 2026-12-08

First public release: **inspect an Agent Skill before you install it.**

### Added
- `python3 -m intel inspect <github-link>`: a **Trust Report** for one skill (#4):
  - the exact commit and a pinned link;
  - the license;
  - every file with its size, Git blob SHA and SHA-256;
  - capabilities, security findings and quality checks;
  - which agents read each install folder;
  - a verdict (`NO_KNOWN_ISSUES` / `NEEDS_REVIEW` / `BLOCKED`).

  Text or `--json`. Exit codes 0–3 for scripts and CI.
- `python3 -m intel export <github-link>`: a deterministic ZIP of the exact inspected files, plus its Trust Report, for **manual** upload to Claude.ai or ChatGPT (#5). See [docs/EXPORT.md](docs/EXPORT.md).
- `python3 -m intel install <github-link> --scope user|project`: install for Claude Code (#6):
  - typed confirmation;
  - copies (never links);
  - refuses symlinked folders and existing skills;
  - tool permissions approved explicitly;
  - verified write.
- Detection of `` !`command` `` lines (run by Claude Code when a skill loads) and `hooks` in skills (#3).
- Contributor guide, security policy, code of conduct, roadmap, issue and PR templates.

### Changed
- GitHub discovery reads the tree and **every file from one commit**, and checks each file against its Git blob SHA (#1).
- **Every file** of a skill is scanned, at every depth. Files that cannot be scanned are listed, and the verdict becomes at least `NEEDS_REVIEW` (#2).
- Script-only rules apply to script files only, so documentation that mentions `curl` is no longer flagged (#2).
- README agent paths checked against official documentation (#7). Thanks to friedman-max for the first community contribution.
- Minimum Python version is 3.10.

### Limits
- Static inspection only. **Not proof of safety.**
- `install` supports Claude Code on macOS and Linux. Windows is not supported yet.
- ChatGPT's accepted upload format is not verified.
- Unauthenticated GitHub access is limited to 60 API requests per hour. Set `GITHUB_TOKEN` for more.
