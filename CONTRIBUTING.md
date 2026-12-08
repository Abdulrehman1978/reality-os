# Contributing to REALITY OS

Thank you for helping. REALITY OS is an open-source, local-first toolkit for **Agent Skills**: real-world skills that label what they actually know, and a trust layer that inspects third-party skills before you install them.

The project is in **early development**. Small, focused contributions are the most useful right now.

## Ground rules

These rules come from the project's design decisions. A pull request that breaks one cannot be merged, however good the rest of it is.

1. **Zero cost.** No paid APIs, paid services, subscriptions or hosted databases. Optional free services must be off by default and never required.
2. **Never execute imported content.** Code that analyzes third-party skills reads them as text. It never runs their scripts or installation steps.
3. **No telemetry.** Nothing is sent anywhere about users or their usage.
4. **Network access only through the central policy.** It is limited to the documented hosts (`api.github.com`, `raw.githubusercontent.com`).
5. **Python 3.10+, standard library only** for the core.
6. **Honest labels.** Never claim a skill is "safe". Static inspection is not proof of safety. Token numbers are estimates.
7. **Tests with every change.** New behavior needs tests; security rules need true-positive and true-negative fixtures.

## Set up

```bash
git clone https://github.com/<owner>/reality-os.git
cd reality-os
python3 -m unittest discover -s tests -v
python3 tools/validate.py
python3 tools/sync_framework.py --check
```

The validator reports routing-file issues with `RT001` for missing relative
links, `RT002` for missing backticked paths under an `Inputs` heading, `RT003`
when `CLAUDE.md` is not exactly `@AGENTS.md`, `RT004` when the root
`AGENTS.md` exceeds 60 lines, and `RT005` when a routing file is not readable
as UTF-8. These checks cover root `AGENTS.md` and `CONTEXT.md` files outside
`skills/`; links and paths inside fenced code blocks are ignored.

No installation step is needed. Everything uses the Python standard library.

## Ways to help

| Area | Examples | Label |
|---|---|---|
| Skills | Write one of the planned real-world skills from [`templates/skill/`](templates/skill/SKILL.md) | `skill` |
| Security rules | A new detection rule with fixtures (prompt injection, credential access, destructive commands) | `security` |
| Agent support | Verify an agent's documented skills paths; write tests for them | `agent-support` |
| Documentation | Clearer guides, examples, translations | `docs` |
| Bugs | Reproduce, write a failing test, fix | `bug` |

New to the project? Look for issues labeled **`good first issue`** or **`help wanted`**.

## Workflow

1. **Discuss first** for anything larger than a small fix. Open an issue or comment on an existing one, so that work is not duplicated.
2. Fork the repository and create a branch from `main`.
3. Keep the change small and focused: one topic per pull request.
4. Run the three commands in "Set up". CI runs the same checks on Python 3.10 and the latest stable version.
5. Open a pull request using the template. Explain what changed, why, and how you tested it.
6. A maintainer reviews it. Please be patient: the project is maintained by a small team.

## Review and CI

- `main` is protected: every change goes through a pull request, and both CI jobs (Python 3.10 and latest) must pass.
- Changes to the core (`intel/`, `tools/`, `tests/`, `framework/`, `.github/`, design documents) need a review from a code owner (see `.github/CODEOWNERS`). Skills and documentation are open to normal review.
- **First-time contributors:** GitHub does not run CI on your fork's pull request until a maintainer approves the run. We read the diff first, then approve it. This protects everyone, so please don't be surprised by a short wait.
- Please resolve review conversations before merge.

## Writing a skill

- Start from [`templates/skill/`](templates/skill/SKILL.md).
- Follow the six steps of the [Reality Verification Protocol](framework/reality-protocol.md): Understand, Investigate, Reason, Plan, Execute, Verify.
- Label claims `VERIFIED` (with a source and date), `ASSUMPTION`, `ESTIMATE` or `UNKNOWN`.
- Include `evals/evals.json` with normal, edge, adversarial and safety cases.
- `python3 tools/validate.py` must pass with all 37 quality gates.

## Reporting security problems

Please **do not** open a public issue for a vulnerability. See [SECURITY.md](SECURITY.md).

## Code of conduct

Everyone taking part must follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

By contributing, you agree that your contribution is licensed under the [MIT License](LICENSE).
