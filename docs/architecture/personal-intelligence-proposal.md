# Personal Intelligence & Evolution — Gap Analysis and Unified Architecture

Status: **proposal for approval. The architecture plan (`v2-review-and-plan.md`) has NOT been modified.** No code changed.
Date: 2026-11-23 · Inputs: requirement **APE** (Autonomous Personal Evolution Engine, sections 1–12) and requirement **PCI** (Personal Cognitive Intelligence Engine, sections 1–8), compared with plan revision 3.1 and `s0-baseline.md`.

---

## 0. The honest core: what "learning" can mean in this architecture

Both documents ask the system to *learn* and *evolve*. Under the zero-cost and local-first rules, learning in REALITY OS means exactly three things, and nothing more is claimed:

| Mechanism | What it is | Available |
|---|---|---|
| **Structured observation and aggregation** | Recording small, typed events (e.g. "skill X used", "user shortened the answer", "option B chosen over A on criterion *cost*") and counting them over time, contexts and days | Always (deterministic, stdlib) |
| **Rule-based pattern detection with confidence** | Turning repeated events into *candidate patterns* when thresholds are met (count, distinct days, consistent context), scored with an explainable confidence, and shown to the user for confirmation | Always (deterministic) |
| **Optional local-model interpretation** | A local open-source model (localhost, off by default) classifies interactions into pattern categories or drafts skill text. Its output is treated as **untrusted data** and goes through the same gates. | Only if the user enables it |

**What does not happen:**
- no model training or fine-tuning;
- no weights updated;
- no shared model;
- no claim that the system "understands how a person thinks".

Personal learning is **data in a local database** (observations, patterns, preferences, skill versions). It therefore can never become shared training data unless the user exports it, and the export pipeline (§7) never exports observations or patterns at all.

---

## 1. Requirement coverage: existing, partial, missing

Legend: ✅ in plan · 🟡 partly in plan · ❌ missing · ⚠ conflicts with the current plan (see §2)

### 1.1 APE — Autonomous Personal Evolution

| APE § | Requirement | Plan today | Gap |
|---|---|---|---|
| 1 | Learn from work patterns, recurring tasks, feedback, local performance | 🟡 declared interests + recommendation feedback only (§9) | ❌ No usage-observation source. ⚠ "No conversation reading" (§9). |
| 1 | Identify repeated tasks, frequent skills, workflows, preferences, errors, inefficiencies, missing capabilities, skills needing improvement, token opportunities | 🟡 token and completeness analysis exist for skills; no usage side | ❌ Pattern detectors, recurrence rules, evidence thresholds |
| 1 | Single interaction ≠ permanent preference | ✅ stated for interests | 🟡 Needs formal thresholds + confirmation states |
| 2 | Autonomous personal skill development (10 steps) | 🟡 Global evolution (S12) has proposal → experiment → approval → rollback | ❌ Personal scope; user-need detection; gap analysis against the personal library |
| 2 | Create entirely new personal skills | ❌ | ❌ Skill synthesis (template-based; optional local-model drafting) |
| 2 | Preserve authorship; derivatives not presented as originals | ✅ license policy, overlays (§11) | 🟡 Provenance record per personal version |
| 3 | Isolated per-user environment; store preferences, interests, patterns, versions, proposals, evaluations, optimizations locally | 🟡 `personal.db` (interests, feedback, library) | ❌ Tables for observations, patterns, personal versions, personal proposals, evaluation and performance history; multi-profile isolation |
| 3 | No central transmission; no training on private data | ✅ zero-cost + `net.py` + no telemetry | 🟡 Explicit "never-exportable" data classes |
| 4 | Two intelligence layers (global / personal) | 🟡 catalog.db vs personal.db | 🟡 Formal interface between them |
| 4 | Voluntary contribution with personal-data removal, license and security checks | ❌ | ❌ Contribution pipeline (§7) |
| 5 | Periodic + after-activity, low resource use, configurable, pause/disable | 🟡 monitor (S8) for discovery only | ❌ Personal scheduler, resource budgets, pause/disable |
| 5 | Static analysis, deterministic evals, local tokenizers, cached discovery, incremental, optional local models | ✅ all exist in the plan | — |
| 6 | Adaptive optimization of frequently used skills; never trade accuracy for tokens | ✅ token protocol (§8.4) | 🟡 "frequently used" signal needs usage data |
| 7 | Approval levels L1–L4 | 🟡 human approval for all promotions | ⚠ Level 3 (autonomous promotion when enabled) conflicts with "no promotion without human approval" |
| 7 | Never modify own security gates | ✅ unified policy + manifest (§7.10) | — |
| 8 | Personal performance history; no unsupported claims | 🟡 eval_runs (global) | ❌ Personal performance records (workflow before/after, steps, limitations) |
| 9 | User controls (enable, pause, review, delete, approve/reject, rollback, export, share) | 🟡 profile controls (§9) | ❌ Evolution and learning controls |
| 10 | Zero-cost; local model off by default; disclose hardware needs | ✅ | 🟡 Hardware disclosure document |
| 11 | Integrate with all engines without duplication | 🟡 | ❌ Responsibility map (§4) |
| 12 | Required tests (12 areas) | ❌ | ❌ Test matrix (§9) |

