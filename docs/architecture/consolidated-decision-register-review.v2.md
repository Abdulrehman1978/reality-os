# REALITY OS — Consolidated Decision Register (Review for Approval)

> **Review document. Not approved.** It records decisions and proposals; it approves nothing, modifies no other file, and authorizes no implementation. The corrected v4 will be prepared only after the owner explicitly approves this register.

Date: 2026-11-26.

**Cross-checked against:**
- `FINAL-ARCHITECTURAL-DECISIONS.md` (SHA-256 `bcce057d…`);
- `final-decision-matrix.md` (`6ae7309f…`);
- `v4-proposed-plan.md` (`e0bddf52…`);
- `professional-architecture-review.md` (`24c8b761…`);
- `docs/requirements/01…06` (hashes in `docs/requirements/INDEX.md`);
- owner messages in the session of 2026-11-23/26.

All hashes were re-verified on 2026-11-26 after the drive repair.

## 0. Status labels

| Label | Meaning |
|---|---|
| **OWNER DECISION** | Stated by the owner in writing (date given) |
| **PRESENTED FORM** | Mechanism presented and recorded; not confirmed item by item |
| **V4-PROPOSED** | Implementation detail or correction proposed by the assistant; needs approval |
| **PROPOSED (new)** | One of the four new architecture proposals; **not approved** |
| **OPEN** | Undecided; no assumption made |
| **REQ** | Original requirement text (IDs: BR, GN, MP, ZC, AP, PC, as defined in v4 §0.3) |

---

## 1. Register

### 1.1 Foundational decisions

| ID | Decision | Status | Traceability |
|---|---|---|---|
| D-ZC | Strict zero-cost policy: no paid AI APIs, evaluations, databases, cloud or subscriptions | OWNER DECISION (zero-cost requirement; rev 3 approved 2026-11-23) | ZC-1…8, ZC-TOK/BEH/DIS/STO/IMP/DOC |
| D-C1 | Trusted dev tools vs untrusted imported scripts; never auto-execute imported content | OWNER DECISION (rev 3.1 clarifications) | GN-E, MP-4, MP-8 |
| D-C2 | Established local tokenizer libraries + fallback; all numbers labeled estimates | OWNER DECISION | MP-5, ZC-TOK |
| D-C3 | Every network connection via the central policy; bypass-detection tests | OWNER DECISION | ZC-1…4, MP-14 |
| D-C4 | Four compatibility levels L1–L4 per agent | OWNER DECISION | BR-5, MP-13 |
| D-PY | Minimum Python 3.10 (S0 option b) | OWNER DECISION | BR-11 (testing), s0-baseline §1 |
| D-AG | Antigravity CLI added; Gemini CLI kept as legacy | OWNER DECISION | BR-5, MP-13, s0-baseline §5.3/§5.5 |
| OLL | Ollama optional, off until its network behavior is verified; all network via `net.py` | OWNER DECISION | ZC-BEH, MP-14, K6 |
| S0-16 | Integrate the 16 S0 corrections into the plan | OWNER DECISION (to integrate); the integration text in v4 = V4-PROPOSED | s0-baseline §6, FINAL §3 |

### 1.2 K1–K7 and refinements

