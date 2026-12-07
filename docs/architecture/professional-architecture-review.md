# REALITY OS — Professional Architecture & Product Excellence Review

> **Review document only.** It approves nothing, changes no owner decision, and modifies no other file.
> Revision 4 (`v4-proposed-plan.md`) is still unapproved. M3 (remote repository) stays **OPEN**.
> Every recommendation here is **V4-PROPOSED** unless it cites an existing OWNER DECISION or REQ.

Date: 2026-11-23. Inputs read on the My Passport drive:
- requirements `docs/requirements/01…06`;
- `v2-review-and-plan.md` (rev 3.1);
- `v4-proposed-plan.md`;
- `FINAL-ARCHITECTURAL-DECISIONS.md`;
- the consolidated decision record (K1–K7, P1–P9, CU-1…CU-11, A1–A7b);
- the code in `intel/`, `tools/`, `tests/` at commit `b0fec07`.

Code facts below marked **[CODE]** were checked read-only on this date.

---

## A. Executive architectural assessment

**Verdict:** the *principles* are strong and unusually honest. The *delivery plan* is the main risk.

| Area | Assessment |
|---|---|
| Principles (zero cost, K6, no auto-execution, no auto-privilege, immutable gates, evidence labels) | Strong, coherent, testable. Keep them unchanged. |
| Working product | Small: 1 skill, a validator, a prototype intelligence network, 65 tests, no installable CLI, no packaging [CODE]. |
| Plan size | 25 roadmap rows (17 stages + subphases) before a first public release, with 1 skill. The plan is far larger than the product. |
| Biggest technical risks found | Two prototype security defects (B.2: version identity, unscanned references) and one future one (local dashboard CSRF/DNS rebinding, G.4). |
| Biggest product risk | Building personal intelligence (hooks across 5–6 agents, cognitive patterns, L3 promotion) before users can install and safely use a single skill. Under K6 its visible benefit is limited to REALITY OS's own recommendations, so its value must be proven before its cost is paid. |

**Main recommendation:**
- Keep every requirement and owner decision.
- **Re-sequence delivery** into releases (section M):
  - **R1** = a safe, installable "skills toolkit": validated skills, local catalog, security scan, permission-safe activation, health report.
  - Personal intelligence and evolution follow in later releases, gated on evidence.

Re-sequencing changes no owner decision, but it needs your approval (OPEN-R, section N).

---

## B. Current architecture: strengths and weaknesses

### B.1 Strengths
- Clear principles, recorded as ADRs and owner decisions; requirements stored verbatim.
- Zero dependencies (stdlib only) keeps the supply chain minimal.
- Validator with 37 rule IDs and 42 tests; intelligence prototype with an injected HTTP transport and 23 offline tests, including a "no execution" test.
- Conservative license policy (no description for unclear licenses); approvals reset on change (but see B.2-1).
- An honest labeling culture (VERIFIED / ESTIMATE / UNVERIFIED).

### B.2 Weaknesses (with evidence)

| # | Weakness | Evidence | Severity |
|---|---|---|---|
| B.2-1 | **Version identity is the SKILL.md blob SHA only.** A change to `scripts/`, `references/` or `assets/` does not change the version, so an earlier human approval is **kept**. This is an approval bypass. | [CODE] `intel/github.py:183` sets `blob_sha` from the SKILL.md tree entry. `intel/store.py:58` keeps `trust`/`approval` when that SHA is unchanged. The test `test_history_and_approval_reset_on_change` changes the SHA by hand together with the script, so it hides the defect. | **Critical** |
| B.2-2 | **`references/` and `assets/` are never fetched or scanned.** Only `scripts/*` with listed extensions and dependency manifests are fetched. Scripts with other extensions, or none, are ignored silently. | [CODE] `intel/github.py:189–190`. Violates MP-4 *"Hidden instructions in references"*. | **Critical** |
| B.2-3 | Runtime code imports a dev tool (`intel/analyze.py` → `tools/validate.py` via `sys.path`) | [CODE] `analyze.py:19` (known W1). This inverts the layering. | Major |
| B.2-4 | Overlapping rule IDs between validator and analyzer | [CODE]: SE001–SE004 in both, with different meaning (resolved by owner decision A6, not yet implemented) | Major |
| B.2-5 | No packaging or entry point; no `pyproject.toml` | [CODE] | Major (blocks usability) |
| B.2-6 | JSON index, no schema version or migrations | [CODE] `store.py` (`schema: 1`, no migration path) | Major (before user data exists) |
| B.2-7 | A test assumes every entry in `skills/` is a directory; it fails on exFAT (`._*` files) | observed 2026-11-23 | Minor |
| B.2-8 | `core.fileMode=false` on the exFAT working copy, so Git no longer tracks executable bits of skill scripts | `.git/config` on the drive | Minor (process) |
| B.2-9 | Plan complexity: 4 levels of documents (rev 3.1, v4, FINAL, reviews) with overlapping content; decisions spread across files | docs/architecture | Major (maintainability of decisions) |

