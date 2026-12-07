# REALITY OS — Proposed Revision 4 Architecture Plan

> **PROPOSAL ONLY. Not approved. It does not replace `v2-review-and-plan.md` (revision 3.1), which stays the authoritative plan until the owner approves this document. It authorizes no implementation.**
>
> **Update 2026-11-23:** the owner decided all eleven open conflicts CU-1…CU-11 (recorded in §2.3). The document as a whole is still a proposal awaiting approval.

Prepared: 2026-11-23, from sources read on the My Passport drive:
- **Requirements:** `docs/requirements/01…06` (verbatim; SHA-256 values in `docs/requirements/INDEX.md`).
- **Decisions:** `FINAL-ARCHITECTURAL-DECISIONS.md` (SHA-256 `bcce057d…`).
- **Plan:** `v2-review-and-plan.md` (`875e2ebf…`).
- **Reviews and facts:** `s0-baseline.md`, `personal-intelligence-proposal.md`, `personal-intelligence-review.md`.

---

## 0. Status labels and precedence

### 0.1 Labels

| Label | Meaning |
|---|---|
| **REQ** | Original requirement text (IDs in §22) |
| **OWNER DECISION** | Decided by the owner in writing (recorded in FINAL-ARCHITECTURAL-DECISIONS.md §0) |
| **PRESENTED FORM** | Mechanism proposed and recorded, not confirmed item by item |
| **V4-PROPOSED** | New in this proposal; needs approval |
| **OPEN** | Needs an owner decision (listed in §2.2) |
| **UNVERIFIED** | A fact not yet confirmed from an official source |

### 0.2 Precedence rule (V4-PROPOSED)
- When a later owner decision explicitly changes an earlier requirement, the later decision applies. The original requirement is still listed in §22, marked **"modified by <decision>"**. Nothing is removed silently.
- When two requirements conflict and no owner decision resolves it, the conflict is listed as **OPEN** in §2.2, and nothing is assumed.

### 0.3 Requirement IDs (used throughout)

| Prefix | Source document |
|---|---|
| **BR-n** | Original brief `01-project-reality-os.txt`, sections 1–12 |
| **GN-x** | Global Skills Intelligence Network `02-…`, sections A–H |
| **MP-n** | Master Prompt v2 `03-…`, PART 1–18; **MP-FV** = its FINAL VISION |
| **ZC-n** | Zero-Cost requirement `04-…`, items 1–8. Topic groups: **ZC-TOK** (token efficiency), **ZC-BEH** (behavioral evaluation), **ZC-DIS** (discovery), **ZC-STO** (storage), **ZC-IMP** (continuous improvement), **ZC-DOC** (document optional charges) |
| **AP-n** | Autonomous Personal Evolution `05-…`, sections 1–12; **AP-FO** = its FINAL OBJECTIVE |
| **PC-n** | Personal Cognitive Intelligence `06-…`, sections 1–8 |

---

## 1. Decision register

| ID | Subject | Status | Reference |
|---|---|---|---|
| D-ZC | Strict zero-cost policy | OWNER DECISION | ZC-1…8, plan rev3 §0 |
| D-C1…C4 | Trusted tools vs untrusted scripts; tokenizer libraries + fallback; central network policy + bypass tests; four compatibility levels | OWNER DECISION | plan rev3.1 |
| D-PY | Minimum Python 3.10 | OWNER DECISION | ADR-0003 amended |
| D-AG | Antigravity CLI added; Gemini CLI kept as legacy | OWNER DECISION | s0-baseline §5.3, §5.5 |
| K1–K5 | Observation via hooks; L3 limited to T1–T3; optional encryption; Evolution Core scopes; confirmed preferences only | OWNER DECISION (accepted); mechanisms PRESENTED FORM | FINAL §1 |
| K6 | Privacy boundary (verbatim owner text) | OWNER DECISION | FINAL §0, §1 K6 |
| K6-PG | P/G classes + de-personalization gate | PRESENTED FORM | FINAL §1 K6 |
| K7 | Attribution, de-duplication, overlap tests | OWNER DECISION; mechanism (`cursor_version`, key) PRESENTED FORM | FINAL §1 K7 |
| R-a…R-d | Refinements (incl. unknown-source events diagnostic-only; R-c no-leak test) | OWNER DECISION | FINAL §0 |
| P1–P9 | L3 promotion conditions | Required by owner; detailed conditions PRESENTED FORM | FINAL §2 |
| OLL | Ollama off until verified; all network via `net.py` | OWNER DECISION | FINAL §4 |
| S0-16 | Integrate the 16 S0 corrections | OWNER DECISION to integrate; integration = this document (V4-PROPOSED) | FINAL §3 |
| CU-1…CU-11 | Resolutions of the eleven conflicts in §2.2 | **OWNER DECISION (2026-11-23)** | §2.3 |
| V4-1…V4-n | Changes introduced by this proposal | V4-PROPOSED | §21 |

---

## 2. Conflicts

### 2.1 Resolved

| # | Conflict | Resolution | Status |
|---|---|---|---|
| CR-1 | Paid behavioral evaluation, `count_tokens`, cost tracking (MP-5, MP-15, rev2) vs ZC | Removed; deterministic + optional local model; estimates only | OWNER DECISION (D-ZC) |
| CR-2 | GitHub webhooks "where appropriate" (MP-2) vs ZC (hosted server needed) | Not appropriate under zero cost; local polling or optional free Actions on public repos | OWNER DECISION (D-ZC); recorded, not silent |
| CR-3 | Rev3.1 §9 "no conversation reading" vs AP-1 / PC-1 learning from usage | Observation only via documented hook payloads (K1); transcripts never read | OWNER DECISION (K1) |
| CR-4 | Rev3.1 §11 "promotion needs human approval" vs AP-7 Level 3 | L3 only T1–T3 under P1–P9, opt-in; everything else L2 + approval | OWNER DECISION (K2) |
| CR-5 | Two evolution engines (MP-7 global, AP-2 personal) | One Evolution Core with scopes | OWNER DECISION (K4) |
| CR-6 | Working-style skill (proposal §5, review §4.6 option a) vs PC-3 "no transmission of cognitive profiles" | Removed; K6 boundary; P/G classes | OWNER DECISION (K6) + PRESENTED FORM (P/G) |
| CR-7 | One Claude hook firing in Cursor (double counting) | Payload-based attribution + de-dup key + unknown = diagnostic only | OWNER DECISION (K7, R-b) |
| CR-8 | Gemini CLI replaced for free users | Antigravity added; Gemini legacy | OWNER DECISION (D-AG) |
| CR-9 | Rev3.1 single `personal.db` vs per-profile isolation (PC-3, AP-3) | `~/.reality-os/profiles/<id>/` layout (review §3.2) | V4-PROPOSED (follows K3/K5 safeguards) |
| CR-10 | Rev3.1 stale texts: §0.2 [UNVERIFIED], §1/§14 Python 3.9, §16 "for approval", §0.3 before §0.2, §15 L3 "model-free" wording | Updated in this document (§10, §8.4, §17) | V4-PROPOSED |
| CR-11 | Review §6.4 cites "Plan R1–R10", which no longer exist in rev3.1 | Replaced by the traceability matrix (§22) | V4-PROPOSED |
| CR-12 | "17 gate codes" in rev3.1 §2 and the handover report (incorrect) | Actual validator: **37 finding codes in 16 families**, counted from `tools/validate.py` (§4) | V4-PROPOSED (correction of a documentation error) |

