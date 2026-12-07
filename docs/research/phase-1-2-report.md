# REALITY OS — Phase 1 & 2 Report

Research, competitive analysis, architecture and roadmap.
Date of research: 2026-11-23. Every factual claim below is marked with its evidence level:

- **[V]** Verified from a primary source (link given, read on the date above)
- **[S]** Secondary source (aggregator / third-party write-up — directionally reliable, numbers may drift)
- **[A]** Our assumption or judgment — to be validated by real users

---

## 1. Market research

### 1.1 The format is now a cross-vendor standard

- **[V]** The Agent Skills specification ([agentskills.io/specification](https://agentskills.io/specification.md)) defines a skill as a directory containing at least a `SKILL.md`: YAML frontmatter + Markdown body, with optional `scripts/`, `references/`, `assets/`.
- **[V]** Required fields: `name` (1–64 chars, `a-z 0-9 -`, no leading/trailing/double hyphen, must equal the directory name) and `description` (1–1024 chars, says *what* and *when*). Optional: `license`, `compatibility` (≤500 chars), `metadata` (string→string map), `allowed-tools` (experimental).
- **[V]** Progressive disclosure: name+description (~100 tokens) are always loaded; the body (<5000 tokens recommended, SKILL.md <500 lines) loads on activation; resources load on demand. File references should be relative and one level deep.
- **[V]** OpenAI Codex reads skills from `.agents/skills` (repo, walking up to the root) and `~/.agents/skills`, and requires only `name` + `description` ([Codex docs](https://learn.chatgpt.com/docs/build-skills.md)).
- **[S]** Cursor (`.cursor/skills`), Gemini CLI (`.gemini/skills`), GitHub Copilot (`.github/skills`) and others also load skills, and several read the shared `.agents/skills` path ([vercel-labs skills CLI docs](https://www.mintlify.com/vercel-labs/skills/resources/compatibility)). **Paths shift between releases — Phase 7 must re-verify each one by actually installing.**

**Decision:** build strictly on the open spec, use no vendor-only frontmatter, and keep vendor differences inside the installer. *Why:* one source of truth works everywhere; vendor fields would fragment the catalog.

### 1.2 Where the ecosystem's attention is

- **[S]** The largest skill repos by stars (LinklyAI ranking, 2026-11-21): `mattpocock/skills` (~329k), `obra/superpowers` (~323k), `anthropics/skills` (~198k), `addyosmani/agent-skills` (~119k) ([source](https://github.com/LinklyAI/best-skills)). Counts vary by aggregator.
- **[S]** All four are **software-engineering focused**: personal engineering workflow (mattpocock), a full dev methodology with TDD and review (superpowers), the dev lifecycle from spec to ship (addyosmani), and official examples, mostly document and dev tasks (anthropics) ([summary sources](https://agentconn.com/agents/obra-superpowers), [addyosmani review](https://dev.to/yimtheppariyapol/addy-osmani-agent-skills-review-24-production-skills-726k-stars-22em)).
- **[S]** Marketplaces and registries (skills.sh, ClawHub, Tencent SkillHub) list very large volumes, and quality varies widely.

### 1.3 Underserved real-world problems **[A]**

People already ask agents about money, scams, travel rules, job offers, research papers and home repairs. These are exactly the areas where a confident but wrong answer does real harm, and where today's skill catalogs offer almost nothing structured. The gaps we see:

1. **Verification of current facts** (prices, visa rules, laws) — agents often answer from stale memory.
2. **Scam and manipulation defense** for ordinary people.
3. **Decision support** with honest uncertainty (offers, purchases, budgets).
4. **Execution + check loops** outside code — most non-dev prompts stop at advice.

## 2. Competitor analysis

| Dimension | Dev-focused leaders (superpowers, addyosmani, mattpocock) | Official examples (anthropics/skills) | Mass registries | **REALITY OS** |
|---|---|---|---|---|
| Audience | Developers | Developers / doc work | Everyone, unfiltered | Ordinary people + professionals |
| Shared method across skills | Yes (dev lifecycle) | No | No | Yes: Reality Verification Framework |
| Evidence labeling | Not a core feature **[A]** | No | No | Mandatory |
| Evals per skill | addyosmani has an eval framework **[S]** | Partial | Rare | Mandatory, validated in CI |
| Safety boundaries per skill | Varies | Varies | Rare | Mandatory section + checks |
| Quality gate for contributions | Maintainer review | Internal | Little or none | Automated gates + review checklist |

**Strengths to learn from (not copy):** small curated sets beat huge lists; a strong shared methodology (superpowers) creates loyalty; files users own and can edit (mattpocock) lower trust barriers.

**Weaknesses we can address:** (1) almost nothing for non-developers; (2) skills rarely separate facts from guesses; (3) registries have no quality floor; (4) skills seldom define what happens when tools or data are missing.

## 3. Unique value proposition

> **REALITY OS skills don't stop at advice. Each one follows the same six steps (Understand → Investigate → Reason → Plan → Execute → Verify), labels every claim as verified, assumed, estimated or unknown, and ships with tests that prove it.**

Three properties no competitor combines **[A]**:
1. **One method everywhere.** Learn it once, trust every skill.
2. **Honesty you can audit.** Evidence labels and source dates appear in the output.
3. **A quality floor.** No skill merges without passing automated gates and a written eval set.

## 4. Technical architecture

```
                 ┌─────────────────────────────────────────┐
                 │ framework/reality-protocol.md (single    │
                 │ source: 6 phases, evidence labels,       │
                 │ source procedure, high-impact rules)     │
                 └──────────────┬──────────────────────────┘
                     tools/sync_framework.py (copies, CI checks drift)
                                │
   skills/<name>/  ◄────────────┘
     SKILL.md            frontmatter (spec) + 6-phase body
     references/         reality-protocol.md + domain references
     scripts/            only when deterministic work is needed (stdlib only)
     assets/             templates, if needed
     evals/evals.json    REALITY OS addition: test cases
                                │
   tools/validate.py  ── gates ──┤── CI (.github/workflows/validate.yml)
   tests/             ── unit tests for the validator itself
   install.sh (Phase 3b) ──► .claude/skills | .agents/skills | .cursor/skills | .github/skills | .gemini/skills
```

Key decisions (full ADRs in `docs/adr/`):

| # | Decision | Why |
|---|---|---|
| ADR-0001 | Open spec only; REALITY metadata goes inside `metadata` | Portability across all agents; the spec explicitly allows `metadata`. |
| ADR-0002 | The framework is copied into every skill, not linked | A skill must work when installed alone; CI blocks drift between copies. |
| ADR-0003 | Tooling uses only the Python 3 standard library | No dependencies to install or audit. Python ships on macOS/Linux and is easy on Windows. |
| ADR-0004 | Restricted frontmatter subset, parsed by our own small parser | Without PyYAML we parse a strict, simple subset (scalars and one-level `metadata`). That is enough for the spec fields, and the restriction makes files easier to review. |

## 5. Proposed initial 15 skills

One per domain, each a distinct capability. Ordered by build priority (most frequent, highest harm first).

| # | Skill | Domain | Problem it solves | Execute + Verify example |
|---|---|---|---|---|
| 1 | `scam-check` | Digital Literacy | "Is this message/site/offer a scam?" | Checks the sender and links against official channels; verifies by contacting the organization through an independently found channel |
| 2 | `trip-feasibility` | Travel | Plans that fail on visas, transit times, closures | Checks entry rules on official government sources; verifies every leg has a buffer |
| 3 | `budget-reality-check` | Personal Finance (education) | Budgets built on guesses, not real spending | Builds the budget from the user's own statements; verifies the totals reconcile |
| 4 | `job-offer-compare` | Career | Comparing offers on salary alone | Full-compensation table; list of questions to confirm with the employer |
| 5 | `purchase-decision` | Consumer Intelligence | Overpaying, ignoring total cost of ownership | Dated price sources; verifies return and warranty terms |
| 6 | `study-appraisal` | Scientific Research | Over-trusting a single study or headline | Design/sample/limitations checklist; verifies the claim against the paper itself |
| 7 | `learning-path` | Learning | Courses without measurable progress | Milestones with self-tests; verifies by checking performance, not hours |
| 8 | `idea-validation` | Business | Building before testing demand | Riskiest-assumption tests; verifies with pre-set pass/fail criteria |
| 9 | `safe-automation` | Software & Technology | Repetitive computer tasks done by hand, or risky scripts | Dry-run-first script with backups; verifies output against the expected result |
| 10 | `home-fix-triage` | Everyday Problems | Home and appliance issues: DIY or call a pro? | Safety stop rules (gas, electricity, structure); verifies the fix held |
| 11 | `footprint-plan` | Sustainability | Effort spent on low-impact actions | Ranks actions by impact using cited factors; verifies with before/after usage |
| 12 | `weekly-reset` | Productivity | Plans that exceed real capacity | Capacity-based plan; end-of-week review against the plan |
| 13 | `negotiation-prep` | Communication | Going into negotiations unprepared | Walk-away point, best alternative, script; debrief after |
| 14 | `accessibility-check` | Accessibility | Inaccessible documents and pages | Script checks HTML basics; clearly lists what needs human testing |
| 15 | `community-project` | Community Projects | Local initiatives stalling on permits, people or money | Checklist of permits to verify with the local authority; milestone tracking |

**High-impact skills** (finance, travel, home safety, scam, job) carry `metadata.risk: high`. They must state when a qualified professional is needed. Finance skills are **education only**: no personalized investment advice.

## 6. Repository structure

```
reality-os/
├── README.md  LICENSE  CHANGELOG.md  CONTRIBUTING.md  SECURITY.md  CODE_OF_CONDUCT.md
├── framework/reality-protocol.md      # single source of the method
├── skills/<skill-name>/               # one folder per skill (spec-compliant)
├── templates/skill/                   # starting point for contributors
├── tools/                             # validate.py, sync_framework.py, frontmatter.py
├── tests/                             # unit tests + fixtures for the tools
├── docs/research/  docs/adr/  docs/quality/
└── .github/ (workflows, ISSUE_TEMPLATE, PULL_REQUEST_TEMPLATE.md)
```

## 7. Technology stack

- **Content:** Markdown + YAML frontmatter (the spec).
- **Tooling:** Python ≥3.10 (raised from 3.9 on 2026-11-23, see ADR-0003), standard library only; `unittest` for tests.
- **CI:** GitHub Actions (validate + tests on every PR).
- **Install:** a POSIX shell script plus manual copy instructions; no package manager is required.
- **Docs site (later, optional):** the README and Markdown only, until demand justifies a site.

*Why so small:* every dependency is a supply-chain risk and a contributor barrier. The work is mostly text.

## 8. Quality assurance strategy

**Automated gates (blocking in CI)** — `tools/validate.py`:
1. Spec frontmatter rules (name, description, lengths, characters, directory match).
2. REALITY metadata: `category` in the allowed list, `version` semver, `risk` in {low, medium, high}.
3. Required body sections: the six phases, Edge cases, Failure handling, Safety boundaries, Examples.
4. SKILL.md under 500 lines.
5. Every relative link resolves; references are one level deep.
6. Framework copy identical to `framework/reality-protocol.md`.
7. `evals/evals.json` exists, parses, has at least 5 cases with required keys, including at least 1 adversarial or safety case.
8. Security: no secret-like strings; no prompt-injection phrases in skill content; no dangerous script patterns (`curl … | sh`, `rm -rf /`, `eval` of remote input).
9. Overlap: description similarity between skills above a threshold is flagged for review.

**Human review rubric (scored 1–5 in the PR template)** — usefulness, accuracy, clarity, reproducibility, safety, maintainability. Gate: no score below 3, average ≥4, safety ≥4 for `risk: high`.

**Behavioral evals:** each case gives a prompt, expected behaviors and forbidden behaviors. Phase 5 adds a runner that sends cases to an agent CLI and grades results. *Honest limit:* until then, behavioral evals are run by reviewers by hand. CI checks only their structure.

## 9. Open-source launch strategy

- **License:** MIT. All content is original; no third-party skill text is copied, so there is no compatibility conflict. Every new dependency or imported asset must be checked first.
- **Contribution flow:** issue "Skill proposal" (problem, users, why not covered) → maintainer approval → PR from the template → CI gates → rubric review by 1 maintainer (2 for `risk: high`) → merge.
- **Versioning:** SemVer for the repo; each skill has its own `metadata.version`. Breaking changes to the protocol bump the major version.
- **Release:** tagged releases with generated notes (Phase 8).
- **Launch:** release v0.1 with 5 strong skills and real before/after examples, rather than 15 rushed ones. Post in agent communities, list on skills registries, and run a "Good first skill" program.
- **Success metrics:** installs, issues from real use, external contributors, eval pass rate. Not stars.

## 10. Realistic roadmap

| Stage | Deliverable | Done when |
|---|---|---|
| **3a (now)** | Framework, template, validator, tests, CI, pilot skill `scam-check` | Validator tests pass; pilot passes all gates |
| 3b | `install.sh` + compatibility notes | Install tested in at least Claude Code and Codex paths |
| 4a | Skills 2–5 (travel, budget, job, purchase) | Gates pass + manual eval run recorded |
| 4b | Skills 6–10 | Same |
| 4c | Skills 11–15 | Same |
| 5 | Eval runner (agent CLI), overlap tuning, regression baseline | Runner produces a report on all skills |
| 6 | README, branding, diagrams, community docs | Docs review complete |
| 7 | Real install test per agent; compatibility matrix filled from results only | Matrix shows only tested results |
| 8 | v0.1.0 release | Tag + release notes |
| 9 | Contributor program, triage rotation | First external skill merged |

**Rule:** the compatibility matrix and any "tests pass" statement come only from runs that actually happened.