---

## C. Recommended target architecture

**Recommendation: a modular monolith with ports and adapters, explicit service interfaces, and an internal append-only event log.** No microservices, no plugin runtime, no event bus.

| Option | Verdict | Reason |
|---|---|---|
| Modular monolith | **Adopt** | One local process, one install, zero cost; matches "ordinary personal computers" |
| Ports and adapters | **Adopt, narrowly** | Only where external variability exists: discovery sources, agent targets (Claude, Codex, Cursor, Antigravity, Gemini legacy, Copilot), local model runtime, clock/filesystem/network (for tests) |
| Explicit service interfaces | **Adopt** | `typing.Protocol` interfaces between bounded contexts; enables the privacy import rules in G.3 |
| Domain-driven design | **Light** | Use bounded contexts and a ubiquitous language (Skill, Version, Finding, Gate, Profile, Proposal). Skip DDD ceremony (aggregates, repositories everywhere). |
| Event-driven internals | **Only an append-only event log (SQLite table)** for audit and incremental processing | A bus adds complexity with no consumer outside the process |
| Plugin architecture | **Reject for v1** | Third-party plugins = executing third-party code, which contradicts D-C1, A1 and the no-auto-execution rule. Extend through **data** instead: agent profiles, rules and concept maps as reviewed data files. |
| Microservices | **Reject** | Cost, ops burden, no requirement |

**Bounded contexts (proposed):**

| Context | Owns |
|---|---|
| Kernel | config, paths, clock, ids, errors, the event log, `net.py` gateway |
| Policy | V-/A- rules, gates, L1–L4, P1–P9, P/G types, manifest |
| Catalog | discovery, catalog store, graph |
| Assessment | security, license, completeness, functional analysis, tokens, scoring |
| Delivery | library, activation, agent targets |
| Compose | workflows |
| Personal | profiles, observations, preferences, PersonalContext, de-personalization gate |
| Evolution | core, scopes, versions, rollback |
| Interfaces | CLI, dashboard, report |

**Dependency rules** (enforced by an AST import test, Low complexity):
- Interfaces → application services → domain.
- Policy is a leaf that everyone may import.
- **Catalog, Assessment, Delivery and Compose may not import Personal internals.** They receive only a `PersonalContext` value passed per call.
- Nothing imports `tools/`.

---

## D. Recommended repository structure

```
reality-os/
├── pyproject.toml                 # stdlib-only package, console entry "reality" (no runtime deps)
├── src/reality_os/
│   ├── kernel/        config, paths, ids, clock, errors, eventlog, net (sole HTTP gateway)
│   ├── policy/        rules_v.py (V- validator rules), rules_a.py (A- analyzer findings),
│   │                  gates.py, levels.py (L1–L4, P1–P9), classes.py (P/G), MANIFEST
│   ├── catalog/       ports.py, sources/github.py, store.py (catalog.db), graph.py
│   ├── assessment/    security.py, license.py, completeness.py, functional.py, tokens.py, scoring.py
│   ├── delivery/      library.py, activation.py, permissions.py, targets/ (one small adapter
│   │                  per agent + profiles/*.json as reviewed data)
│   ├── compose/       planner.py, composites.py
│   ├── personal/      profiles.py, store.py (personal.db), observe/, preferences.py,
│   │                  context.py (PersonalContext), depersonalize.py (S9d gate)
│   ├── evolution/     core.py, scopes.py, versions.py, rollback.py
│   └── interfaces/    cli/, report/ (health & trust), dashboard/ (later; read-only first)
├── skills/  framework/  templates/      # content, unchanged locations
├── tests/   unit/ integration/ security/ privacy/ migration/ perf/ fixtures/
├── tools/   dev-only: validate wrapper, sync_framework, release, check_imports
└── docs/    requirements/ (verbatim, read-only), decisions/ (ONE register),
             architecture/ (current plan only + history/), adr/, user/, contributing/
```

