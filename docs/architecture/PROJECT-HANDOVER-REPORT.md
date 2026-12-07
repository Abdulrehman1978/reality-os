# REALITY OS — Project Handover Report

Prepared: 2026-11-23 · Development is **paused**. This report was written after inspecting the actual repository, running the test suite, and checking Git.

**Status labels used in this report:**

| Label | Meaning |
|---|---|
| **[IMPL+TESTED]** | Implemented and covered by passing automated tests |
| **[IMPL-PARTIAL]** | Implemented, but not fully tested, or tested only offline / once live |
| **[DOC-ONLY]** | Documented design; no implementation |
| **[PROPOSED]** | Proposed but **not approved** |
| **[UNVERIFIED]** | A fact or behavior not yet confirmed |

---

## 1. Vision and objectives

**Vision:** an open-source, zero-cost ecosystem of practical Agent Skills, with the tagline "Intelligence That Works in the Real World".
- Every skill follows the **Reality Verification Protocol**: Understand → Investigate → Reason → Plan → Execute → Verify.
- Every important claim carries an evidence label: VERIFIED / ASSUMPTION / ESTIMATE / UNKNOWN.

**Final objectives, as set by the owner across the sessions:**
- 15 high-quality skills, one per domain.
- Automated quality and security gates.
- A Global Skills Intelligence Network: discovery → analysis → index → graph → composer → directory.
- Token-efficiency and completeness engines.
- A controlled evolution engine.
- Personal Intelligence and Personal Evolution that are local-first, isolated per user, and never shared.
- Compatibility with Claude Code, OpenAI Codex, Cursor, Antigravity CLI, and Gemini CLI (legacy).
- **Strict zero-cost operation:** no paid APIs, services or subscriptions.

## 2. Architecture and major engines

| Engine | Purpose | Status |
|---|---|---|
| Reality Verification Protocol | Shared method copied into every skill | **[IMPL+TESTED]** [framework/reality-protocol.md](../../framework/reality-protocol.md) |
| Skill validator / quality gates | 17 gate codes: spec, metadata, sections, links, drift, evals, security, overlap | **[IMPL+TESTED]** [tools/validate.py](../../tools/validate.py) |
| GitHub discovery | Topic search, tree listing, raw fetch, rate-limit handling | **[IMPL-PARTIAL]** [intel/github.py](../../intel/github.py): offline tests + one small live run |
| Static analysis (intelligence) | Spec, category, stage, quality heuristic, deps, maintenance, security, license class | **[IMPL-PARTIAL]** [intel/analyze.py](../../intel/analyze.py): heuristics, regex security |
| Index / store | JSON index, history, approvals, license policy | **[IMPL+TESTED]** [intel/store.py](../../intel/store.py) |
| Knowledge graph | duplicate / complementary / workflow / depends / conflict edges | **[IMPL-PARTIAL]** [intel/graph.py](../../intel/graph.py): heuristic |
| Composer | Versioned composite workflows (references only) | **[IMPL-PARTIAL]** [intel/compose.py](../../intel/compose.py): keyword-based |
| Static directory | Searchable, XSS-safe, CSP page | **[IMPL+TESTED]** [intel/directory.py](../../intel/directory.py): plus one browser check |
| Unified security policy + `net.py` + zero-cost guard | One policy, hash manifest, host allow/deny lists, socket guard | **[DOC-ONLY]** plan §0, §7, §12.4 |
| Token efficiency engine | Static + optional local tokenizer estimates | **[DOC-ONLY]** plan §8 |
| Completeness engine | 10-element analysis | **[DOC-ONLY]** plan §3, §10 |
| Deterministic behavioral framework + optional local model | Scenario manifests, instruction coverage | **[DOC-ONLY]** plan §12 |
| Evolution Core (global + personal scopes) | Proposals, experiments, approvals, rollback | **[DOC-ONLY]** global part (plan §11); scopes **[PROPOSED]** |
| Personal Intelligence + Personal Evolution | Local observation, patterns, preferences, isolation | **[PROPOSED]** [personal-intelligence-proposal.md](personal-intelligence-proposal.md), [personal-intelligence-review.md](personal-intelligence-review.md) |
| Agent compatibility levels L1–L4 | Per agent and per path | **[DOC-ONLY]** plan §15; facts in [s0-baseline.md](s0-baseline.md) |