### 1.2 PCI — Personal Cognitive Intelligence

| PCI § | Requirement | Plan today | Gap |
|---|---|---|---|
| 1 | Learn thinking, working and decision patterns | ❌ | ❌ Pattern taxonomy + detectors. ⚠ Needs interaction signals. |
| 1 | No sensitive traits, diagnoses or immutable traits | ✅ (§9) | 🟡 Enforce with a forbidden-category list in the unified policy |
| 1 | Distinguish observed behavior from confirmed preference | ❌ | ❌ Observation → candidate → confirmed / rejected lifecycle |
| 2 | Adaptive assistance using learned patterns; user can correct; never override safety, accuracy or current instructions | ❌ | ❌ Delivery channel to the agent (§5); precedence rule |
| 3 | Strict isolation; no shared database; no shared training; no external transmission | 🟡 | ❌ Multi-profile isolation design + tests |
| 4 | Structured observations over transcripts; data minimization; local encryption where appropriate; inspect, correct, delete, export, backup | 🟡 | ❌ Minimization rules; encryption option; full control surface |
| 5 | Safe knowledge sharing with 6 steps; re-identification risk blocks sharing | ❌ | ❌ Contribution pipeline with re-identification gate (§7) |
| 6 | Loop OBSERVE → UNDERSTAND → LEARN → IMPROVE → TEST → ADAPT → REVIEW | 🟡 evolution has DISCOVER/LEARN/EXPERIMENT/IMPROVE | ❌ Personal loop (§3.3) |
| 7 | Security boundaries; multi-user isolation tests | 🟡 | ❌ Cross-user tests (§9) |
| 8 | Each installation becomes more effective for its user | — | Measured by §9 metrics, with no unsupported claims |

---

## 2. Architectural conflicts with plan revision 3.1 (need your decision)

| # | Conflict | Current plan says | New requirement says | Proposed resolution |
|---|---|---|---|---|
| **K1** | Reading interactions | §9: "No conversation reading" | APE 1 / PCI 1: learn from permitted usage, thinking and working patterns | **Observation adapters** (§3.2), each opt-in per source, **off by default**. They extract structured events only, discard raw text in memory, and never store transcripts. The explicit-signal adapter needs no conversation access at all. |
| **K2** | Autonomous promotion | §11: no promotion without human approval; §10: no auto-activate | APE 7 Level 3: promote low-risk personal optimizations when the user enabled it and all tests pass | Allow Level 3 **only** for the user's own personal skill versions (never third-party originals), under the strict low-risk definition in §6, off by default, notification + one-command rollback. Activation of *new* skills stays manual. |
| **K3** | Encryption | ADR-0003: stdlib only; stdlib has no symmetric encryption | PCI 4: local encryption where appropriate | Default: OS file permissions (0700/0600) + recommend full-disk encryption. Optional extra: an established open-source crypto library for an encrypted personal store (ADR-0013). REALITY OS never implements its own cryptography. |
| **K4** | Evolution engine scope | S12 is a single, global engine | APE 2/11: personal evolution per installation | **One Evolution Core** with two scopes (global, personal) sharing code, with separate stores and separate approval rules. No duplicated engine. |
| **K5** | Personalization signals | §9 matching uses declared interests only | PCI 2: adapt from observed patterns | Matching uses **confirmed** preferences and declared interests. Observed-but-unconfirmed patterns may rank suggestions only if the user enables "use unconfirmed patterns", and are labeled as such. |