**What changes and why:**
- **`intel/` → `src/reality_os/{catalog,assessment,compose}`:** same code, moved without behavior change (B.2-3).
- **`tools/validate.py`:** becomes a thin wrapper over `policy` + `assessment`. The 37 rule IDs are preserved internally (A6).
- **One decision register** (`docs/decisions/register.md`) replaces decision content scattered across FINAL, v4 §1/§2, the handover report and the old matrix (B.2-9). The old files move to `docs/architecture/history/`, unchanged. *Moving files needs your approval.*
- **No module is split just for appearance:** `assessment/` stays one package.

**Cycles found:** none in the current code. The `sys.path` import is an inversion, not a cycle. The proposed import rules prevent future cycles.

---

## E. User experience and interface strategy

**Recommendation:**
- **CLI-first for every write or approval action.**
- **Static HTML report** for reading.
- A **local dashboard** later, and **read-only** until G.4 is implemented and reviewed.

Reasons: approvals are security decisions; a CLI cannot be driven by a malicious web page; a static report needs no server.

| Flow | Proposed CLI | Key UX rule |
|---|---|---|
| Install | `pip install .` / `pipx install .` (no deps) or `python -m reality_os` | Works offline; prints what it will never do (no paid calls, no telemetry, no execution) |
| Initial setup | `reality init` | Creates `~/.reality-os/` (0700); everything optional is **off**; asks nothing personal |
| Diagnostics | `reality doctor` | Python version; FTS5 availability; network allowlist; optional services on/off; token present (yes/no, never the value); agent folders found |
| Discover | `reality discover [--source github] [--budget N]` | Shows API budget used and remaining; "coverage is partial" statement |
| Inspect | `reality inspect <skill>` | **Findings first:** blocking findings, then permissions requested, then license, then completeness, then estimates. Scores last, each with confidence. |
| Security review | `reality scan <skill>`, `reality findings <skill>` | Each finding: ID (V-/A-), status confirmed/potential/suspicion, file:line, evidence excerpt, why it matters, and "a clean scan is not proof of safety" |
| Activate | `reality activate <skill> --agent <a> [--path …]` | Shows the agents reached by the path (S0-12), each permission in `allowed-tools` (A1), and scripts present; asks per permission (L4); refuses `Bash(*)` unless explicitly granted (A1b); no overlay on refusal (A1c) |
| Evaluate | `reality eval <skill>` | Deterministic results; "behavior in real agents: not verified" unless user-reported (CU-5) |
| Personal evolution (later) | `reality profile …`, `reality observe …`, `reality proposals …` | Off by default; every observation visible; nothing leaves the machine (K6) |
| Approve change | `reality approve <proposal>` | Shows the exact diff, evidence, manifest hash, gate results |
| Rollback | `reality rollback <skill> [--to <hash>]` | Verifies the hash; shows what changes back |
| Report | `reality report` | Health & Trust report (section I), Markdown + static HTML |

---

## F. Unified skill intelligence data model

**Principle:** **gate status, findings, scores and confidence are separate fields.** A **blocking finding always produces status BLOCKED**, whatever the scores. **No composite "overall score" is shown**; a test checks that a skill with a critical finding can never be ranked "trusted" or admitted.