### 2.2 Formerly unresolved — all decided by the owner on 2026-11-23 (decisions in §2.3; table kept as history)

| # | Conflict | Requirement(s) | Options | Recommendation |
|---|---|---|---|---|
| **CU-1** | **GitHub Copilot is required but was dropped** from rev2/rev3 without a decision | BR-5, MP-13 | (a) Restore Copilot as a supported agent, with a docs-only verification of its skills paths, frontmatter and hooks (free); (b) explicitly remove it by owner decision | (a); its profile is UNVERIFIED until checked |
| **CU-2** | **"Isolated execution where required"** (GN-E, MP-4 item 5) vs rev3.1 "sandbox out of scope v2" | GN-E, MP-4 | (a) Keep "never execute" for v2, and record the isolated-execution capability as **not provided** (stricter on safety, but the capability is missing); (b) plan an optional, user-installed local container runtime (free software, but heavy) as a later subphase; (c) other | (a) for v2 + (b) as a P3 research item. Needs your decision; not assumed. |
| **CU-3** | **Adaptive assistance (PC-2)** vs the K6 boundary (no personal patterns in agent contexts) | PC-2, PC-3, K6 | Under K6, PC-2 applies **only to REALITY OS's own local outputs** (recommendations, composer workflow structure, verbosity of REALITY OS reports, local model). Cloud agents do not receive learned patterns. | Confirm this reduced scope explicitly |
| **CU-4** | **New personal skills (AP-2)** vs K6 | AP-2, K6 | P-skills are local only (REALITY OS composer and local model); agent activation only as G after the de-personalization gate (PRESENTED FORM) | Confirm |
| **CU-5** | **"Use real compatible agents for behavioral evaluations"** (MP-15) and "Real agent behavioral testing" (MP-16 P0) vs zero cost | MP-15, MP-16, ZC-5 | Under D-ZC: REALITY OS runs none; the user may import their own agent results as `user-reported` L4 evidence | Confirm wording "modified by D-ZC" |
| **CU-6** | **Actual token usage and number of tool calls** in comparative reports (MP-5, MP-12) | MP-5, MP-12, ZC-TOK | Only local-model runs can report actual usage and tool calls, labeled for that local model. Vendor-agent actual usage is unavailable at zero cost. | Confirm |
| **CU-7** | **Accuracy and practical usefulness** scores (BR-6, MP-3, MP-10) cannot be measured deterministically | BR-6, MP-10 | Reported as `null` + low confidence unless a human review or labeled local-model proxy exists | Confirm |
| **CU-8** | **Open-source community deliverables** (BR-7, BR-8, BR-9, MP-16 P3) have no stage in rev3.1 | BR-7/8/9, BR-10 phases 6, 8, 9 | Add subphases **S15c** (docs, branding, community files) and **S16b** (release automation, first release) | Approve the new subphases |
| **CU-9** | **15 skills (BR-4, BR-10 phase 4)**: only 1 exists; rev3.1 says "after S5" without a stage | BR-4, BR-12 item 5 | Add the explicit track **SK** (after S5, in batches) | Approve |
| **CU-10** | **"Optional telemetry"** (MP-14) | MP-14 | Rev3.1 has no telemetry, which is stricter. Telemetry would be allowed only opt-in, local-file-only. | Confirm "none in v2" |
| **CU-11** | **"17 original quality gates"** (owner's last request) vs the actual 37 codes | — | The number 17 came from a documentation error (CR-12). §4 lists all 37 codes. | Confirm §4 is the reference set |

### 2.3 Owner decisions on CU-1…CU-11 (2026-11-23)

All eleven were decided in the session, each choosing the recommended option.

| # | Owner decision | Effect on requirements |
|---|---|---|
| **CU-1** | **Restore GitHub Copilot** as a supported agent. Its profile (skills paths, frontmatter, hooks) is read from official docs in S0b, and stays UNVERIFIED until then. | BR-5, MP-13 covered; Copilot hook adapter only after S0b confirms hooks |
| **CU-2** | **No execution of imported scripts in v2.** The isolated-execution capability is recorded as **not provided**. A **P3 research item** looks for an optional, free, user-installed local container runtime. | GN-E / MP-4 item 5: capability not provided in v2 (C*, stated in §20) |
| **CU-3** | **Adaptive assistance (PC-2) is local only**, inside REALITY OS: recommendations, composer workflow structure, REALITY OS reports, local model. The K6 boundary stays absolute. | PC-2 covered as modified by K6 (C*) |
| **CU-4** | **Personal skills are class P** (local only). They are activated into an agent only as class G, after passing the de-personalization gate, by manual user activation. | AP-2 covered as modified by K6 (C*) |
| **CU-5** | **REALITY OS runs no agent.** The user may record results from their own agents as **user-reported L4 evidence**, labeled and never presented as automated tests. | MP-15, MP-16 P0 covered as modified by D-ZC (C*) |
| **CU-6** | **Actual usage and tool-call counts come only from the optional local model**, labeled with its name. Vendor-agent figures stay estimates; otherwise "unavailable". | MP-5, MP-12 covered as modified by D-ZC (C*) |
| **CU-7** | **Accuracy and practical usefulness are `null` with low confidence**, unless a human review or a labeled local-model proxy exists. No invented numbers. | BR-6, MP-3, MP-10 covered as modified (C*) |
| **CU-8** | **Add subphases S15c** (documentation, branding, community files) **and S16b** (versioning, release automation, first public release). | BR-7, BR-8, BR-9, BR-10 phases 6/8/9 scheduled |
| **CU-9** | **Add the skills track SK after S5**, in batches. Each skill passes all 37 codes, instruction coverage and a token estimate. | BR-4, BR-12 item 5 scheduled |
| **CU-10** | **No telemetry in v2.** Any future telemetry needs a new owner decision. | MP-14 covered (stricter) |
| **CU-11** | **The 37 validator codes (16 families, §4) are the reference set.** The "17" figure is corrected in the plan and the handover report when rev 4 is applied. | BR-6, GN-H; CR-12 confirmed |

---

## 3. Unified architecture

### 3.1 Components (one package `reality/`, standard library only; optional extras local and free)

| Component | Responsibility | Requirement IDs |
|---|---|---|
| `net.py` | The only HTTP gateway: allowlist, paid-AI deny list, redirect and proxy rules | ZC-1…8, D-C3, OLL, MP-14 |
| `discovery/` | GitHub (today) + incremental, cache, monitoring; free registries later | GN-A, MP-2, MP-11, ZC-DIS |
| `analysis/` | functional, license, completeness, tokens, dependencies | GN-B, MP-3, MP-5, MP-6 |
| `security/` | unified policy (`policy.py`, `gates.py`, `POLICY_MANIFEST`), scan, deps | GN-E, MP-4, MP-7, AP-7, PC-7 |
| `store/` | `catalog.db` (public) + per-profile `personal.db` (private) | MP-13, ZC-STO, AP-3, PC-3 |
| `graph/`, `scoring/`, `compose/` | relationships, independent dimensions, composites | GN-C, GN-D, MP-3, MP-9, MP-10 |
| `evals/` | deterministic framework + optional local-model adapter | MP-15, ZC-BEH |
| `evolution/` | Evolution Core, scopes global/personal | MP-7, AP-2, K4 |
| `personal/` | adapters, intelligence, preferences, library, admission, activation, exporter | MP-8, AP-1…12, PC-1…8 |
| `monitor/` | scheduler with scopes and budgets | MP-11, AP-5 |
| `ui/` | static public site + local dashboard on 127.0.0.1 | GN-G, MP-12 |
| `tools/validate.py` | gate for REALITY OS's own skills (imports `security.policy`) | BR-6, GN-H |

### 3.2 Trust boundaries (D-C1, unchanged from rev3.1 §0.3)
- **Trusted, may run:** project code, tests, tools, CI.
- **Untrusted, never executed:** all imported content.
- **Enforcement:** an AST test (no spawn or dynamic-code APIs in `reality/`), a runtime spawn guard, and files written without the executable bit.

### 3.3 Zero-cost policy
- Rev3.1 §0, §0.1, §0.3 and §12.4 are carried over unchanged.
- §0.2 is replaced by §10.3 of this document, with the S0 corrections applied.

---

## 4. Quality gates — all 37 current validator codes (BR-6, GN-H)

Source: `tools/validate.py` (commit `b0fec07`), counted on 2026-11-23. Errors block; warnings block in `--strict`.

| Family | Codes | What is checked | Level | BR-6 item covered |
|---|---|---|---|---|
| FM | FM001 | frontmatter parse | error | valid metadata |
| FD | FD001 | unknown frontmatter field | error | valid metadata |
| NM | NM001, NM002 | name rules; name = directory | error | naming conventions |
| DS | DS001, DS002, DS003 | description present/length; "Use when"; too short | error, error, warning | metadata, clarity |
| LC | LC001 | license present | error | (license) |
| CP | CP001 | compatibility length | error | valid metadata |
| MD | MD001–MD005 | metadata map; category; semver; risk; framework version | error | valid metadata |
| SC | SC001 | required sections | error | edge cases, failure handling, safety, examples |
| LN | LN001, LN002 | < 500 lines; body token estimate | error, warning | (size) |
| CL | CL001 | vague phrases | warning | instruction clarity (heuristic) |
| LK | LK001, LK002, LK003 | broken link; outside skill; too deep | error | broken links, missing references |
| FW | FW001, FW002 | protocol copy drift; protocol linked | error | (framework) |
| EV | EV001–EV006 | evals present, size, case schema, unique ids, adversarial/safety, high-risk safety | error | evaluation test cases, regression |
| SE | SE001–SE005 | secrets; injection phrases; hidden unicode; dangerous scripts; non-stdlib imports | error | security, prompt injection |
| ST | ST001, ST002 | unexpected root entries; SKILL.md present | warning, error | structure |
| OV | OV001 | description overlap between skills | warning | duplicate or overlapping skills |

**BR-6 items not covered by the validator:**
- "Skill execution reliability" — partial: REALITY OS's own scripts are unit-tested; agent behavior is not verifiable at zero cost (CU-5).
- The scoring dimensions — §9.

**All 37 codes stay mandatory in v4** (V4-PROPOSED: S1 moves their patterns into the unified policy with no behavior change; the 42 validator tests stay green).

---

## 5. Security architecture (GN-E, MP-4, AP-7, PC-7)

Carried over from rev3.1 §7 (items 1–10): one rule catalog; finding statuses confirmed/potential/suspicion with evidence; context downgrade; risk classes; dependency inventory (+ optional OSV, off, CR S0-7); never execute; human approval per version; self-protection; regression corpus; hash-checked unified policy.

**Additions (V4-PROPOSED, from approved decisions):**
- L1–L4, P1–P9 and the forbidden categories become part of the unified policy (K2, PC-1).
- The K6 boundary is enforced in the policy and in type checks (P objects never reach activation or export paths).
- Hook installation is a Level-4 action (K1).

**CU-2 (isolated execution): OWNER DECISION 2026-11-23.** v2 provides "never execute"; the GN-E / MP-4 isolated-execution capability is **not provided**. A P3 research item looks for an optional, free, user-installed local container runtime.

---

## 6. Token efficiency (MP-5, ZC-TOK, AP-6)

Carried over from rev3.1 §8, with these changes:
- **Kinds:** `local-tokenizer` (established libraries, local files only) and `static` fallback. Both are always labeled "estimate". Local-model usage is labeled `local-model:<id>`.
- **S0-9:** licenses confirmed (`tokenizers` Apache-2.0, `tiktoken` MIT).
- **S0-10:** `tiktoken.get_encoding()` is never called.
- **S0-8:** prefer user-provided tokenizer files.
- **MP-5 coverage:**
  - instruction / context / output efficiency: static analysis (rev3.1 §8.3);
  - tool efficiency: static detection of instructions that request repeated searches or reads; measured tool calls only with a local model (CU-6).
- **Comparative report fields (MP-5):** original/optimized footprint, % reduction (estimated), tool calls (local model only, else "unavailable"), behavioral accuracy (deterministic checks + local model if enabled), completeness, regression results.

## 7. Completeness engine (MP-6, AP-6)

Ten elements, exactly as listed in MP-6: clear objectives, defined inputs, operational instructions, expected outputs, error handling, edge cases, safety boundaries, examples, validation procedures, appropriate references.

- Each element gets a status and a specific gap message.
- "A valid SKILL.md alone is never complete" is a test.
- The completeness engine also feeds the P6 check and admission gate 5.

---

## 8. Evaluation and compatibility

### 8.1 Deterministic behavioral framework (ZC-BEH, MP-15)
Carried over from rev3.1 §12.1–12.2: identical scenario manifests (hash-locked); instruction coverage; contradiction check; script tests for REALITY OS's own scripts; output contracts.

### 8.2 Optional local model (ZC-BEH, OLL)
Carried over from rev3.1 §12.3, with these conditions:
- localhost only, off by default;
- Ollama not recommended until verified;
- results labeled and never counted toward vendor L3/L4.

### 8.3 Network bypass detection (D-C3)
Carried over from rev3.1 §12.4.

### 8.4 Agent compatibility levels (D-C4; BR-5, MP-13)

Four levels per **skill × agent**, and L2 also **per path** (S0-12).

| Agent | Profile status | Source |
|---|---|---|
| Claude Code | documented | s0-baseline §5.1 |
| OpenAI Codex | documented | §5.2 |
| Cursor | documented | §5.4 |
| Antigravity CLI | documented; `references/`/`assets/` support UNVERIFIED (S0-1b); one-level skill folders (S0-1a) | §5.5 |
| Gemini CLI (legacy) | documented | §5.3 |
| **GitHub Copilot** | **Supported (CU-1 OWNER DECISION); profile UNVERIFIED until S0b** | to be read from official docs (S0b) |
| Other compatible platforms (BR-5, MP-13) | through the open Agent Skills format; no per-agent profile | — |

- **L3** manual methods (S0-11): Claude `/skills`, Codex `/skills`, Gemini `/skills list` / `gemini skills list`, Cursor Customize → Skills, Antigravity `/skills`. None is claimed to be model-free.
- **L3/L4** default to `not verified`; user-reported evidence is labeled.

---

## 9. Scoring and trust framework (BR-6, MP-3, MP-10)

**Eleven independent dimensions** (union of BR-6 and MP-10; nothing merged silently).

| Dimension | Source | Measurable deterministically? |
|---|---|---|
| Security | MP-10 | yes (scan) |
| Safety | BR-6 | partly (safety section + safety evals) |
| Practical usefulness | BR-6, MP-10 | **no** → `null` unless human review / labeled local-model proxy (CU-7) |
| Accuracy | BR-6, MP-10 | **no** → as above (CU-7) |
| Clarity | BR-6 | heuristic (CL001, structure) |
| Completeness | MP-10 | yes (§7) |
| Token efficiency | MP-10 | yes (estimates) |
| Compatibility | MP-10 | L1/L2 yes; L3/L4 user-reported |
| Maintainability | BR-6, MP-10 | partly (maintenance status, structure) |
| Reproducibility | BR-6, MP-10 | partly (manifests, deterministic checks) |
| Personal relevance | MP-10 | yes, locally (explainable matching) |

- Each dimension has a value or `null`, a confidence (low / medium / high) and its evidence. Confidence is separate from the score.
- Stars and downloads never affect trust or admission (MP-10; test).

---

## 10. Discovery, monitoring and external services

### 10.1 Discovery (GN-A, MP-2, ZC-DIS)
- GitHub via the official REST API.
- Incremental: SHA blob cache + ETags.
- Monitoring, new-skill detection, version and change tracking, duplicate detection, attribution, license and compatibility identification.
- Free registries later (S16), only through official free APIs.
- Not claimed: discovery of every skill on the internet (MP-2).

### 10.2 S0 corrections applied
- **S0-2:** limits confirmed — 60/h unauthenticated; 5,000/h with a token; search 10/min unauthenticated, 30/min authenticated.
- **S0-3:** a 304 is free **only when authenticated**. Unauthenticated, ETags save bandwidth, not quota.
- **S0-4:** raw downloads are budgeted per run, with back-off on 429.

### 10.3 Optional external services (replaces rev3.1 §0.2; ZC-DOC)

| Service | Fact status | Default |
|---|---|---|
| GitHub REST API (unauthenticated / token) | confirmed (S0-2) | on / off |
| GitHub Actions | free on public repos with standard runners; private: blocked, not billed, without a payment method (S0-5) | CI only |
| GitHub Pages | free terms UNVERIFIED (S0-6) | off |
| OSV.dev | no limits currently; key, cost, terms and data license UNVERIFIED (S0-7) | off |
| Hugging Face downloads | free download not explicitly stated (S0-8) | off; prefer user-provided files |
| Tokenizer libraries | licenses confirmed (S0-9) | not installed |
| Local model runtime (e.g. Ollama) | network and telemetry behavior UNVERIFIED (OLL) | off |

---

## 11. Data model

- **`catalog.db`:** as rev3.1 §6.
- **Personal storage (V4-PROPOSED, replaces rev3.1's single `personal.db`):** `~/.reality-os/profiles/<id>/` containing `personal.db`, `spool/`, `library/`, `versions/`, `exports/`; directory 0700, files 0600 (review §3.2). Tables:

| Table | Content | Source |
|---|---|---|
| `settings` | personalization, evolution, L3, adapters, schedules, budgets, optional services (all off by default); stricter-than-floor overrides | MP-11, AP-5, AP-9 |
| `interests` | primary, secondary, goals, domains, preferred categories, desired capabilities; optional expiry | MP-8 |
| `feedback` | useful / not useful / rejected / reviewed recommendations | MP-8 |
| `observations` | structured events from adapters (declared fields only) | AP-1, PC-1, K1 |
| `patterns` | candidate/confirmed/rejected/edited/expired, scope, support, days, consistency | PC-1, K5 |
| `preferences` | explicit / confirmed | PC-1, K5 |
| `library` | **all 13 MP-8 fields**: name, description, original source, author, license, version, security assessment, quality assessment, token-efficiency assessment, personal relevance, installation date, last verification date, update availability; + state (inactive/active/disabled/removed), class (P/G) | MP-8, K6 |
| `personal_skill_versions` | sha256, parent, origin, level, created_at | AP-2, P9 |
| `proposals`, `experiments` | personal scope of the Evolution Core | AP-2, K4 |
| `performance_history` | the 7 AP-8 items: original workflow, improved workflow, functional test results, estimated token footprint, execution steps, limitations, regression results | AP-8 |
| `personal_events` | append-only audit | MP-14, AP-9 |

Never stored: prompt text, transcripts, file contents, tool inputs/outputs, emails, paths, forbidden categories (review §4.1).

---

## 12. Personal Intelligence (MP-8, AP-1, AP-3, AP-4, PC-1…PC-8)

| Topic | Content | Status |
|---|---|---|
| Learning means | Structured observation + rule-based patterns + optional local model; **no model training** (proposal §0) | PRESENTED FORM |
| Adapters | `explicit`, `reality-activity`, `hook:<agent>` (Claude Code, Codex, Cursor, Antigravity, Gemini legacy; **Copilot added per CU-1, adapter only after S0b confirms its hooks**); no transcripts | K1 + CU-1 OWNER DECISION; details PRESENTED FORM |
| Consent | Level-4 per agent and scope; backup; `--manual`; revoke (review §1.4) | PRESENTED FORM |
| Attribution | payload-based; `cursor_version`; de-dup key; unknown = diagnostic only | K7 + R-b OWNER DECISION; mechanism PRESENTED FORM |
| Taxonomy | thinking / working / decision patterns, scoped to context, never traits | PRESENTED FORM |
| Forbidden categories | health, diagnoses, personality/immutable traits, religion, politics, sexuality, ethnicity, finances beyond declared goals, location history, relationships | PRESENTED FORM (implements PC-1, MP-8) |
| Lifecycle + thresholds | observed → candidate → confirmed/rejected/edited → expired; ≥3 events on ≥2 days, consistency ≥0.6 for a candidate; 180-day rejection suppression | K5 OWNER DECISION; numbers PRESENTED FORM |
| Isolation | threat model T1–T7; `ProfileHandle`; per-profile DB; stated limits (shared OS account and shared agent config) | PRESENTED FORM |
| Encryption | optional AES-GCM (`cryptography`), scrypt-wrapped key, crypto-shredding | K3 OWNER DECISION |
| Governance | inventory, retention, correction, export, backup, delete (review §4) | PRESENTED FORM |
| **K6 boundary** | Personal data never enters agent contexts or providers; consent cannot override; working-style skill removed | OWNER DECISION |
| P/G + gate | P local only; G manual activation after the de-personalization gate | PRESENTED FORM |
| Adaptive assistance (PC-2) | Applies only to REALITY OS local outputs (CU-3) | OWNER DECISION (CU-3) |
| Matching (MP-8) | BM25 + concept map + category + capability coverage − redundancy; optional local embeddings; explainable; not "generic keyword matching" alone | rev3.1 §9 |
| Contribution (AP-4, PC-5) | never-exportable classes; PII + re-identification gate; license; security; exact-byte preview; local file only, submitted by the user | PRESENTED FORM |

## 13. Evolution (MP-7, AP-2, AP-5, AP-6, AP-7, PC-6)

- **Evolution Core (K4):** global and personal scopes. Loops: DISCOVER → LEARN → EXPERIMENT → IMPROVE (MP-7) and OBSERVE → … → REVIEW (PC-6), as one loop (proposal §3.3).
- **Evolution Proposal fields:** all 10 MP-7 fields — target, source, version, improvements, explanation, licensing, security implications, expected token savings, quality improvements, behavioral evaluation results.
- **Approval levels L1–L4 (AP-7):** as FINAL §2.3. **P1–P9:** as FINAL §2, with each condition's enforcement and rejection test (PRESENTED FORM).
- **Prohibitions:** FINAL §2.2. The system never modifies its own security policies or gates (MP-7, AP-7).
- **AP-6 "identify missing edge cases / improve error handling":** these are **L2 proposals + human approval** (not L3, per K2).
- **AP-2 "entirely new personal skills":** template skills from recorded workflows (deterministic); local-model drafting optional; class P unless the gate passes (CU-4, OWNER DECISION).

## 14. Admission, library, activation (MP-8, MP-10, GN-F)

- **Admission gates 1–10:** as rev3.1 §10, plus **gate 11 (V4-PROPOSED): class G required for any activation into an agent folder** (K6).
- **Installation ≠ activation ≠ execution:** unchanged.
- **Activation rules:**
  - shows every agent the path reaches (S0-12) and agent-specific notices (S0-15, incl. "the agent will see this skill");
  - places skills directly in `skills/` (S0-1a);
  - uses per-agent frontmatter profiles (S0-13).
- **Updates:** re-scan, re-gate, show differences; user action + rollback (MP-11).
- **Notifications (MP-8):** local only — dashboard and CLI summary. Nothing external.

## 15. Composer (GN-D, MP-9)

- Carried over (rev3.1 S14): the 10 MP-9 steps; selection is admission-aware; an explanation per step; dependencies and execution order; separately versioned composites; no merging of source files.
- Avoids unnecessary skill combinations and excessive delegation.
- Personal ranking uses `PersonalContext` only.
- "Verify the expected outputs" (MP-9 step 10) is limited to deterministic output contracts.

## 16. UI, documentation, open source, branding

**UI (MP-12) — all eight centers:**
1. Global Skills Explorer
2. Security Center
3. Token Efficiency Center (estimates; local-model actuals labeled)
4. Evolution Center
5. Personal Intelligence Dashboard
6. My Skills Library
7. Workflow Composer
8. Activity and Audit Center

- Design principles as listed in MP-12.
- Static public site + dashboard on 127.0.0.1.

**Repository and community (BR-7, BR-8, BR-9, MP-16 P3) — new subphases S15c / S16b (CU-8):**
- README (why different, installation per agent, quick start, compatibility matrix from real records only, architecture diagram, roadmap, FAQ).
- CONTRIBUTING, SECURITY, CODE_OF_CONDUCT, CHANGELOG.
- Issue templates, PR template, skill review checklist.
- Versioning strategy, release automation.
- Visual identity per BR-9 (minimalist, typography, no generic AI imagery or gradients).

---

## 17. Roadmap — 17 stages, order unchanged, with subphases

**Every stage must:**
- keep all earlier tests green;
- pass the zero-cost guard (from S1);
- add its own tests;
- use no paid service;
- make no commit without approval.

| Stage | Depends on | Deliverable (additions vs rev3.1 in **bold**) | Acceptance criteria / tests |
|---|---|---|---|
| S0 ✅ | — | Done (s0-baseline) | — |
| **S0b** (scope per CU-1; V4-PROPOSED) | S0 | **Docs-only verification:** GitHub Copilot profile (CU-1); [DOC-summary] items; inferred skill signals; Antigravity refs/assets; Ollama, OSV, Pages and HF terms | Facts table with URL + date; unknowns marked; no code |
| S1 | S0 | `reality/` package (no behavior change); unified policy + manifest (**all 37 codes; L1–L4, P1–P9 and forbidden-category definitions; K6 boundary**); `net.py`; zero-cost guard; ADR-0011; **ADR-0012…0018** | 65 tests green; one rule catalog; tampered policy → refusal; denied host → refusal; AST execution boundary; socket guard + bypass tests; **policy-definition tests for P1–P9 / L4 lists** |
| S2 | S1 | Security v2 + regression corpus; **OSV terms research before enabling** | TP/TN per rule; `mcp-builder` = `potential` + evidence; "not proof of safety" |
| S3 | S1 | SQLite catalog + migration + events; SHA cache + ETags (**auth-aware, S0-3**); **raw budget + 429 back-off (S0-4)**; **profile layout, `ProfileHandle`, isolation tests T1–T2** | 0 raw downloads / 0 re-analyses on a repeat run; 304 handled; no personal data in catalog; cross-profile access refused; modes 0700/0600 |
| S4 | S1, S3 | Token engine (local libraries + static fallback); **never `get_encoding()`** | Works without libraries; zero connections with libraries; labels enforced |
| S5 | S3, S4 | Deterministic framework + optional local-model adapter | `scam-check` coverage report; non-localhost refused |
| **SK** (OWNER DECISION CU-9) | S5 | **Remaining 14 skills in batches** (BR-4, BR-12) | Each passes all 37 codes + instruction coverage + token estimate; no placeholders |
| S6 | S2, S4, S5 | Scoring v2: **11 dimensions** + confidence; stars excluded | `null` + low confidence where not measurable; stars test |
| S7 | S3 | Completeness (10 MP-6 elements) | Fixture per element |
| S8 | S3 | Discovery v2: monitoring, change events, scheduled local runs, budgets | Change-detection tests; live report within free limits |
| S9a | S3 | Personal Intelligence core (`explicit`, `reality-activity`, lifecycle, thresholds, forbidden categories, governance, PersonalContext, controls) | Proposal §9 tests (recurring tasks, single event ≠ candidate, lifecycle, forbidden categories, deletion/export) |
| S9b | S9a, S0b | `hook:<agent>` adapters + consent + **K7 attribution / de-dup / unknown diagnostic-only** | Payload fixtures; shared hook counted once; unknown not counted; revoke restores config; injection fixtures |
| S9c | S9a | Optional encryption | Wrong passphrase; byte scan; crypto-shredding |
| S10 | S4, S5 | Token A/B under identical manifests | Refused when manifests differ; labels |
| S11 | S2, S4, S6, S7, S9a | Admission (gates 1–10 + **gate 11 class G**), library (**13 MP-8 fields**), activation (**per-path reach, one-level placement, agent notices, frontmatter profiles**) | Gate table tests; nothing in agent folders after admission; **R-c no-leak test**; P objects rejected by activation |
| S12a | S1, S5, S8, S10 | Evolution Core with scopes | Scope isolation; policy-path proposals rejected |
| S12b | S12a, S9a | Personal Evolution: needs, template skills, L2, **L3 with P1–P9**, performance history (**7 AP-8 items**), rollback | One rejection test per P1–P9; prohibition tests; promote/rollback byte-identical |
| S13 | S8, S11, S12b | Opt-in curation; scheduler with budgets, pause and disable | "Nothing qualifies → nothing added"; pause within one cycle |
| S14 | S6, S11, S9a | Composer v2 | Business-formation fixture; explanation per step |
| S15 | S4–S14 | UI: **8 centers** | Accessibility + browser checks; labels |
| S15b | S12b | Contribution exporter (PII + re-identification gates; local file) | Gate fixtures; no network |
| **S15c** (OWNER DECISION CU-8) | S15 | **Docs, branding, community files** (BR-7/8/9) | Files exist; compatibility matrix filled only from records |
| S16 | S8 | Free registries only | Per-source terms recorded |
| **S16b** (OWNER DECISION CU-8) | S15c | **Versioning, release automation, first public release** (BR-8, BR-10 phase 8) | Tagged release from CI; no secrets |

**Owner-directed prerequisites before S1** (not stages):
- approve this proposal;
- apply it to the plan (rev 4);
- apply the R-a header notes;
- write ADR-0011…0018;
- update the handover report;
- decide the commit.

---

## 18. Risks and dependencies

Rev3.1 §14 is carried over. Added:

| Risk | Mitigation |
|---|---|
| Copilot profile unknown (CU-1) | S0b docs check before S11 |
| No isolated execution (CU-2) | "Never execute" until decided |
| PC-2 effect limited by K6 (CU-3) | State plainly in docs |
| Accuracy and usefulness not measurable (CU-7) | `null` + confidence |
| exFAT working copy: `._*` files may break `test_every_real_skill_passes` | Fix in S1 (directories only), after approval |
| Several decisions are PRESENTED FORM only | Owner approval before the related stage |

## 19. Unverified assumptions (must not be relied on until checked)

1. GitHub Copilot skills paths, frontmatter and hooks (CU-1).
2. [DOC-summary] items in review §1.1: Claude `UserPromptSubmit` / `Stop` / `SessionStart` fields, the Claude `Skill` tool, Cursor per-event fields.
3. Inferred skill-use signals: Gemini `activate_skill`, Antigravity `view_file` + `IsSkillFile`, Cursor `beforeReadFile`.
4. Ollama network, telemetry and binding behavior.
5. OSV terms and data license; GitHub Pages free terms; Hugging Face free-download terms.
6. Antigravity `references/`/`assets/` support and pricing.
7. `tokenizers.from_file` and `tiktoken.Encoding` network behavior (to be tested under the socket guard).
8. Python 3.10 runtime (grammar only so far; 3.9 run confirmed the 3.10 minimum).
9. Design targets: hook ≤100 ms; storage per event; 30 CPU-seconds per run.

## 20. Requirements that cannot yet be implemented or verified

| Requirement | Why | What is possible |
|---|---|---|
| Real-agent behavioral evaluation (MP-15, MP-16 P0) | Zero cost (D-ZC) | User-reported L4 evidence; local-model proxy |
| Actual vendor token usage and tool calls (MP-5, MP-12) | Zero cost | Estimates; local-model actuals |
| Accuracy / practical usefulness scores (BR-6, MP-10) | Not deterministically measurable | `null` + confidence; human review |
| Isolated execution where required (GN-E, MP-4) | No zero-cost sandbox decided (CU-2) | Never execute |
| Skill execution reliability in agents (BR-6) | Needs agent runs | Own scripts unit-tested |
| Compatibility L3/L4 for every agent (BR-10 phase 7) | Needs the user's own agents | Manual user-reported checks |
| Webhooks (MP-2) | Need a hosted server (D-ZC) | Polling |
| Adaptive assistance inside cloud agents (PC-2) | K6 boundary | Local REALITY OS outputs only (CU-3) |
| Discovery from official registries (GN-A, MP-2) | Official free APIs not yet identified | S16 research |
| Copilot compatibility (BR-5, MP-13) | Profile unverified | S0b |
| CI on Python 3.10 | No remote yet | Owner decision on a remote |

---

## 21. Proposed changes to the existing plan (rev 3.1 → rev 4)

| # | Rev 3.1 location | Change | Basis |
|---|---|---|---|
| V4-1 | Header / status | "revision 4"; status per this register | — |
| V4-2 | §0.2 | Replace with §10.3 (S0-2, 5, 6, 7, 8, 9 applied) | S0-16 |
| V4-3 | §0 ordering | Order §0.1, §0.2, §0.3 | CR-10 |
| V4-4 | §1, §14 | Python 3.9 → minimum 3.10 (+ 3.9 run result) | D-PY, S0-14 |
| V4-5 | §2 | "17 gate codes" → 37 codes / 16 families (§4) | CR-12 |
| V4-6 | §6 personal.db | Replace with §11 profile layout and tables | CR-9, MP-8, AP-8 |
| V4-7 | §7 | Add K6 boundary, L1–L4, P1–P9, forbidden categories, hook install = L4 | K1, K2, K6 |
| V4-8 | §8 | S0-8/9/10; MP-5 report fields; CU-6 | S0, MP-5 |
| V4-9 | §9 | Replace "no conversation reading" with K1 adapters; K5; K6; P/G; CU-3 | K1, K5, K6 |
| V4-10 | §10 | Gate 11 (class G); 13 library fields; activation rules S0-1a/12/13/15 | K6, MP-8, S0 |
| V4-11 | §11 | Evolution Core scopes; L3 under P1–P9; AP-6 additions = L2 | K2, K4 |
| V4-12 | §12 | Add personal test matrix (proposal §9) + K7 tests + R-c test | K7, R-c |
| V4-13 | §13 | Subphases S0b, SK, S9a/b/c, S12a/b, S15b, S15c, S16b; criteria as §17 | CU-1, CU-8, CU-9 |
| V4-14 | §15 | Add Copilot (pending); per-path L2; manual L3 methods; Antigravity notes | CU-1, S0-1a/1b/11/12 |
| V4-15 | §16 | Mark S0 done; move scope to history | CR-10 |
| V4-16 | new | Traceability matrix (§22); conflict lists (§2); cannot-verify list (§20) | owner request |
| V4-17 | new | 11 scoring dimensions (§9) | BR-6, MP-10 |
| V4-18 | new | 8 UI centers listed explicitly; community/branding subphases | MP-12, BR-7/8/9 |

**Other documents affected after approval** (already approved in principle by R-a):
- `s0-baseline.md` → mark the corrections applied;
- the two personal-intelligence docs → header note;
- ADR-0011…0018;
- the handover report → update.

---

## 22. Requirements traceability matrix

Status codes:
- **C** covered;
- **C*** covered as modified by an owner decision (named);
- **P** partial (gap named);
- **O** open conflict (§2.2);
- **N** not yet implementable or verifiable (§20).

Stages refer to §17.

### 22.1 Brief (BR)

| ID | Requirement (pointer, see source for exact text) | Status | Where | Stage |
|---|---|---|---|---|
| BR-1 | Vision; philosophy; audiences | C | §3, plan intro | all |
| BR-2 | Research before development (7 items); no copying | C | `docs/research/phase-1-2-report.md` | done |
| BR-3 | Reality Verification Framework; evidence labels; no fabrication; source procedure; high-impact rule | C | `framework/reality-protocol.md`; validator FW/SC | done |
| BR-4 | 15 domains; 15 skills; no low-quality bulk | P (1 of 15); scheduled by CU-9 | SK track | SK |
| BR-5 | Open format; SKILL.md + elements; compatibility incl. **GitHub Copilot**; no unnecessary deps | P / C* (CU-1: Copilot restored; profile UNVERIFIED until S0b) | §4, §8.4 | S0b, S11 |
| BR-6 | Automated QA checks (10 items); scoring (6 dims); quality gates | C / P (execution reliability N) / C* (accuracy and usefulness = `null` + low confidence, CU-7) | §4, §9 | S1, S6 |
| BR-7 | README, intro, diagram, index, install, quick start, matrix, contributing, roadmap, FAQ, security, CoC, changelog | P (README, index exist); scheduled S15c (CU-8) | §16 | S15c |
| BR-8 | MIT; contribution process; templates; validation; guidelines; checklist; versioning; release automation | P (MIT, validation); scheduled S15c, S16b (CU-8) | §16 | S15c, S16b |
| BR-9 | Brand, tagline, visual direction | P (tagline in README); scheduled S15c (CU-8) | §16 | S15c |
| BR-10 | Phases 1–9 | C (mapped): 1–2 done, 3 → S1–S5, 4 → SK, 5 → S5–S6, 6 → S15c, 7 → S0b + S11 (L3/L4 N), 8 → S16b, 9 → S15c / S16b | §17 | — |
| BR-11 | Critical development rules (12) | C | §17 stage rules; ADRs | all |
| BR-12 | First assignment (10 deliverables) | C | research report + plans | done |

### 22.2 Global Skills Intelligence Network (GN)

| ID | Requirement | Status | Where | Stage |
|---|---|---|---|---|
| GN-A | Discovery from GitHub, registries, directories; official APIs; rate limits; record repo/author/license/URL/version/last update | C (GitHub) / N (registries, S16) | §10 | S3, S8, S16 |
| GN-B | Intelligence engine (9 analyses) | C (prototype) / P (functional analysis to expand) | §3, §7, §9 | S2, S6, S7 |
| GN-C | Knowledge graph (5 relation kinds) | C (prototype) | §3 | S12a (graph improvements per MP-16 P2) |
| GN-D | Composer; explanation; order; no merge; versioned composites | C (prototype) | §15 | S14 |
| GN-E | Untrusted by default; static analysis; injection detection; script inspection; dependency analysis; license verification; human approval; **isolated execution where required**; never auto-execute | C / C* (CU-2: never execute in v2; isolated execution **not provided**; P3 research) | §5 | S2 |
| GN-F | Attribution; redistribution only if license permits; metadata when prohibited | C | ADR-0008, §14 | done + S11 |
| GN-G | Directory: search, categories, filters, compatibility, quality, attribution, license, version history | C (prototype) | §16 | S15 |
| GN-H | Modular services; GitHub first; end-to-end prototype; ADRs; automated tests | C | `intel/`, ADR-0006…0010 | done |

### 22.3 Master Prompt v2 (MP)

| ID | Requirement | Status | Where | Stage |
|---|---|---|---|---|
| MP-1 | Understand the existing project (12 items); run real tests | C | rev3.1 §1; this proposal | done |
| MP-2 | Discovery sources and 10 capabilities; **webhooks where appropriate**; rate limits; no re-download; no over-claim | C / C* (webhooks → polling, D-ZC) / N (registries) | §10 | S3, S8, S16 |
| MP-3 | Functional (6), quality (9), relationship (6) analysis; no star judgment; evidence-based | P (functional to expand) / C* (accuracy and usefulness, CU-7) | §7, §9 | S6, S7 |
| MP-4 | Security engine (12 threat types); 7 implementations incl. **isolated execution**; no auto-exec; no access without authorization; status distinction; no "safe" claims | C / C* (CU-2: isolated execution **not provided** in v2; P3 research) | §5 | S1, S2 |
| MP-5 | Token engine (4 efficiency groups); 8-step method; actual / estimated / static distinction; report fields; no API keys for the directory; avoid expensive calls | C* (actual usage and tool calls = local model only, labeled; D-ZC, CU-6) | §6 | S4, S10 |
| MP-6 | Completeness (10 elements); valid SKILL.md ≠ complete | C | §7 | S7 |
| MP-7 | Evolution (10 steps); proposal (10 fields); attribution; no silent overwrite; rollback; 4 stages; never modify own security | C | §13 | S12a, S12b |
| MP-8 | Interest discovery (7 sources); profile (9 items); controls; local; no conversation collection; personalized discovery (8 criteria); semantic + explainable; curation (11 steps); install ≠ execute; library (13 fields) | C / C* (K1: hooks only, no transcripts; K6) | §11, §12, §14 | S9a, S11, S13 |
| MP-9 | Composer (10 steps); independence; versioned composites; explanations; avoid over-delegation | C (step 10 limited to deterministic contracts) | §15 | S14 |
| MP-10 | 9 dimensions; transparent; confidence separate; no star trust; strict gates; failed security never auto-installed | C / C* (CU-7) | §9, §14 | S6, S11 |
| MP-11 | Monitoring (9 items); incremental; caching; user budgets; no auto-replace | C | §10, §14 | S8, S13 |
| MP-12 | 8 UI centers; design principles | C | §16 | S15 |
| MP-13 | Modular components (12); no duplicated DB or services; documented models; compatibility incl. **Copilot**; open format; licensing | C / C* (CU-1: Copilot restored; profile UNVERIFIED) | §3, §8.4 | S1, S0b |
| MP-14 | Privacy controls (9 items); no transmission | C / C* (no telemetry in v2, CU-10) | §11, §12 | S9a |
| MP-15 | Test areas (18); **real agents where available**; reproducible scenarios; identical conditions; honest reporting | C / C* (real agents → user-reported L4 evidence; D-ZC, CU-5) | §8, §17 | all |
| MP-16 | P0–P3 priorities; incremental; testable | C (mapped in §17; "real agent behavioral testing" C* D-ZC) | §17 | — |
| MP-17 | Strict engineering rules (15) | C | §17 stage rules | all |
| MP-18 | Review deliverables (14) | C | rev3.1 + this document | done |
| MP-FV | Final vision (10 capabilities; priorities) | C (as mapped above) | §3–§16 | — |

### 22.4 Zero-Cost (ZC)

| ID | Requirement | Status | Where |
|---|---|---|---|
| ZC-1…ZC-4 | No Anthropic / OpenAI / paid Gemini / paid third-party AI calls | C | §3.3 (deny list, `net.py`, source scan) |
| ZC-5 | No paid behavioral evaluations | C | §8 |
| ZC-6 | No mandatory subscriptions | C | §10.3 |
| ZC-7 | No paid cloud infrastructure | C | §10.3 (Pages and Actions optional, public only) |
| ZC-8 | No paid database services | C | §11 (SQLite) |
| ZC-TOK | Local open-source tokenizers; estimates labeled; never claimed actual | C | §6 |
| ZC-BEH | Deterministic tests; optional local models; never require paid access | C | §8 |
| ZC-DIS | Free GitHub API within limits; caching; incremental; avoid requests | C | §10 |
| ZC-STO | Local databases and files; personal data private | C | §11 |
| ZC-IMP | Static analysis, deterministic tests, open-source tools, local models; no paid AI deps | C | §13 |
| ZC-DOC | Document optional services that could charge; never required | C | §10.3 |

### 22.5 Autonomous Personal Evolution (AP)

| ID | Requirement | Status | Where | Stage |
|---|---|---|---|---|
| AP-1 | Observe permitted usage; 9 identifications; repeated evidence | C* (K1 hooks only) | §12 | S9a, S9b |
| AP-2 | 10-step personal skill development; new personal skills; authorship | C* (CU-4: class P local; G after gate) | §13 | S12b |
| AP-3 | Isolated environment; 7 stored items; no cross-user visibility; no central transmission; no training | C | §11, §12 | S3, S9a, S9c |
| AP-4 | Two layers; voluntary contribution with checks | C | §12 | S15b |
| AP-5 | Periodic + after activity; low resources; 6 means; no external AI; pause and disable | C | §13, §17 | S13 |
| AP-6 | Adaptive optimization (8 items); never trade accuracy | C (T1–T3 at L3; edge cases and error handling at L2 per K2) | §13 | S10, S12b |
| AP-7 | L1–L4; never modify own gates | C | §13; FINAL §2 | S1, S12b |
| AP-8 | Performance history (7 items); no unsupported claims | C | §11 | S12b |
| AP-9 | User controls (8) | C | §11, §12 | S9a, S12b, S15 |
| AP-10 | Zero-cost; local model off; hardware disclosure | C / P (hardware figures UNVERIFIED) | §10.3, §19 | S5 |
| AP-11 | Integration with 7 engines; no duplication | C | §3, review §6 | — |
| AP-12 | Required tests (12) | C | §17 (S9a/b, S12b, S13, S15b) | — |
| AP-FO | Increasingly useful; two users → two environments; local, private, secure, free, measurable, reversible | C (synthetic two-user test; no real-world claims) | §12 | S9a, S12b |

### 22.6 Personal Cognitive Intelligence (PC)

| ID | Requirement | Status | Where | Stage |
|---|---|---|---|---|
| PC-1 | Thinking, working, decision patterns; no sensitive inference; observed ≠ confirmed | C / P (deterministic detection of thinking patterns has low recall; local model optional) | §12 | S9a, S9b |
| PC-2 | Adaptive assistance; corrections; precedence of safety, accuracy and current instructions | C* (CU-3: local REALITY OS outputs only, under K6) | §12 | S9a, S14, S15 |
| PC-3 | Strict isolation; no shared DB; no shared training; no external transmission | C | §11, §12 (K6) | S3, S9a |
| PC-4 | Local-first; structured observations; minimization; encryption; isolation; controls; deletion; export/backup | C | §11, §12 | S9a, S9c |
| PC-5 | Safe sharing (6 steps); never automatic; re-identification blocks | C | §12 | S15b |
| PC-6 | Loop OBSERVE … REVIEW | C | §13 | S9a, S12b |
| PC-7 | 7 prohibitions; multi-user isolation tests | C | §5, §11; review §3.4 | S3, S9a |
| PC-8 | Final requirement | C (as mapped; per CU-3, no effect inside cloud agents) | §12 | — |

---

## 23. The 16 S0 corrections — where each is applied

| # | Applied in |
|---|---|
| 1a | §14, S11 |
| 1b | §8.4, S0b |
| 2 | §10.2, §10.3 |
| 3 | §10.2, S3 |
| 4 | §10.2, S3 |
| 5 | §10.3 |
| 6 | §10.3, S0b |
| 7 | §10.3, S2 |
| 8 | §6, §10.3 |
| 9 | §6, §10.3 |
| 10 | §6, S4 |
| 11 | §8.4 |
| 12 | §8.4, §14 |
| 13 | §14 |
| 14 | V4-4 |
| 15 | §14 |