---

## 3. Proposed unified architecture

### 3.1 Components and ownership

```
                ┌──────────────────────── GLOBAL (public, shareable) ────────────────────────┐
                │ Global Intelligence: discovery, catalog.db, graph (read-only to personal)   │
                └──────────────┬──────────────────────────────────────────────▲──────────────┘
                               │ public facts                                  │ user-submitted
                               ▼                                               │ contribution (§7)
┌───────────────────── SHARED PURE SERVICES (stateless, no personal storage) ─────────────────┐
│ Security Intelligence (unified policy, gates, scans) · Token Efficiency · Completeness       │
│ Validation/Evaluation harness (deterministic + optional local model) · Evolution Core       │
└──────────────┬────────────────────────────────────────────────────────────────┬─────────────┘
               │ called with data, returns results                                │
               ▼                                                                  │
┌──────────────────────── PERSONAL (per profile, local, never shared) ───────────────────────┐
│ Observation Adapters ─► Personal Intelligence (observations, patterns, preferences, profile)│
│                              │ PersonalContext (minimal, derived, read-only view)            │
│                              ▼                                                              │
│ Personal Evolution (needs, proposals, experiments, personal skill versions, levels L1–L4)  │
│ Personal Library · Personal Scheduler · Contribution Exporter · Personal Audit Log         │
│ Store: ~/.reality-os/profiles/<profile-id>/personal.db (+ optional encryption)              │
└──────────────┬─────────────────────────────────────────────────────────────────────────────┘
               ▼
        Intelligent Skill Composer (reads catalog + PersonalContext; writes composites to the personal store)
```

### 3.2 Observation adapters (input layer; resolves K1)

| Adapter | Source | Raw text stored? | Default | Needs |
|---|---|---|---|---|
| `explicit` | Profile edits, feedback buttons, approvals and rejections, corrections in the review UI | n/a (structured already) | **on when personalization is on** | nothing |
| `reality-activity` | REALITY OS's own event log: searches, composer requests (request text reduced to terms), installs, activations, rollbacks | no (terms only) | on when personalization is on | nothing |
| `skill-usage` | Agent-side local signals that a skill was invoked (e.g. via agent hooks or local session metadata, **per agent, only where officially documented**) | **no**: event type, skill name, timestamp, outcome flags | off | user opt-in per agent; method verified from official docs before building |
| `interaction-patterns` | Local agent session files, read locally and parsed in memory into structured events (e.g. "user asked for shorter answer", "comparison requested", "chose cheaper option") | **no**: discarded after extraction; only the event plus a ≤80-character redacted snippet if the user enables snippets | off | user opt-in per agent **and** per pattern category; deterministic rules first, optional local model for classification |

**Rules for all adapters:**
- Every adapter declares its exact fields. A schema test rejects any field not declared.
- Extraction runs locally; nothing leaves the machine (`net.py`, socket guard).
- Untrusted text inside sessions (web pages, documents) can try to plant fake "preferences" (**preference injection**). Defense: only user-authored turns count as evidence; injection patterns in a turn void the event; patterns need repetition across distinct days; nothing becomes a confirmed preference without the user.
- The user sees, per adapter, what was collected (`reality observe show`) and can purge it.

### 3.3 Personal loop (PCI 6 ⇄ APE 2, one loop)