```
SkillRecord
  identity:      {skill_id, source_kind, repo, path, name}
  provenance:    {author, source_url, discovered_at, last_upstream_change, attribution_text}
  version:       {tree_hash (sha256 over sorted path+bytes of ALL files), declared_version,
                  skill_md_hash, file_manifest[{path, sha256, size, kind}]}      # fixes B.2-1
  license:       {spdx | null, class: permissive|copyleft|unknown, declared, note}
  dependencies:  {python[], node[], manifests[], skills_mentioned[]}
  permissions:   {agent_fields: [{agent, field, value, scope}], unrestricted_shell: bool}   # A1/A1b
  findings[]:    {id (V-…|A-…), rule_version, status confirmed|potential|suspicion,
                  severity, file, line, evidence (≤160 chars), rationale}
  coverage:      {scanned_files[], unscannable_files[{path, reason}]}             # fixes B.2-2
  completeness:  {element -> present|partial|missing, gap_message}
  functional:    {purpose, inputs, outputs, limitations}  (from text; may be partial)
  compatibility: {agent -> {L1, L2(per path), L3, L4, evidence_refs}}
  tokens:        [{part, kind static|local-tokenizer|local-model:<id>, tokenizer, value}]
  evidence:      [{type deterministic|local-model|user-reported, manifest_hash, results}]
  classification:{class G|P, reason, gate_report_ref}                              # A3
  gate_state:    ADMISSIBLE | BLOCKED | NEEDS_APPROVAL | NOT_SCANNED  (+ reasons)
  scores:        {dimension -> {value|null, confidence, method, evidence_ref}}     # CU-7
  relations:     [{kind duplicate|complementary|alternative|workflow|depends|conflict, other, reason}]
  history:       [{tree_hash, seen_at, event}]
```

- **P-class records never exist in `catalog.db`.** They live only in `personal.db` (C3-a, A3).
- `tree_hash` replaces `blob_sha` as the approval key. Any byte change anywhere in the skill resets the approval.

---

## G. Security and privacy enforcement architecture

### G.1 Controls by moment

| Moment | Control | Source |
|---|---|---|
| Discovery | Only `net.py`; host allowlist and paid-AI deny list; token only from env, never stored or logged, sent only to `api.github.com` | D-C3, C1, MP-14 |
| Admission | Full-tree scan (B.2-2); unscannable files → `NEEDS_APPROVAL`; `Bash(*)` → HIGH (A1b); blocked statuses; license class; tree_hash bound | GN-E, MP-4, A1b |
| Library install | Pinned, content-addressed copy; files without the exec bit; class G/P assigned | D-C1, A3 |
| Activation | Re-verify tree_hash just before writing (TOCTOU); per-permission L4 approval (A1); no overlay on refusal (A1c); show path reach and agent notices; gate 11 class G; atomic write; activation record | A1, A1c, K6, S0-12/15 |
| Runtime (agent) | REALITY OS cannot control agents. Documented limits; optional user steps (e.g. Claude `disableSkillShellExecution`); no claims | honest limit |
| Personal processing | No network; local model only if verified and bound to 127.0.0.1 (C3-c); preference-injection rules | K6, OLL |
| Evolution | Write-path allowlist (personal store, experiment area); policy paths unwritable; manifest hash check | MP-7, AP-7 |

### G.2 Supply chain
- Zero runtime dependencies; optional extras pinned with hashes when used.
- Release artifacts get SHA-256 sums (section J).
- No `curl | sh` installers.

### G.3 K6 proof tests (canary method)
1. Seed every personal table and the spool with **unique canary strings**.
2. Run the full pipeline: discover (fake), assess, compose, activate, export, report, dashboard render.
3. Assert the canaries **never** appear in:
   - `catalog.db` bytes;
   - any agent skill directory;
   - exports;
   - logs;
   - generated reports meant for sharing;
   - any request body captured by the `net.py` test transport.
4. Also run the AST import rule from section C.

This is concrete evidence for R-c.

### G.4 Local dashboard (new finding, applies when built)
A localhost web UI can be attacked by any website the user visits:
- **CSRF:** the page posts to `127.0.0.1`.
- **DNS rebinding:** a domain re-resolves to `127.0.0.1`.

Required before any write action:
- bind `127.0.0.1` only;
- **Host header allowlist**;
- per-session random token;
- no CORS;
- state changes only by POST with a CSRF token;
- **approvals stay CLI-only in R1–R2.**

### G.5 What is not claimed
- Static analysis does not prove safety.
- Hooks can be disabled by agents.
- In-process guards do not stop malware running as the user (T6).

---

## H. Testing and quality strategy