## 3. Completed work (exact files)

**Committed in `b0fec07`:**
- **Framework and template:** `framework/reality-protocol.md`, `templates/skill/SKILL.md`.
- **Pilot skill:** `skills/scam-check/` (`SKILL.md`, `references/red-flags.md`, `references/reality-protocol.md`, `evals/evals.json` with 7 cases).
- **Tools:** `tools/validate.py`, `tools/frontmatter.py`, `tools/sync_framework.py`.
- **Intelligence network prototype:** `intel/__init__.py`, `__main__.py`, `github.py`, `analyze.py`, `store.py`, `graph.py`, `compose.py`, `directory.py`.
- **Tests:** `tests/test_validate.py` (42 tests), `tests/test_intel.py` (23 tests).
- **CI:** `.github/workflows/validate.yml`.
- **Docs:**
  - `README.md`, `LICENSE` (MIT);
  - `docs/research/phase-1-2-report.md` (research + competitor analysis + 15-skill proposal);
  - `docs/intel/architecture.md`;
  - `docs/adr/decisions.md` (ADR-0001 … ADR-0010).

**Uncommitted (in the working tree):**

| File | Change |
|---|---|
| `.github/workflows/validate.yml` | Python matrix `["3.9","3.13"]` → `["3.10","3.x"]` (S0 option b) |
| `README.md` | "Python 3.9+" → "Python 3.10+" |
| `docs/adr/decisions.md` | ADR-0003 amended (minimum Python 3.10) |
| `docs/research/phase-1-2-report.md` | tooling line updated to Python ≥ 3.10 |
| `docs/architecture/v2-review-and-plan.md` (new) | Main v2 plan, **revision 3.1**: zero-cost policy; C1–C4; 17 stages; §16 S0 scope |
| `docs/architecture/s0-baseline.md` (new) | S0 facts with URLs and dates; agent profiles; 16 reconciliation items |
| `docs/architecture/personal-intelligence-proposal.md` (new) | Gap analysis for APE + PCI (partly superseded by the review) |
| `docs/architecture/personal-intelligence-review.md` (new) | Detailed review: hooks per agent, P1–P9, threat model, governance, K6/K7 |
| `docs/architecture/PROJECT-HANDOVER-REPORT.md` (new) | This report |

**Generated, Git-ignored (rebuildable with `python3 -m intel run`):** `index/skills.json`, `index/graph.json`, `site/directory.html`, `composites/…/1.0.0.json`.

## 4. Implementation vs proposed architecture

| Area | In code today | In the plan |
|---|---|---|
| Package | `intel/` + `tools/` | One `reality/` package (S1) |
| Security rules | Shared from `tools/validate.py` via a `sys.path` import (weakness W1) | Unified, hash-checked policy (S1–S2) |
| Network | `urllib` inside `intel/github.py` | All traffic through `net.py` with allow/deny lists (S1) |
| Storage | JSON index | SQLite `catalog.db` + per-profile `personal.db` (S3) |
| Discovery efficiency | Re-downloads unchanged files (W4) | SHA cache + ETags (S3, S8) |
| Quality | One heuristic score (W6) | Independent dimensions + confidence (S6) |
| Personal features | none | Proposed (S9a–S15b) |

## 5. Directory structure

```
reality-os/
├── .github/workflows/validate.yml
├── .gitignore  LICENSE  README.md
├── docs/
│   ├── adr/decisions.md
│   ├── architecture/  PROJECT-HANDOVER-REPORT.md, v2-review-and-plan.md, s0-baseline.md,
│   │                  personal-intelligence-proposal.md, personal-intelligence-review.md
│   ├── intel/architecture.md
│   └── research/phase-1-2-report.md
├── framework/reality-protocol.md
├── intel/  (8 modules)
├── skills/scam-check/  (SKILL.md, references/, evals/)
├── templates/skill/SKILL.md
├── tests/  test_validate.py, test_intel.py
├── tools/  validate.py, frontmatter.py, sync_framework.py
└── (ignored) index/, site/, composites/
```