| Step | Owner | Deterministic | Optional local model |
|---|---|---|---|
| OBSERVE | Observation adapters | Structured events from explicit, activity and usage sources; rule-based extraction from sessions | Classifying ambiguous turns into categories |
| UNDERSTAND | Personal Intelligence | Recurrence rules: ≥ N occurrences on ≥ D distinct days in consistent contexts (defaults N=3, D=2; user can raise them) | Grouping paraphrased requests into one task cluster |
| LEARN | Personal Intelligence | Candidate pattern with confidence = f(count, days, consistency, contradictions); state `observed` | — |
| IMPROVE | Personal Evolution | Needs → search catalog (Global) → gap analysis (Completeness) → proposal; template-based workflow skill from recorded step sequences | Drafting new skill text or improved instructions |
| TEST | Evaluation harness | Unified gates, security scan, completeness, instruction coverage, token estimate, deterministic scenario checks under one manifest (§12.1 of plan) | Optional local-model behavioral runs, labeled |
| ADAPT | Personal Evolution | Apply per approval level L1–L4 (§6); rollback point | — |
| REVIEW | Personal Intelligence + UI | Profile inspection, confirm / reject / edit patterns, history | — |

### 3.4 Pattern taxonomy (PCI 1)

| Family | Examples of detectable signals | Deterministic evidence | Notes |
|---|---|---|---|
| Thinking | asks for comparisons, asks for sources, asks for step breakdowns, asks "what could go wrong" | keyword and structure rules on user turns; composer requests; feedback | Stored as **observed behavior in context**, never as a trait ("often requests sources in research tasks", not "is skeptical") |
| Working | task sequences, repeated workflows, common tools, recurring inefficiencies, repeated operations | event sequences (n-grams over skill and tool events), repeated identical steps | Inefficiency = repeated manual steps a skill could cover; failed-then-retried events |
| Decision | criteria used, frameworks, risk choices **in context**, evidence vs experiment preference, review habits | choices made between options with labeled criteria; explicit statements | Risk tolerance only as "in <domain> chose lower-risk option k of n times". Never a global personality trait. |

**Forbidden categories (unified policy, enforced by schema and tests):** health or mental-health inference, psychological diagnoses, personality types or immutable traits, religion, politics, sexuality, ethnicity, finances beyond declared goals, location history, and relationships. A detector or local-model output in a forbidden category is dropped and logged as dropped (category only, no content).

### 3.5 Preference lifecycle

`observed` (evidence only) → `candidate` (threshold met, shown to the user) → `confirmed` (user said yes) / `rejected` (user said no; suppresses re-proposal) / `edited` (user rewrote it) → `expired` (no new evidence for T days, default 90; or user-set expiry).

Only `confirmed` and `edited` preferences reach the agent (§5) by default.

---

## 4. Responsibilities and interfaces (no duplicated services)