| Layer | What | Acceptance criterion (measurable) |
|---|---|---|
| Unit | rules, parsers, gates, P1–P9, classifiers | Every V-/A- rule has ≥1 true-positive and ≥1 true-negative fixture |
| Integration | pipeline with fake GitHub, fake agents' folders | Repeat run: 0 raw downloads, 0 re-analyses; tree change → approval reset |
| Regression | frozen corpus of real-shaped skills (synthetic + permissively licensed samples) | No previously caught malicious fixture becomes undetected |
| Security | injection in references; `Bash(*)`; script-only change; TOCTOU; dashboard CSRF/rebinding (when built) | All refusals logged; tests named by threat |
| Privacy | canary test (G.3); socket guard; import rules | Zero canary hits; zero network connections in personal ops |
| Compatibility | L1/L2 per agent and path in temp dirs; L3/L4 user-reported only | No L3/L4 shown without an evidence record |
| Performance | budgets (section K) on a fixed fixture catalog | Within budget on the reference machine; regression > 20% fails |
| Failure recovery | crash mid-activation, mid-migration, mid-write | Atomic outcome: old or new state, never partial |
| Migration | every schema version → latest, with backup | Byte-equal data after round trip; rollback on failure |
| Docs claims | README counts and claims generated from the code where possible | E.g. a gate count test (prevents another "17 vs 37" error) |

**Validator and analyzer (A6):**
- Keep the 37 validator IDs internally.
- Expose them as `V-<ID>`.
- Analyzer findings get `A-<FAMILY>-<NNN>` with a mapping table. A test asserts no ID collision.

---

## I. System Health & Trust Report design

A local, deterministic report: `reality report` → Markdown + static HTML. No network, no telemetry (CU-10, A7b).

| Section | Content | Must show |
|---|---|---|
| Summary | Gate states of all skills (BLOCKED / NEEDS_APPROVAL / ADMISSIBLE / NOT_SCANNED) | Blocking items first |
| Security posture | findings by status and severity; unscannable files; permissions granted (A1) with dates | "A clean static scan is not proof of safety" |
| Inventory | library and active skills, by agent and path; class G/P counts | Path reach (S0-12) |
| Compatibility | L1–L4 per agent | `not verified` explicitly |
| Personal isolation | Last canary/privacy test result, if the user runs the self-test; profile count; encryption on/off | Never personal content itself |
| Evolution | proposals, promotions, rollbacks (counts + dates) | Level used (L2/L3) |
| Tests | Self-test results (`reality doctor --selftest`) with timestamps | Skipped tests listed |
| Reliability | Failed operations, migrations, last backup | — |
| Unverified assumptions | From the plan's list, still open | Counted, not hidden |
| Known limitations | Static list + current OPEN decisions (M3) | — |

Personal sections render **only locally** and are **excluded from any shareable variant** (a flag that a test checks).

---

## J. Open-source governance and release strategy

| Item | R1 (essential) | Later |
|---|---|---|
| README | Why different; install; CLI quick start; honest compatibility matrix (from records); limits | Screenshots, diagram polish |
| Architecture docs | One current plan + one decision register + ADR index | Full site |
| ADRs | Continue numbering; one ADR per decision class (0011–0018 + new: tree-hash identity, dashboard security, release sequencing) | — |
| CONTRIBUTING, Code of Conduct, SECURITY.md (private reporting channel) | Yes | — |
| Issue / PR templates, skill review checklist | Yes (skill proposal, bug, security-lite) | More templates |
| CHANGELOG + release notes | Yes (Keep a Changelog style) | — |
| Versioning | SemVer for the package (0.x until stable); per-skill `metadata.version`; policy version in the manifest | — |
| Code ownership | Single maintainer today. CODEOWNERS alone is insufficient, so add a **CI check that blocks changes to protected paths without an ADR reference**. | Real CODEOWNERS when there are more maintainers |
| License management | MIT; third-party content never vendored without permission (ADR-0008); `NOTICE` if needed | Automated license report |
| Reproducible builds | Zero deps → `python -m build` produces a deterministic sdist/wheel; publish SHA-256 sums | Signed releases |
| Release automation | **Depends on M3 (OPEN).** Fallback: a local release script (tag + build + checksums) that needs no hosting | CI releases if a public remote is chosen |

---

## K. Performance and scalability