## 6. Tests actually executed (2026-11-23)

| Command | Result |
|---|---|
| `python3 -m unittest discover -s tests` (Python 3.14.7) | **65 tests, OK** |
| `python3 tools/validate.py --strict` | PASSED: 1 skill, 0 errors, 0 warnings |
| `python3 tools/sync_framework.py --check` | in sync |
| Python 3.10 grammar check on all `.py` files | pass (syntax only) |
| Live GitHub discovery (earlier in development) | 33 skills from 3 repos with 4 API calls |
| Browser check of `site/directory.html` | search and filters worked, no console errors |

**Not executed:**
- Python 3.10 runtime;
- CI on GitHub (no remote);
- any behavioral eval of `scam-check` with an agent or model;
- anything for Codex, Cursor, Antigravity or Gemini.

## 7. Git state at handover

- Branch: `main` (only branch). Commits: 1 (`b0fec07`). Remotes: **none**. Tags: none.
- Uncommitted: 4 modified files + `docs/architecture/` (5 new files), as listed in §3.
- Nothing is pushed. **Committing the uncommitted work needs the owner's approval.**

## 8. Architecture documents and reviews

| Document | Role | Status |
|---|---|---|
| `docs/research/phase-1-2-report.md` | Market research, competitors, 15 skills, roadmap v1 | committed; v1 roadmap superseded by the v2 plan |
| `docs/intel/architecture.md` | Intelligence network prototype design | committed |
| `docs/adr/decisions.md` | ADR-0001–0010 (+0003 amended) | committed + 1 uncommitted change |
| `docs/architecture/v2-review-and-plan.md` | **Main plan, rev 3.1** | uncommitted; approved direction (zero-cost); next revision pending |
| `docs/architecture/s0-baseline.md` | S0 facts + 16 corrections | uncommitted; S0 done |
| `docs/architecture/personal-intelligence-proposal.md` | APE/PCI gap analysis | uncommitted; **[PROPOSED]**, partly superseded |
| `docs/architecture/personal-intelligence-review.md` | Detailed technical review | uncommitted; accepted as the basis for refinement, with the K6 change below |

## 9. Pending decisions (exact state)

**Approved by the owner:**
- the zero-cost direction (rev 3);
- C1–C4;
- S0 option (b): Python 3.10;
- Antigravity CLI added, with Gemini CLI kept as legacy;
- the technical review as the basis for refinement.