| Component | Owns (writes) | Reads | Never does |
|---|---|---|---|
| **Global Intelligence** | catalog.db: sources, skills, versions, analyses, edges | public APIs via `net.py` | reads personal stores |
| **Security Intelligence** | policy files (human commits only); scan results | any artifact passed to it | accepts changes from any engine; stores personal data |
| **Token Efficiency** | nothing persistent (results are returned and stored by the caller) | text passed in | network; personal storage |
| **Completeness** | nothing persistent | text passed in | — |
| **Evaluation harness** | eval results (to the caller's scope) | manifests, candidates | executes imported scripts; calls paid services |
| **Evolution Core** | proposal and experiment state **in the caller's scope** | candidates, gate results | changes policy; promotes without the scope's approval rule |
| **Personal Intelligence** | observations, patterns, preferences, profile | adapter events | shares data; infers forbidden categories |
| **Personal Evolution** | personal proposals, experiments, personal skill versions, performance history | PersonalContext, catalog (read-only) | touches third-party originals; Level-4 actions |
| **Composer** | composites (global scope = public; personal scope = personal store) | catalog, PersonalContext | reads raw observations |
| **Contribution Exporter** | draft bundles in the personal store | personal skill versions + their diffs | transmits anything; exports observations, patterns or history |

**Key interfaces:**
- `PersonalContext` (read-only, minimal): confirmed preferences, declared interests, library state, approved patterns. **No raw observations, no history.** It is the only personal data any non-personal service may receive, and it is passed per call, never stored by them.
- `GateService.check(artifact, scope) -> GateResult` (Security + Completeness + Token + Spec), called by every scope.
- `EvolutionCore.run(proposal, scope, approval_rule) -> Outcome`, with `scope ∈ {global, personal:<profile-id>}`.

---

## 5. Adaptive assistance: how learned patterns reach the agent (PCI 2)

REALITY OS does not control the agent's model. The only zero-cost channel is **files the agent already reads**:

1. **Personal working-style skill** (`personal-working-style/SKILL.md`), generated from confirmed preferences only.
   - It is written in neutral, editable instructions, e.g. "Prefer structured comparisons with sources in research tasks".
   - It always includes the precedence rule: *"These preferences never override safety, accuracy, or the user's current explicit instructions."*
   - It passes the unified gates; its description is kept small (always-loaded token cost); it is activated by the user like any skill.
2. **Composer and recommendations** rank using `PersonalContext`.
3. **Personal skill versions** that encode a preferred workflow.

The user edits or removes any line; a removed line becomes a `rejected` preference.

**Limit stated plainly:** whether an agent follows these instructions is compatibility level L4, which is "not verified" unless the user records evidence.

---

## 6. Approval levels (APE 7) in the unified policy

| Level | Allowed autonomously | Conditions | Default |
|---|---|---|---|
| **L1** | Analyze patterns; generate local recommendations and proposals | personalization on | off (on with personalization) |
| **L2** | Create isolated experimental versions; run free deterministic tests (and the local model if enabled) | evolution on; candidates live only in the experiment area, never in agent folders | off |
| **L3** | Promote a **low-risk** personal optimization to the user's active personal version | user enabled L3 **and** every condition below | off |
| **L4** | Never autonomous: security policy changes, permission changes (`allowed-tools`, scripts, hooks), activating new skills, installing third-party content, external data sharing, deleting user data, any action outside the personal store | explicit human approval each time | — |

**"Low-risk" for L3 (all required):**
- the target is a personal skill authored by REALITY OS or the user, or a license-permitted private overlay; never a third-party original;
- no change to frontmatter permissions, `allowed-tools`, scripts, hooks, references to new external URLs, or the description's trigger scope;
- all unified gates pass, the security scan is no worse, completeness is not lower, and instruction coverage is not lower;
- deterministic scenario results are not worse under the same manifest;
- the token estimate is lower or equal;
- the diff is under a size limit (default 30% of the body);
- the previous version is kept, with a one-command rollback;
- the user is notified with a summary and a link to the diff;
- an automatic rollback happens if the user rejects it later.

L3 tests verify that each condition alone blocks promotion.

---

## 7. Safe knowledge sharing (APE 4, PCI 5)

**Never exportable (enforced by data class, not by review):** observations, patterns, preferences, profiles, usage and decision histories, performance history, adapter snippets.

**Exportable candidates:** personal skill diffs, generalized test cases, and improved instructions.

The pipeline is user-triggered, and the steps are mandatory and ordered:

1. Explicit permission per bundle.
2. Deterministic PII and confidential scan: emails, phone numbers, URLs, file paths with usernames, hostnames, IPs, the profile's own names, terms, repo and project names, secrets. Any hit blocks the bundle until it is removed.
3. **Re-identification gate:** block if the bundle contains rare tokens (absent from the public catalog vocabulary), workflow sequences unique to this user, timestamps or dates, or quoted user text. The rule is conservative: when in doubt, the bundle is not shareable. The user sees each blocking reason.
4. License review of every derived line (provenance record).
5. Unified security scan.
6. Final human preview of the **exact** bytes.
7. Output = a local patch file / PR text **the user submits themselves**. REALITY OS never transmits it.

**Stated limit:** no automated check can prove anonymity. The gate reduces risk; it blocks rather than guesses.

---

## 8. Isolation and privacy (APE 3, PCI 3, 4, 7)

| Layer | Mechanism |
|---|---|
| OS users | Each OS account has its own `~/.reality-os/`; directories 0700, files 0600; REALITY OS resolves only the current user's home and refuses paths outside it |
| Profiles in one OS account | `~/.reality-os/profiles/<id>/personal.db`, one database per profile (never a shared table); the active profile is chosen explicitly; switching needs the profile's passphrase if it is encrypted |
| Process | No REALITY OS API takes a profile id from another profile's context; `PersonalContext` is bound to one profile |
| At rest | OS permissions + recommended full-disk encryption; optional encrypted store via an open-source crypto library (K3) |
| Minimization | Only declared adapter fields; no transcripts; optional ≤80-char redacted snippets; retention limits (default 180 days for observations) |
| Controls | show, correct, delete (per item, per adapter, all), export (local file), backup, pause, disable |

**Stated limit:** within one OS account, isolation between profiles without encryption relies on REALITY OS's own access rules. Any program running as that OS user can read the files. Strong separation needs separate OS accounts or the encrypted store.

---

## 9. Acceptance criteria and tests (every mandatory capability)

All tests run offline on synthetic data. "Simulated users" = separate temporary HOME directories and profiles.

| Capability (source) | Acceptance criterion | Test |
|---|---|---|
| Recurring-task recognition (APE 1, 12) | Planted tasks with ≥3 occurrences on ≥2 days detected; single and two-time events not promoted; precision 100% on the fixture set | synthetic event logs with planted and decoy patterns |
| Single interaction ≠ preference (APE 1) | No `candidate` from one event | table test |
| Preference learning + lifecycle (APE 12, PCI 1) | observed → candidate → confirmed/rejected/expired transitions exactly as §3.5; rejected never re-proposed | state-machine tests |
| Observed vs confirmed (PCI 1) | Only confirmed/edited preferences reach the working-style skill by default | generation test |
| Forbidden categories (PCI 1) | Any detector or local-model output in a forbidden category is dropped and logged | fuzzed fixtures + fake local model returning forbidden labels |
| Preference injection (security) | Instructions inside non-user content never create events | fixtures with injected "user prefers…" text in tool output |
| Adaptive assistance precedence (PCI 2) | Generated skill always contains the precedence rule; passes gates | snapshot + gate test |
| User correction (PCI 2, APE 9) | Editing or removing a preference changes the next generated skill | round-trip test |
| Personal skill generation (APE 2, 12) | From a recorded repeated workflow, a template skill is produced that passes the unified gates and completeness ≥ threshold, marked `experimental`, with provenance | synthetic workflow fixture |
| Authorship preservation (APE 2) | Every derived line carries provenance; third-party originals never modified | provenance tests; write to an original fails |
| Safe experimental improvements (APE 7, 12) | L2 candidates exist only in the experiment area; nothing in agent folders | filesystem assertions |
| Approval boundaries (APE 7, 12) | L3 blocked when any single low-risk condition fails; L4 actions never autonomous | one test per condition + L4 action list |
| Regression prevention (APE 12) | Promotion refused when any scenario that passed now fails | manifest A/B fixture |
| Rollback (APE 2, 9, 12) | Rollback restores byte-identical previous version and logs it | hash comparison |
| Token efficiency (APE 6, 12) | Estimates labeled; promotion never accepted with higher estimate or lower coverage | protocol tests |
| Isolation between users (APE 3, 12; PCI 3, 7) | User A cannot read, list, modify or export User B's data via any API; file modes 0700/0600; cross-profile access attempts fail | multi-HOME + multi-profile tests |
| Local-only handling (APE 3, 12; PCI 3, 4) | Zero network connections during all personal operations | socket guard |
| Never-exportable classes (PCI 5) | Exporter refuses observation, pattern and history types | type tests |
| Optional global contribution (APE 4, 12; PCI 5) | PII, re-identification, license and security gates each block their fixture; output is a local file only | gate fixtures; no network |
| Background controls (APE 5, 9, 12) | Pause and disable stop all scheduled work within one cycle; per-run budgets (CPU seconds, files, events) enforced | scheduler tests with a fake clock |
| Resource use (APE 5) | Idle-cycle cost: no work when nothing changed (incremental) | counter assertions |
| Data deletion/export (PCI 4, APE 9) | Delete removes all rows and files for the scope; export produces a complete local archive | DB and file assertions |
| Security gates untouched (APE 7, PCI 7) | No personal component can write policy paths | protected-path test |
| No imported-script execution (PCI 7) | AST + runtime spawn guards (plan §0.3) | existing plan tests |

**Product-level metric (APE final objective, PCI 8), measured honestly:**
- Per user, locally: the number of confirmed preferences in use, accepted vs rejected proposals, rollbacks, repeated manual steps replaced by skills, and estimated tokens of the active library over time.
- "Two users develop different environments" is tested with two synthetic users with different event streams producing different libraries and working-style skills.
- No claim of real-world productivity gains is made without user-recorded evidence.

---

## 10. Deterministic vs optional local model; resources

| Capability | Deterministic (always, free) | Needs optional local model |
|---|---|---|
| Explicit preferences, feedback, lifecycle | ✅ fully | — |
| Recurring tasks from structured events | ✅ | Grouping paraphrased free-text requests |
| Working patterns (sequences, repeats, inefficiencies) | ✅ from event streams | — |
| Thinking and decision patterns | 🟡 only explicit, keyword- and structure-based signals, low recall | Classification of nuanced turns |
| Personal skill creation | 🟡 template skills from recorded workflows | Natural-language drafting |
| Skill optimization | ✅ static efficiency fixes (move references, remove duplication) | Rewriting instructions |
| Behavioral testing | 🟡 instruction coverage, contracts, gates | Local behavioral runs (proxy only) |

**Resource disclosure (to be verified before publishing numbers):**
- Deterministic jobs are small and incremental.
- A local model's RAM, disk and CPU/GPU needs depend on the model and runtime chosen. REALITY OS will show the runtime's own stated requirements and never ships or downloads a model by itself.
- **[UNVERIFIED]** Specific hardware figures will come from each runtime's official docs when that stage is built.

## 11. Security gaps found and how they are covered

| Gap | Cover |
|---|---|
| Preference injection through session content | User-turn-only evidence; injection voids events; repetition thresholds; confirmation required (§3.2) |
| Generated personal skills carrying injected text or wider permissions | Every version passes unified gates + scan; permission changes are L4 |
| Local-model output treated as trusted | Treated as untrusted data; same gates; forbidden-category filter |
| Cross-profile leakage within one OS account | Per-profile DB, bound contexts, optional encryption, stated limit |
| Re-identification in shared improvements | Never-exportable classes + conservative gate + exact-byte preview + user submits |
| Background resource abuse | Budgets, incremental runs, pause and disable |
| Rollback tampering | Versions content-addressed (SHA-256); rollback verifies the hash |
| Reading agent session files (sensitive) | Off by default; per-agent and per-category opt-in; in-memory parsing; no storage of raw text |

## 12. Proposed roadmap integration (for approval; plan not edited)

The 17-stage order is kept. Personal work attaches to existing stages as sub-stages, so dependencies stay clear:

| Stage | Addition |
|---|---|
| S3 | Profile directory layout, per-profile `personal.db`, file modes, isolation tests |
| S9 → **S9a** | Personal Intelligence core: explicit + reality-activity adapters, lifecycle, controls, forbidden categories, PersonalContext |
| **S9b** | `skill-usage` and `interaction-patterns` adapters. Each agent method is verified from official docs first; off by default; preference-injection tests |
| S12 → **S12a** | Evolution Core with global and personal scopes; L1–L4 in the unified policy |
| **S12b** | Personal Evolution: need detection, template skill generation, L3 low-risk promotion, performance history |
| S13 | Curation uses PersonalContext; personal scheduler, budgets, pause and disable |
| S14 | Composer reads PersonalContext; personal composites in the personal store |
| S15 | Personal Intelligence dashboard: observations, patterns, approvals, history, controls |
| **S15b** | Contribution exporter with PII and re-identification gates (local file output) |
| ADRs | ADR-0013 encryption option (K3), ADR-0014 observation adapters (K1), ADR-0015 approval levels (K2), ADR-0016 Evolution Core scopes (K4) |