| Topic | Recommendation | Target (to be measured, not claimed) |
|---|---|---|
| Incremental discovery | Per-repo tree ETag + per-file SHA; skip unchanged; budget per run | Repeat run of 100 repos: 0 raw downloads |
| Rate limits | Honest coverage: unauthenticated 60/h means small batches; recommend the optional free token; persistent resume cursor | Never exceed limits; resume after reset |
| Large repos | Handle truncated trees (fallback per-directory listing); cap files per skill; unscannable → NEEDS_APPROVAL, never skipped silently | — |
| Local index | SQLite WAL; indexes on ids and hashes; FTS5 when available (`reality doctor` checks), LIKE fallback | Search < 300 ms on 10k skills |
| Graph | Keep the inverted-index candidate pairs; recompute incrementally per changed skill | — |
| Tokens | Static estimate is O(n); local tokenizer optional | — |
| Memory | Stream file reads; never load the whole catalog into memory | < 300 MB peak on 10k skills |
| Reference machine | Document one (e.g. 8 GB RAM laptop); perf tests run there | — |

---

## L. Autonomous evolution governance

What is already right:
- proposals as data;
- L1–L4;
- P1–P9;
- protected paths;
- rollback by hash;
- scopes (K4);
- no silent modification (A1c, A3).

Recommendations:
1. **Evolution writes only to an allowlisted set of paths** (experiment area, personal versions). Everything else is refused by `kernel` (test).
2. **Policy integrity, two ways:** the manifest hash check (runtime) **plus** the CI protected-path check (J).
3. **Every change carries an evidence bundle:**
   - diff;
   - tree_hash before and after;
   - manifest hash;
   - gate results;
   - classification report;
   - who/what approved.
4. **Rollback is tested in every release:** a synthetic promote → rollback → byte-identical test.
5. **Deliver L2 (experiments + human approval) before L3.**
   - L3 (T1–T3 only) gives small benefit for high verification cost (P6 sentence equivalence is brittle).
   - Recommend implementing L3 last, behind its own opt-in (K2 preserved; only the order changes).
6. **Personal and general scopes in separate databases** (already decided); the evolution core receives a scope handle, never paths.

---

## M. Revised roadmap recommendations

### M.1 Problems in the current roadmap
- **Missing:** packaging/CLI (no stage); tree-hash identity; full-tree scanning; migrations before first persistent DB; dashboard security; decision-register consolidation.
- **Ordering:** first public release (S16b) is last, after 24 rows.
- **Parallelizable:**
  - S2 ∥ S3 after S1;
  - S4 ∥ S7;
  - S8 ∥ S5;
  - S0b any time;
  - docs (S15c essentials) in parallel from R0.
- **Too ambitious for a first release:**
  - hooks for 6 agents (S9b);
  - cognitive patterns;
  - L3;
  - curation;
  - 8-center dashboard;
  - 15 skills at once.

### M.2 Proposed delivery (sequence only; every stage and decision preserved)

| Release | Goal | Stages (existing IDs) | New work (V4-PROPOSED) |
|---|---|---|---|
| **R0 Foundation** | Correct and safe core | S0b, S1, S2, S3 (catalog part + migrations) | tree-hash identity; full-tree scan; packaging + CLI skeleton; decision register; protected-path CI check (or local check if M3 stays unresolved) |
| **R1 Safe Skills Toolkit** (first usable public release) | Install, discover, inspect, activate safely, report | S4 (static), S5, **SK batch 1 (≈5 skills)**, S8 (minimal), S11 (admission + activation; first targets Claude Code and `.agents/skills`, others after S0b), **S15c essentials**, **S16b** (depends on M3; local release script otherwise) | Health & Trust report; canary privacy suite |
| **R2 Intelligence** | Better evaluation and composition | S6, S7 (+functional), S10, S12c, S14, more SK batches, more agent targets | read-only dashboard (G.4) |
| **R3 Personal** | Personal intelligence, local only | S9a (explicit + activity) → **evidence checkpoint** → S9d → S9b (one agent first) → S9c; S12a/S12b (L2 first, L3 last); S13; S15b; S15 (full dashboard with G.4 controls); S16 | value measurement before expanding hooks to more agents |

**Why:**
- Users get a useful, safe product early.
- The riskiest and least-proven parts (cognitive learning under K6, L3) are built after the foundation they depend on is stable.
- They are justified by an evidence checkpoint rather than assumption.

### M.3 Missing acceptance criteria to add
- Install: works on a clean machine with only Python ≥3.10.
- Activation: permission-refusal path leaves no files.
- Report: deterministic output for a fixture.
- Migration: round-trip.
- Performance budgets (K).
- Canary suite (G.3).