| ID | Decision | Status | Mechanism status | Traceability |
|---|---|---|---|---|
| K1 | Observation only via documented agent hooks; transcripts never read; hook installation = Level 4 | OWNER DECISION | PRESENTED FORM (adapters, consent flow, kept fields) | AP-1, PC-1, PC-4 |
| K2 | Level 3 limited to T1–T3 under P1–P9 | OWNER DECISION | PRESENTED FORM | AP-6, AP-7 |
| K3 | Optional encrypted personal profiles | OWNER DECISION | PRESENTED FORM (AES-GCM, scrypt, crypto-shredding) | PC-4 |
| K4 | One Evolution Core with global and personal scopes | OWNER DECISION | PRESENTED FORM | MP-7, AP-2, AP-11 |
| K5 | Only explicit and confirmed preferences used by default | OWNER DECISION | Thresholds: PRESENTED FORM | AP-1, PC-1 |
| K6 | Privacy boundary (owner's text); consent does not override | OWNER DECISION | P/G + gate: PRESENTED FORM, plus A3 | PC-3, PC-5, AP-3 |
| K7 | Reliable attribution, no double counting, Claude/Cursor overlap tests | OWNER DECISION | `cursor_version`, de-dup key: PRESENTED FORM | AP-1, PC-7 |
| R-a | Add the two planned-change details to FINAL §6 | OWNER DECISION | — | — |
| R-b | Unknown-source events: diagnostic only; never in statistics, learning or inference | OWNER DECISION | — | PC-1, PC-4 |
| R-c | Test: personal data never reaches agent skill directories, agent contexts or providers | OWNER DECISION | — | K6, PC-3 |
| R-d | Keep approved decisions distinct from proposed mechanisms | OWNER DECISION | — | — |

### 1.3 P1–P9

| ID | Decision | Status | Traceability |
|---|---|---|---|
| P1–P9 (requirement) | All nine L3 conditions explicit, enforceable, tested | OWNER DECISION | AP-7, K2 |
| P1–P9 (text) | Wording, enforcement rules and rejection tests (FINAL §2) | PRESENTED FORM | AP-7 |

### 1.4 CU-1 … CU-11 (2026-11-23)

| ID | Decision | Status | Inferred detail (V4-PROPOSED) | Traceability |
|---|---|---|---|---|
| CU-1 | Restore GitHub Copilot; profile read from official docs in S0b; UNVERIFIED until then | OWNER DECISION | Copilot hook adapter only after S0b confirms hooks | BR-5, MP-13 |
| CU-2 | No execution in v2; isolated execution "not provided"; P3 research item | OWNER DECISION | "free" container runtime = UNVERIFIED | GN-E, MP-4 |
| CU-3 | Adaptive assistance (PC-2) local only, inside REALITY OS | OWNER DECISION | — | PC-2, K6 |
| CU-4 | Personal skills = P; activated only as G after the gate, manually | OWNER DECISION | — | AP-2, K6 |
| CU-5 | REALITY OS runs no agents; user-reported L4 evidence | OWNER DECISION | content defined by A2 | MP-15, MP-16 |
| CU-6 | Actual usage and tool calls only from the optional local model, labeled | OWNER DECISION | — | MP-5, MP-12 |
| CU-7 | Accuracy and practical usefulness = `null` + low confidence unless human review or labeled proxy | OWNER DECISION | — | BR-6, MP-3, MP-10 |
| CU-8 | Add S15c and S16b | OWNER DECISION | their dependencies | BR-7/8/9, BR-10 |
| CU-9 | Skills track SK after S5, in batches, each passing 37 rules + coverage + estimate | OWNER DECISION | — | BR-4, BR-12 |
| CU-10 | No telemetry in v2 | OWNER DECISION | — | MP-14 |
| CU-11 | The 37 validator rule IDs (16 families) are the reference set | OWNER DECISION | — | BR-6, GN-H |

### 1.5 Audit decisions A1–A7b (2026-11-23)

| ID | Decision | Status | Inferred detail (V4-PROPOSED) | Traceability |
|---|---|---|---|---|
| A1 | Level-4 approval per permission in `allowed-tools`; no automatic privilege grants | OWNER DECISION | same rule for similar fields of other agents | MP-4, MP-8, AP-7 |
| A1b | Unrestricted `Bash(*)` = HIGH at admission | OWNER DECISION | — | MP-4 |
| A1c | On refusal: no overlay, no silent modification; skill stays inactive unless permissions are explicitly authorized | OWNER DECISION | — | MP-7, MP-8 |
| A2 | L4 evidence: results only (per-case pass/fail, agent + version, manifest hash, date), local in `personal.db`; no transcripts; sharing only via the exporter | OWNER DECISION | — | K1, K6, MP-15 |
| A3 | P/G by content: original imported = G; T1–T3-only result of G = G; any new derived text = P until the gate | OWNER DECISION | the automatic "no new text" check (via P6); attribution of derivation | K6, AP-2, AP-6 |
| A4 | Subphase S9d: de-personalization gate | OWNER DECISION | dependencies S11 ← S9d, S0b; S12b ← S9d; S15b ← S9d | K6, PC-5 |
| A4b | Personal relevance computed only after S9a; other scoring dimensions independently usable | OWNER DECISION | — | MP-10 |
| A5 | Personal cognitive intelligence and local work-pattern learning are **retained**, locally, inside REALITY OS | OWNER DECISION | — | AP-1, PC-1, PC-8 |
| A5b | **Prohibited:** creating or injecting a work-style skill with personal patterns, preferences or cognitive information into any external agent context | OWNER DECISION | enforcement mechanism (types, class P, tests) | K6, PC-3 |
| A6 | Separate namespaces: `V-` (validator, 37 IDs preserved internally) and `A-` (analyzer) with explicit mapping | OWNER DECISION | exact `A-` names | MP-4, MP-13 |
| A7 | Subphase S12c for knowledge-graph improvements | OWNER DECISION | its dependencies and content (incl. `alternative` relation) | MP-3, MP-16 |
| A7b | Analytics local only in S15; no remote telemetry or external transmission | OWNER DECISION | — | MP-16, MP-14, CU-10 |

### 1.6 Corrections from the v4 audit (no new decision; restoring REQ or applying existing decisions)

| ID | Correction | Status | Traceability |
|---|---|---|---|
| C1 | Restore: token "stored only in an environment variable, never written to disk by REALITY OS"; sent only to `api.github.com`, never logged | Restores a rule contained in rev 3/3.1 §0.2. The owner approved rev 3's zero-cost *direction*; explicit approval of this specific line is not on record, so its restoration is listed for approval (item 2). The test = V4-PROPOSED. | MP-14, BR-11 |
| C3-a | Personal-scope evaluation, token and security results only in `personal.db`; `catalog.db` rejects them | Applies K6 / AP-3; mechanism V4-PROPOSED | AP-3, PC-3 |
| C3-c | No personal data to any local model runtime before its network behavior is verified; bound to 127.0.0.1; enabled by the user | Applies K6 / OLL; generalization V4-PROPOSED | K6, ZC-BEH |
| M6 | Precedence rule: safety, accuracy and current explicit instructions override learned preferences | **REQ** (PC-2 wording) | PC-2 |
| M4 | Re-label inferred details in v4 §2.3, §8.4, §12, §17 as V4-PROPOSED | Applies R-d | — |
| M7 | Semantic matrix corrections: MP-2, MP-3, MP-8 (→ P + declared limit), MP-11, MP-15, MP-16, GN-C, AP-3, PC-2 | V4-PROPOSED | as listed |
| Minor 1–9 | Stale wording; ADR duplication; S9/S12 mapping; exec bit on activation; calibration of the re-identification gate; §12 reference; MP-5 API-key rule; AP-5 trigger | V4-PROPOSED | v4 audit report |

### 1.7 Operational facts (not architecture decisions)

| Item | Fact |
|---|---|
| `.gitignore` | Owner added `._*` (exclude macOS AppleDouble files), 2026-11-23 |
| Git | Owner ran `git gc` (objects repacked); `git fsck --full --strict` passes, 2026-11-26 |
| Drive | Repaired on Windows after I/O errors; `FOUND.000` contains 29 fragments (34 MB) outside the project; project files verified intact |

### 1.8 Documentation instructions (NOT architecture decisions) — revised 2026-11-26

| ID | What the owner instructed (quoted) | What is NOT approved |
|---|---|---|
| DOC-REQ | "أنشئ مجلداً `docs/requirements/` … احفظ النصوص حرفياً دون إعادة صياغة أو تلخيص" (2026-11-23) — a one-time documentation instruction, carried out | A standing policy that requirements are immutable references = **PROPOSED documentation policy** (part of OPEN-D) |
| DOC-KEEP | "Keep both files for now." (2026-11-23) — a temporary retention instruction | Any permanent retention or "historical" status for these files = **PROPOSED documentation policy** (part of OPEN-D) |

*(v1 of this document listed these as OWNER DECISION in §1.1. That was a misclassification and is corrected here.)*

---

## 2. New architecture proposals (NOT approved)

| ID | Proposal | Status | Basis | Dependencies / interactions |
|---|---|---|---|---|
| **OPEN-R** | Release sequencing: **R0** foundation + critical security fixes; **R1** first usable release; **R2** evaluation and composition; **R3** intelligence and personal evolution | PROPOSED (new) | professional review §M | Changes **order only**. Must respect CU-9 (SK after S5), CU-8 (S15c/S16b exist; their position is V4-PROPOSED), A4/A4b. R1's release step depends on M3. AP/PC are "mandatory"; deferring them to R3 delays them, it does not remove them. This needs an explicit owner choice. |
| **OPEN-D** | One canonical decision register as the authoritative source; historical architecture documents and the original requirements kept as **immutable references** | PROPOSED (new) | professional review §D, B.2-9 | Decides how FINAL, `final-decision-matrix.md`, v4 §1/§2.3 and handover §9 are treated (D-KEEP keeps the files). The register location and file name are V4-PROPOSED. |
| **OPEN-T** | Skill version identity from **all behaviorally relevant files** (SKILL.md, `scripts/`, `references/`, `assets/`); any relevant change invalidates prior security approval; explicit exclusions and deterministic hashing rules | PROPOSED (new) | professional review B.2-1, P0-1; REQ MP-4, GN-E | See §2.1 for the rules that need decisions. Interacts with P9, A3 (T1–T3 = G), K2, the current prototype (`blob_sha` of SKILL.md only). |
| **OPEN-UI** | CLI-only approvals initially; local dashboard read-only until its security controls are independently designed and verified | PROPOSED (new) | professional review §E, G.4 | **Tension with REQ MP-12:** "Personal Intelligence Dashboard — Manage interests…" and "My Skills Library — Manage installed skills". Under OPEN-UI those *write* actions happen in the CLI until the dashboard is approved for writes. Not a removal; a sequencing of the write path. |

### 2.1 OPEN-T — rules that must be decided explicitly (draft, V4-PROPOSED)

| Rule | Draft |
|---|---|
| Scope | Every regular file under the skill directory |
| Exclusions | `._*` (AppleDouble), `.DS_Store`, `Thumbs.db`, VCS metadata (`.git/`). Nothing else is excluded. |
| Hash input | Files sorted by normalized relative path (`/` separators, Unicode NFC); for each file: path, NUL, size, NUL, raw bytes; SHA-256 over the stream |
| Bytes | Raw bytes, no newline normalization: a change of line endings is a change |
| Executable bit | **Decision needed:** include or exclude. exFAT and Windows do not preserve it, so including it makes identity unstable across filesystems. Excluding it means a mode change alone does not reset approval (activation never sets exec bits; see A1). |
| Symlinks | **Decision needed:** reject skills that contain symlinks (recommended), or hash the link target string |
| Binary files | Included in the hash; scanning them is "unscannable" (separate proposal P0-2, not in this register) |
| Approval binding | Approvals, grants (A1) and classifications (A3) bind to the identity hash; any change → re-scan, re-gate, approval reset |

### 2.2 SEC-SCAN — complete scanning of every skill file (security requirement, proposed as a plan item)

- **Basis (REQ):**
  - MP-4: *"Hidden instructions in references"*, *"Dangerous scripts"*.
  - GN-E: *"Static security analysis … Script inspection"*.
  - The prototype fetches only `scripts/*` with listed extensions and dependency manifests; `references/` and `assets/` are never scanned (professional review B.2-2).
- **Status:** the requirement is REQ. The rules below are V4-PROPOSED and need approval (item 8).

| Rule | Proposed |
|---|---|
| Scope | **Every regular file under the skill directory, recursively**, including all nested directories of `references/`, `assets/`, `scripts/` and any other folder. The only exclusions are those of OPEN-T. |
| Text files | Full content scanned by all A- rules (injection, hidden unicode, secrets, dangerous commands, network, credential paths, permission-bypass phrases) |
| Binary or unknown files | Not "skipped": recorded as **unscannable** with the reason |
| Fetch failure (HTTP error, timeout, rate limit, truncated tree) | File recorded as **not fetched**; skill gate state **NOT_SCANNED** |
| Size limit exceeded | Recorded as **unscannable (too large)** |
| Decode error | Recorded as **unscannable (encoding)** |
| Gate effect | A skill is **ADMISSIBLE only if 100% of its files are fetched and scanned** and no blocking finding exists. Any not-fetched file → NOT_SCANNED. Any unscannable file → NEEDS_APPROVAL with the file list shown. Never silently ADMISSIBLE. |
| Retry | Fetch failures are retried in a later run within the API budget; the state stays NOT_SCANNED until complete |
| Evidence | A coverage record lists every file: scanned / unscannable / not fetched |
| Tests | Injection in `references/a/b/c.md` (nested) detected; failed fetch → NOT_SCANNED; binary asset → NEEDS_APPROVAL; truncated tree → NOT_SCANNED |

### 2.3 OPEN-R — does R3 change only delivery sequencing?

| Property | Effect of OPEN-R | Evidence |
|---|---|---|
| Mandatory status of AP/PC | **Unchanged.** The requirements stay in the register, traceability and acceptance criteria. | Register §1; v4 §22.5–22.6 unchanged |
| Scope | **Unchanged.** All AP-1…12 and PC-1…8 items, A5/A5b, K1–K7 and P1–P9 remain. | No item removed |
| Architectural foundations | **Built early (R0):** S1 defines P/G, L1–L4, P1–P9 and the forbidden categories in the policy; S3 builds the profile layout, `ProfileHandle` and isolation tests | professional review §M.2 R0 |
| Delivery order | **Changed:** personal features ship in R3 | — |
| **MP-16 priority conflict** | **OPEN-R as drafted does change one stated priority.** MP-16 lists *"Personal interest profiles"* and *"Personalized skill matching"* as **P1**, and *"Automatic personal skill curation"* as P2. Moving S9a (profiles + matching) to R3 places a P1 item after P2 items. | REQ MP-16 (verbatim) |

**Conclusion:** OPEN-R as drafted is **not** "sequencing only", because of MP-16. Two compliant variants for the owner:

| Variant | Content |
|---|---|
| **R-b (recommended)** | Move **S9a** (declared interests, explicit feedback, explainable matching; no hooks) into **R2**, preserving MP-16 P1. Keep S9b/S9c/S9d, S12a/b, S13, S15b in R3. |
| **R-c** | Keep OPEN-R as drafted, **with an explicit owner decision** to override MP-16's priority for personal profiles. |

### 2.4 OPEN-T — comparison of fingerprinting options

| Criterion | O1: SKILL.md blob SHA (current prototype) | O2: content tree hash (recommended) | O3: content tree hash + exec bit | O4: upstream Git tree SHA |
|---|---|---|---|---|
| Nested files | ✗ only SKILL.md | ✓ all, recursive | ✓ | ✓ |
| Executable permission | ✗ | Excluded from the hash; recorded as metadata; activation never sets exec bits (A1) | ✓ included | ✓ (Git mode bits) |
| Symbolic links | ✗ | **Skill rejected** if it contains symlinks (no target resolution) | Same as O2 | Link target string hashed (Git) |
| Exclusions | n/a | `._*`, `.DS_Store`, `Thumbs.db`, `.git/` only | same | none (Git tracks what upstream committed) |
| Deterministic across macOS/Linux/Windows/exFAT | ✓ | ✓ (raw bytes, NFC paths, sorted) | ✗ (exFAT/Windows lose exec bits → spurious changes) | ✓ for upstream; not computable for local copies without Git |
| Local and personal skills (no upstream) | n/a | ✓ | ✓ | ✗ |
| Approval invalidation | **✗ bypass:** script change keeps approval | ✓ any content change resets it | ✓ also on a mode change | ✓ upstream only |
| Cost | none | read all files once (already needed for SEC-SCAN) | same | 1 API call (tree already fetched) |
| Risk | Critical gap | Mode-only change does not reset approval (mitigated: exec bits never applied by REALITY OS) | Unstable identity on the owner's exFAT drive | Cannot cover pinned library copies or P-class versions |

**Recommendation:**
- **O2** as the identity used by approvals, grants (A1) and classification (A3).
- **Store O4** (the upstream tree SHA) as **additional provenance evidence** for discovered skills.
- Decisions needed inside item 6: exec bit **excluded** (O2) or **included** (O3); symlinks **rejected** (O2) or **hashed** (O4-style).

---

## 3. Open item

| ID | Item | Status |
|---|---|---|
| **M3** | Remote repository: public, private, or none | **OPEN**. Depends on it: CI execution, real Python 3.10 CI run, S16b release automation, GitHub Pages. |

---

## 4. Unresolved conflicts, omissions, dependencies and duplications

| # | Type | Finding | Where |
|---|---|---|---|
| U1 | Pending approval | The **PRESENTED FORMS** of K1–K7, P1–P9 text, K5 thresholds and the P/G gate have been pending since FINAL; no approval recorded | FINAL §0, v4 §1 |
| U2 | Contradiction (labeling) | v4 still labels inferred details as owner decisions (CU-1 adapter condition; CU-8 dependencies; "working-style skill removed"). A5b now covers the prohibition as an owner decision; the other two remain V4-PROPOSED. | v4 §2.3, §8.4, §12, §17 |
| U3 | Omission | FINAL does not contain CU-1…CU-11 or A1–A7b; `final-decision-matrix.md` shows everything "awaiting approval". Both are now outdated relative to this register. | FINAL, matrix |
| U4 | Omission | v4 does not contain A1–A7b, C1, C3, M6 or OPEN-R/D/T/UI | v4 |
| U5 | Security omission | Full-tree scanning of `references/`, `assets/` and other files (professional review P0-2; prototype gap) is required by REQ MP-4/GN-E but is **not yet a recorded decision or plan item**. The rules and fail-closed behavior are drafted in §2.2 (SEC-SCAN). | professional review B.2-2; §2.2 |
| U6 | Dependency | OPEN-R's R1 release step and CI depend on M3 | §2, §3 |
| U7 | Dependency | OPEN-T must be decided before S3 (catalog store) and S11 (activation), because approvals and grants bind to it | §2.1 |
| U8 | Tension | OPEN-UI vs MP-12 dashboard "manage" actions (sequencing, not removal) | §2 |
| U9 | Tension | OPEN-R defers AP/PC (stated as "mandatory" and "fundamental") to R3; needs explicit acceptance. §2.3 shows it conflicts with MP-16 P1. | §2, §2.3 |
| U10 | Duplication | Decisions recorded in 5 places (FINAL, matrix, v4 §1/§2.3, handover §9, this register) → OPEN-D | docs/architecture |
| U11 | Outdated document | The handover report still says "17 gate codes" and lists 5 new docs; it is to be updated when rev 4 is applied (CU-11, R-a) | handover §2, §3 |
| U12 | Unverified facts | Copilot profile; [DOC-summary] hook fields; inferred skill signals; Ollama/OSV/Pages/HF terms; Antigravity refs/assets; Python 3.10 runtime | v4 §19 |

---

## 5. Approval table — what requires the owner's decision now

| # | Item | Options | Recommendation |
|---|---|---|---|
| 1 | Accept this register as the accurate record of existing OWNER DECISIONS (§1.1–§1.5) | Approve / correct | Approve after review |
| 2 | Corrections §1.6 (C1, C3-a, C3-c, M6, M4, M7, minor) to be applied in the corrected v4 | Approve / change | Approve |
| 3 | V4-PROPOSED inferred details (§1.4–§1.5 column "Inferred detail") | Approve each / leave proposed | Review individually |
| 4 | **OPEN-R** release sequencing (§2.3) | R-b / R-c / reject | Owner's choice; R-b preserves MP-16 (see U6, U9) |
| 5 | **OPEN-D** canonical register | Approve / modify / reject | Owner's choice |
| 6 | **OPEN-T** identity (§2.1, §2.4) | O2 / O3 (+ O4 provenance); symlinks reject / hash | Owner's choice (see U7) |
| 7 | **OPEN-UI** CLI-only approvals; read-only dashboard | Approve / modify / reject | Owner's choice (see U8) |
| 8 | **SEC-SCAN** full recursive scanning + fail-closed behavior (§2.2, U5) | Add / modify / defer | Owner's choice (security gap) |
| 9 | PRESENTED FORMS (U1) | Approve / keep pending | Can remain pending until the related stage |
| — | **M3** | — | **Stays OPEN; no decision requested** |

After approval, the corrected v4 will be prepared as a separate file, and its diff will be shown before anything else changes.

---

## 6. Verification of owner decisions (2026-11-26)

| Check | Result |
|---|---|
| Every OWNER DECISION in §1.1–§1.5 matches the owner's written words (CU and A items were compared with the session answers) | ✓, with the two corrections below |
| D-REQ / D-KEEP shown as owner architectural decisions in v1 | **Corrected:** moved to §1.8 as documentation instructions; standing policies = PROPOSED |
| C1 "approved rule" wording in v1 | **Corrected:** the rule was in rev 3/3.1, whose direction was approved; line-level approval is not on record → restoration listed under item 2 |
| Inferred details shown as OWNER DECISION | None in this document. Each sits in an "Inferred detail (V4-PROPOSED)" column: CU-1 adapter condition; CU-2 "free" runtime; CU-8 dependencies; A1 other-agent fields; A3 check mechanism; A4 dependencies; A5b enforcement; A6 `A-` names; A7 dependencies and content. |
| OPEN-R/D/T/UI and SEC-SCAN marked approved anywhere | No |

## 7. The nine approval items explained

| # | Item | Depends on | Consequence if approved | **Implicitly approves?** |
|---|---|---|---|---|
| 1 | Register accuracy (§1.1–§1.5) | — | It becomes the reference record for the corrected v4 | **No.** It confirms only the OWNER DECISION rows. Inferred details, PRESENTED FORMS and §1.8 stay unapproved. |
| 2 | Corrections §1.6 | 1 | v4 gets C1, C3-a, C3-c, M6, M4 labels, M7 matrix fixes, minor fixes | **Yes, partly:** the C1 test, the C3-a mechanism (catalog rejects personal-scope records), the C3-c generalization to all runtimes, and the M7 status changes (e.g. MP-8 → P). Approve item 2 only if these are acceptable, or approve per line. |
| 3 | Inferred details (§1.4–§1.5 column) | 1 | They become owner decisions | Each must be approved individually. **A4's dependencies affect the roadmap**, so they are linked to item 4. |
| 4 | OPEN-R (choose R-b or R-c, §2.3) | M3 (R1 release step), CU-8, CU-9, A4 | Delivery reorganized into R0–R3 | **Yes:** moves S15c essentials and S16b earlier, which changes the V4-PROPOSED CU-8 dependencies; fixes the R1 agent subset (Claude Code + `.agents/skills`). R-c also overrides MP-16 priority. |
| 5 | OPEN-D | 1 | One canonical register; other docs become references | **Yes:** turns DOC-REQ and DOC-KEEP into standing policies, and sets the "historical/immutable" status of FINAL, the matrix and v4 §1/§2.3 |
| 6 | OPEN-T (O2/O3 + symlinks, §2.4) | 8 (same file walk) | Approvals, grants and classification bind to the tree hash | **Yes:** replaces the prototype identity (a code change in S1/S3) and resets all existing approvals once; constrains A3's T1–T3 check |
| 7 | OPEN-UI | — | Approvals CLI-only; dashboard read-only | **Yes:** sequences MP-12's dashboard "manage" actions to the CLI until the dashboard is approved for writes |
| 8 | SEC-SCAN (§2.2) | 6 | Full recursive scanning with fail-closed states | **Yes:** fixes the failure behavior (NOT_SCANNED / NEEDS_APPROVAL) and adds work to S2 |
| 9 | PRESENTED FORMS | per stage | Mechanisms of K1–K7, P1–P9, K5 thresholds and the P/G gate become approved | May stay pending until each related stage; approving them all at once approves many mechanisms together |

**Change log of this document**
- v1 (SHA-256 `ca8ac7ee…`) preserved unchanged as `consolidated-decision-register-review.v1.md`.
- **v2 changes:**
  - removed D-REQ/D-KEEP from §1.1 and added §1.8;
  - reworded the C1 status;
  - moved §1.8 after §1.7; updated U5, U9 and approval items 4, 6, 8 to point to the new sections;
  - added §2.2 SEC-SCAN, §2.3 OPEN-R analysis, §2.4 OPEN-T comparison, §6 verification and §7 item explanations.