**Accepted with conditions (owner's last instruction):**
- K1–K5 accepted with their safeguards and tests.
- K6 accepted **only after the change** below.
- K7 accepted, with reliable attribution, deduplication, and Claude Code + Cursor overlap tests.
- P1–P9 must be explicit, enforceable and tested.
- Ollama stays off by default until its network behavior is verified.

**Awaiting the owner's approval:**

1. **The final decision matrix** (presented in the session, not yet approved). It covers K1–K7, P1–P9 and the 16 S0 corrections.
2. **K6 revised form:**
   - Personal profiles, cognitive and working patterns, and learning histories **never** enter any agent context and are never sent to any AI provider. Consent does not override this.
   - The "working-style skill" is removed.
   - Two type-level classes:
     - **P = private intelligence:** local only.
     - **G = general, non-personal configuration:** activatable manually, only after passing a de-personalization gate.
   - Personal intelligence affects REALITY OS's own local features only.
3. **16 S0 corrections** (details in [s0-baseline.md §6](s0-baseline.md)):

   | # | Correction |
   |---|---|
   | 1a | One-level skill placement for Antigravity |
   | 1b | Antigravity `references/` and `assets/` support unknown |
   | 2 | GitHub limits confirmed |
   | 3 | 304 responses are free only with a token |
   | 4 | Raw downloads treated as rate-limited |
   | 5 | Actions are blocked, not billed, without a payment method |
   | 6 | Pages free terms unknown |
   | 7 | OSV terms and data license unknown |
   | 8 | Hugging Face free download not explicit |
   | 9 | Tokenizer licenses confirmed |
   | 10 | Never call `tiktoken.get_encoding()` |
   | 11 | Manual L3 methods per agent |
   | 12 | L2 recorded per path, with the agents each path reaches |
   | 13 | Per-agent frontmatter profiles |
   | 14 | Python 3.10 text |
   | 15 | Agent-specific activation notice |

4. **P1–P9** (L3 auto-promotion conditions, in [personal-intelligence-review.md §2.1](personal-intelligence-review.md)):

   | # | Condition |
   |---|---|
   | P1 | Eligible target (never a third-party original) |
   | P2 | Permission-neutral frontmatter |
   | P3 | No executable change |
   | P4 | No new external connection |
   | P5 | Security not worse |
   | P6 | Behavior-preserving (T1–T3 only) |
   | P7 | No regression under the same manifest |
   | P8 | Token estimate ≤ original, diff ≤ 30% |
   | P9 | Reversible + reported |

   The precondition is that the user enabled L3.
5. **Personal Intelligence / Personal Evolution architecture:** observation via documented agent hooks only (no transcripts); `explicit` and `reality-activity` adapters; L1–L4 approval levels; per-profile isolation with optional AES-GCM encryption; governance and thresholds; sub-stages S9a/S9b/S9c/S12a/S12b/S15b.
6. **Next step agreed in principle:** present the **exact proposed file changes** for plan **revision 4** (plan + s0-baseline + the two personal docs + ADR-0011…0018) before editing anything.

## 10. Remaining stages and dependencies (plan rev 3.1, unchanged order)

| Stage | Depends on | Stage | Depends on |
|---|---|---|---|
| S0 ✅ done | — | S9 (+S9a/b/c proposed) | S3 |
| S1 package, unified policy, `net.py`, zero-cost guard | S0 | S10 token A/B | S4, S5 |
| S2 security v2 | S1 | S11 admission, library, activation | S2, S4, S6, S7, S9 |
| S3 SQLite, caches, profiles | S1 | S12 (+S12a/b proposed) evolution | S1, S5, S8, S10 |
| S4 token engine | S1, S3 | S13 curation, scheduler | S8, S11 |
| S5 deterministic evals | S3, S4 | S14 composer v2 | S6, S11 |
| S6 scoring v2 | S2, S4, S5 | S15 (+S15b proposed) UI, exporter | S4–S14 |
| S7 completeness | S3 | S16 more sources | S8 |
| S8 discovery v2 | S3 | 14 remaining skills | after S5 (recommended) |

## 11. What has NOT been implemented

- The `reality/` package, unified policy module, policy manifest, `net.py`, socket guard, and zero-cost guard tests.
- SQLite stores, caches, ETags, monitoring and scheduler.
- Token, completeness, scoring v2, deterministic behavioral framework, and the local-model adapter.
- Evolution engine (any scope); admission gates; personal library; activation into agent folders.
- All Personal Intelligence / Personal Evolution components, hooks, encryption, and the contribution exporter.
- Multi-view UI and dashboards.
- Any discovery source besides GitHub.
- **14 of the 15 planned skills** (only `scam-check` exists).
- Behavioral verification of any skill with any agent.
- CI execution (no remote).

## 12. Recommended next steps (not executed)

1. Approve or adjust the final decision matrix (K1–K7, P1–P9, 16 S0 corrections, K6 revised P/G boundary).
2. Ask for the **exact proposed file changes** for plan revision 4 and approve them; then apply them.
3. Decide whether to commit the uncommitted work (a commit checkpoint is recommended before S1).
4. Optionally create a private GitHub remote so CI can verify Python 3.10 (free for public repos; check private-repo terms first).
5. Then approve S1.

**Resuming from the external drive:** open the folder `/Volumes/My Passport/REALITY-OS` as the project in Claude Code, then read this report first.