---

## N. Risks, trade-offs and unresolved decisions

| Item | Status |
|---|---|
| M3 remote repository visibility (public / private / none) | **OPEN** (unchanged) |
| **OPEN-R:** release sequencing R0–R3 (section M) | **OPEN** (new; changes order only, not decisions) |
| **OPEN-D:** consolidate decisions into one register and move superseded docs to `history/` | **OPEN** (new) |
| **OPEN-T:** tree_hash as version identity (replaces SKILL.md blob SHA) | **OPEN** (new; security fix) |
| **OPEN-UI:** CLI-only approvals; read-only dashboard until G.4 | **OPEN** (new) |
| Trade-off: stdlib-only means a custom parser, no YAML, slower features | Accepted (D-C2 / ADR-0003) |
| Trade-off: personal intelligence later means APE/PCI value is delayed | Requirement preserved; sequencing needs approval |
| Risk: vendor hook schemas drift | One agent first; profiles as data with doc URL and date |
| Risk: the project depends on a single maintainer | Governance kept light; CI checks instead of human gates |
| Risk: exFAT working copy (`._*`, no exec bits) | Recommend keeping the **working** copy on an APFS volume and the drive for backups, if storage allows (owner's choice) |

All OWNER DECISIONS (K1–K7, P1–P9 requirement, CU-1…CU-11, A1–A7b, D-*) are **unchanged** by this review.

---

## O. Prioritized improvement backlog

Columns:
- **Owner?** = changes an owner decision (all "No").
- **Cost/Deps** = new cost or dependencies.

### P0 — Mandatory security and correctness

| ID | Problem | Solution | Why | Deps | Cx | Owner? | Cost/Deps | Test |
|---|---|---|---|---|---|---|---|---|
| P0-1 | Approval survives script/reference changes (B.2-1) | Version = tree_hash over all files; approvals bound to it | Prevents approval bypass | S3 | M | No | None | Change only `scripts/x.py` → approval reset |
| P0-2 | References, assets and other files unscanned (B.2-2) | Scan all text files; unscannable → NEEDS_APPROVAL; coverage recorded | MP-4 hidden instructions | S2 | M | No | None | Injection in `references/a.md` detected; binary file → NEEDS_APPROVAL |
| P0-3 | Privilege grants via `allowed-tools` | Permission model + per-permission L4 at activation; `Bash(*)` HIGH; no overlay on refusal | A1/A1b/A1c, MP-4 | S11, S0b (per-agent fields) | M | No (implements A1) | None | No activation without a grant record; refusal leaves no files |
| P0-4 | TOCTOU at activation | Re-verify tree_hash before an atomic write | Integrity | P0-1 | L | No | None | Tamper library copy → activation refused |
| P0-5 | Token handling regression risk | Restore C1 rule + canary token test | MP-14, C1 | S1 | L | No | None | Token value absent from DBs, logs, exports |
| P0-6 | K6 proof | Canary privacy suite + import rules | K6, R-c | S1, S3 | M | No | None | Zero canary hits (G.3) |
| P0-7 | Policy tampering | Manifest hash check + protected-path check + evolution write allowlist | MP-7, AP-7 | S1 | M | No | None | Edit policy without manifest → refusal |
| P0-8 | Data loss on schema change | `schema_version`, backup-before-migrate, transactional migrations | Data integrity | S3 | M | No | None | Round-trip and failure-rollback tests |
| P0-9 | Rule ID collisions | V-/A- namespaces + mapping | A6 | S1 | L | No | None | No duplicate IDs |
| P0-10 | Fragile test on exFAT | Iterate directories only | Correctness | — | L | No | None | `._*` files present → tests pass |

### P1 — First usable release

| ID | Problem | Solution | Why | Deps | Cx | Owner? | Cost/Deps | Test |
|---|---|---|---|---|---|---|---|---|
| P1-1 | Not installable | `pyproject.toml`, `src/` layout, `reality` entry point, zero deps | Usability | S1 | L | No | None | Clean venv install + `reality doctor` |
| P1-2 | No user workflow | CLI commands of section E, findings-first output | Product | P1-1 | M | No | None | Golden-output tests |
| P1-3 | Data model inconsistency | SkillRecord (F) in `catalog.db`; gate_state separate from scores | Trust clarity | S3 | M | No | None | Critical finding → BLOCKED regardless of scores |
| P1-4 | No trust overview | Health & Trust report (I) | Transparency | P1-3 | M | No | None | Deterministic fixture report; personal sections excluded from shareable variant |
| P1-5 | Too many agents at once | R1 targets: Claude Code + `.agents/skills`; others after S0b | Focus | S0b | M | No (CU-1 kept; timing only) | None | L1/L2 tests per path |
| P1-6 | 1 skill only | SK batch of ≈5 skills | BR-4 value | S4, S5 | H | No (CU-9 kept) | None | 37 rules + coverage + estimate per skill |
| P1-7 | No community basics | CONTRIBUTING, SECURITY, CoC, CHANGELOG, templates | BR-7/8 | — | L | No (CU-8 kept) | None | Files present; links valid |
| P1-8 | Release path | Local release script; CI release only after M3 | BR-8, ZC-7 | M3 | L | No | None (public CI free; private may be blocked) | Checksums reproducible |
| P1-9 | Discovery waste | Tree ETag + SHA cache + budget + resume | ZC-DIS | S3 | M | No | None | Repeat run 0 raw downloads |
| P1-10 | Scattered decisions | One decision register; history folder | Maintainability | OPEN-D | L | No | None | Every decision ID resolvable once |

### P2 — Important improvements

| ID | Problem | Solution | Why | Deps | Cx | Owner? | Cost/Deps | Test |
|---|---|---|---|---|---|---|---|---|
| P2-1 | Quality insight | Scoring v2 (11 dims, no overall score), completeness + functional analysis | MP-3, MP-6, MP-10 | S6, S7 | M | No | None | `null` + confidence where not measurable |
| P2-2 | Token insight | S4 optional local tokenizers; S10 A/B | MP-5 | S4, S5 | M | No | Optional extras only | Socket guard with libraries |
| P2-3 | Graph quality | S12c incl. `alternative` relation; incremental | MP-3, MP-16 | S8 | M | No (A7) | None | Fixture relations |
| P2-4 | Workflows | S14 composer v2 | GN-D, MP-9 | S6, S11 | M | No | None | Business-formation fixture |
| P2-5 | Visual browsing | Read-only dashboard with G.4 controls | MP-12 | P1-4 | M | No | None | CSRF/rebinding tests |
| P2-6 | More agents | Remaining targets after S0b | BR-5, MP-13 | S0b | M | No | None | L1/L2 per agent |

### P3 — Future enhancements

| ID | Problem | Solution | Why | Deps | Cx | Owner? | Cost/Deps | Test |
|---|---|---|---|---|---|---|---|---|
| P3-1 | Personal intelligence | S9a explicit + activity → evidence checkpoint → S9d → S9b (one agent) → S9c | APE, PCI (local, K6) | R2 | H | No (sequence only, OPEN-R) | Optional `cryptography` for S9c | Proposal §9 tests + canary suite |
| P3-2 | Personal evolution | S12a/S12b: L2 first, L3 last | AP-2, AP-7, K2 | P3-1, S5 | H | No | None | P1–P9 rejection tests; rollback byte-identical |
| P3-3 | Curation | S13 opt-in | MP-8 | S11, P3-1 | M | No | None | Nothing qualifies → nothing added |
| P3-4 | Sharing | S15b exporter on the S9d gate | AP-4, PC-5 | S9d | M | No | None | Gate fixtures; local file only |
| P3-5 | More sources | S16 free registries + community repos | GN-A, MP-2 | S8 | M | No | None | Terms recorded per source |
| P3-6 | Analytics | Local-only analytics in the dashboard | MP-16, A7b | P2-5 | L | No | None | Zero network |
| P3-7 | Isolated execution | Research a free, user-installed container runtime (UNVERIFIED cost and licensing) | CU-2 | — | H | No | Possibly heavy optional software | Research report only |

---

**Summary of decisions this review asks for (none taken here):**
- OPEN-R (release sequencing);
- OPEN-D (one decision register);
- OPEN-T (tree_hash identity);
- OPEN-UI (CLI-only approvals, read-only dashboard).

M3 remains OPEN.
