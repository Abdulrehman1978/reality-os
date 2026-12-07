# REALITY OS — Consolidated Decision Register (Review for Approval)

> **Review document. Not approved.** It records decisions and proposals; it approves nothing, modifies no other file, and authorizes no implementation. The corrected v4 will be prepared only after the owner explicitly approves this register.

Date: 2026-11-26. **Revision v3, final review revision** (after the owner's third review).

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

### 1.6 Corrections from the v4 audit (no new decision; restoring REQ or applying existing decisions) — split in v3

| ID | Correction | Status and evidence | Traceability |
|---|---|---|---|
| C1-a | Restore the rev 3/3.1 rule: GitHub token *"Stored only in an environment variable, never written to disk by REALITY OS."* | **Evidence checked (2026-11-26):** <br>1. The text exists in `v2-review-and-plan.md` (rev 3.1) §0.2, table row "GitHub personal access token". <br>2. Owner message 2026-11-22 22:53 UTC: *"I approve the zero-cost direction in Revision 3, subject to four final engineering clarifications"* and *"Wait for my final approval before starting S0."* <br>3. No later owner text was found that approves the rev 3.1 text as a whole or this line specifically. <br>**Status:** a rule from a presented revision whose direction was approved. Its restoration needs **Q-02**. The status was **not** raised to OWNER DECISION. | MP-14, BR-11, ZC-DIS |
| C1-b | Additional token rules: sent only to `api.github.com`; never logged; a test that proves both | **Not in rev 3.1.** Rev 3.1 lists `api.github.com` only as a discovery allowlist host. V4-PROPOSED → **Q-03** | MP-14 |
| C3-a | Personal-scope evaluation, token and security results stored only in `personal.db`; `catalog.db` rejects them | Applies K6 / AP-3; mechanism V4-PROPOSED → **Q-04** | AP-3, PC-3 |
| C3-c | No personal data to any local model runtime before its network behavior is verified; bound to 127.0.0.1; enabled by the user | Applies K6 / OLL; generalization to all local runtimes V4-PROPOSED → **Q-05** | K6, ZC-BEH |
| M6 | Precedence rule: safety, accuracy and current explicit instructions override learned preferences | **REQ**, verbatim source: PC-2 *"Do not apply learned preferences when they conflict with safety, accuracy, or the user's current explicit instructions."* Only its placement in v4 needs **Q-06** | PC-2 |
| M4 | Re-label inferred details in v4 §2.3, §8.4, §12, §17 as V4-PROPOSED | Applies R-d → **Q-09** | — |
| M7-a | Traceability-only corrections: MP-2, MP-3, MP-11, MP-15, MP-16, GN-C, AP-3, PC-2 (mapping text; no status change) | V4-PROPOSED → **Q-07** | as listed |
| M7-b | Status change: MP-8 from "covered" to **P (partial)** with a declared limit | V4-PROPOSED; separate because it changes a requirement's status → **Q-08** | MP-8 |
| Minor-doc | Stale wording; ADR duplication; §12 reference; S9/S12 mapping text | Documentation only, V4-PROPOSED → **Q-10** | v4 audit report |
| Minor-beh | Audit minors 4, 6, 8, 9: exec bit on activation; calibration of the re-identification gate; MP-5 API-key rule; AP-5 trigger. (Minor 5, the "free" container claim in CU-2, is handled as Q-12.CU-2.) | Each has behavior. V4-PROPOSED; each is a separate item **Q-11a, Q-11b, Q-11c, Q-11d** (§5.1), and each may stay pending | v4 audit report |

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

| ID | Proposal | Status | Basis |
|---|---|---|---|
| **INV** | Shared **File Inventory Engine** with an **immutable local snapshot**: one deterministic manifest of every entry in a skill, consumed independently by fingerprinting and scanning (§2.1) | PROPOSED (new) | owner reviews 2026-11-26; MP-4, GN-E |
| **OPEN-T** | Skill identity = `content_hash` + `security_manifest_hash`, both computed only from inventory fields (§2.2) | PROPOSED (new) | professional review B.2-1, P0-1 |
| **SEC-SCAN** | Full recursive scanning of the snapshot, fail-closed, with a separate exception state, no generic override and pre-activation revalidation (§2.3). Blocking findings can never be excepted or overridden. | PROPOSED (new); the requirement itself is REQ (MP-4, GN-E) | professional review B.2-2, P0-2 |
| **OPEN-R** | Release sequencing R0–R3 (§2.4); alternatives **R-SEQ-1** (recommended) and **R-SEQ-2** | PROPOSED (new) | professional review §M |
| **OPEN-D** | Split into **OPEN-D1** (one canonical decision register) and **OPEN-D2** (permanent retention and immutable status of historical documents) | PROPOSED (new) | professional review §D, B.2-9 |
| **OPEN-UI** | Split into **OPEN-UI1** (approvals CLI-only) and **OPEN-UI2** (dashboard read-only until its security design is verified). Tension with MP-12 "manage" actions: write actions are sequenced to the CLI, not removed. | PROPOSED (new) | professional review §E, G.4 |

> In v2, the identifiers **R-b** and **R-c** were reused for OPEN-R alternatives. That collided with the owner decisions R-b and R-c in §1.2. They are renamed **R-SEQ-1** and **R-SEQ-2**. §1.2 R-b and R-c are unchanged.

### 2.1 INV — File Inventory Engine and immutable snapshot

**Architecture.** The inventory is the only component that reads a skill source.
- It copies every non-excluded regular file **once** into REALITY OS's local, content-addressed **snapshot store**, and writes one **manifest**.
- The **fingerprint engine** (OPEN-T) and the **security scanner** (SEC-SCAN) each read that manifest and the snapshot independently. Neither calls the other, and neither depends on the other's result.
- The results are joined only at the activation gate (S11-G / S11-P), which requires both for the **same `manifest_id`**.

```
source (local dir | remote tree) ──► INV ──► snapshot store (blobs named by SHA-256) + manifest (manifest_id)
                                              ├──► fingerprint engine ──► content_hash, security_manifest_hash
                                              └──► security scanner   ──► scan state + coverage record
activation gate: same manifest_id + inventory COMPLETE + identity + scan state ADMISSIBLE or ADMISSIBLE_WITH_EXCEPTION
                 + approvals bound to the identity + pre-activation revalidation + post-write verification
```

#### 2.1.1 Canonical inventory entry schema (single source of every field)

Every field used by OPEN-T (§2.2) or SEC-SCAN (§2.3) is defined here and nowhere else.

| # | Field | Measured how | May be `unavailable`? | Effect if unavailable |
|---|---|---|---|---|
| F1 | `path` | Relative path, `/` separators, Unicode NFC | Never | — |
| F2 | `path_raw` | The original name bytes. Local: from the directory walk. Remote: from the Git tree. Must be valid UTF-8, or the skill is REJECTED. | Never | — |
| F3 | `type` | `regular` / `directory` / `symlink` / `other`. Local: `lstat`, links never followed. Remote: Git mode `100644`/`100755` = regular, `040000` = directory, `120000` = symlink, `160000` (submodule) = other. | Never | — |
| F4 | `size` | Local: `lstat` size, checked against the number of bytes copied. Remote: the length of the fetched blob. | No | the file counts as not read → inventory **INCOMPLETE** |
| F5 | `sha256` | Computed by REALITY OS while copying the bytes into the snapshot store | No | **INCOMPLETE** |
| F6 | `git_blob_sha` | Remote only, from the Git tree; checked against the fetched bytes (a mismatch → INCOMPLETE) | Yes, for local sources | none (provenance only) |
| F7 | `mode_observed` | Local: `lstat` mode, as exec bits (user / group / other) plus the setuid, setgid and sticky bits | Yes: always for remote sources; for local sources on filesystems that do not keep POSIX modes (exFAT, FAT, NTFS), or of an unknown filesystem type (checked with `statfs`) | see §2.2 rule T-U |
| F8 | `mode_source` | Remote: the Git mode (`100644` / `100755`) | Yes, for local sources without Git metadata | see §2.2 rule T-U |
| F9 | `link_count` | Local: `lstat` `st_nlink` for regular files | Yes: always for remote sources (Git has no hard links); for local sources on the filesystems listed in F7 | see rule I-L below |
| F10 | `excluded` | `true` only when one of rules X1–X4 matches (§2.1.3) | Never | — |
| F11 | `exclusion_rule` | `X1` / `X2` / `X3` / `X4`, or empty | Never | — |

- **Directories** are entries (F1–F3, F10–F11 only). Directories are not hashed for content, but they are listed, including empty ones.
- **Ordering:** entries are sorted by the UTF-8 bytes of F1.
- **`manifest_id`** = SHA-256 over the canonical serialization of all entries, with all fields F1–F11.

#### 2.1.2 Inventory rules and states

| Rule | Proposed (V4-PROPOSED) |
|---|---|
| Order of checks | 1. path validity; 2. type; 3. collisions; 4. exclusions. Exclusions never rescue an entry rejected by checks 1–3. |
| I-P path validity → REJECTED | absolute path; `..`; empty segment; backslash; NUL or control characters; invalid UTF-8 |
| I-T type → REJECTED | `symlink` (any name, including an excluded name); `other` (FIFO, socket, device, submodule); setuid, setgid or sticky bit in F7 |
| I-C collisions → REJECTED | two entries equal after NFC; two entries equal after NFC + `casefold()`; a file and a directory with the same normalized path |
| **I-L link count** | `link_count` > 1 on a local source → **REJECTED** (a hard link can share bytes with a file outside the skill tree). `unavailable` → allowed and recorded. |
| Remote enumeration | Recursive Git tree listing. If the API reports `truncated`, the inventory is **INCOMPLETE**. |
| Local enumeration | Recursive walk with `lstat`, every depth, including dot-files |
| States | **COMPLETE** (every non-excluded regular file copied and hashed); **INCOMPLETE** (any file not fetched, unreadable, a size or digest mismatch, or a truncated tree); **REJECTED** (rules I-P, I-T, I-C, I-L) |

#### 2.1.3 Exclusions (closed list)

The list is **closed**. It is a constant in the S1 policy. A test asserts the exact set. No configuration, user setting or skill file can add a pattern. Any new pattern requires a new, separately approved item.

| Rule | Exact match | Recursive behavior | Why it is safe not to scan it |
|---|---|---|---|
| **X1** | basename begins with the two bytes `._` (case-sensitive), entry type `regular` | any depth | It is never copied into an agent directory or the snapshot store, and REALITY OS never reads it. An agent can therefore never load it. It is listed in the manifest, so reviewers can see it. |
| **X2** | basename exactly `.DS_Store` (case-sensitive), type `regular` | any depth | same as X1 |
| **X3** | basename exactly `Thumbs.db` (case-sensitive), type `regular` | any depth | same as X1 |
| **X4** | an entry whose basename is exactly `.git`, either a directory or a regular file | any depth. A `.git` directory is listed as **one** entry, and its contents are **not enumerated**. This is the only non-enumerated subtree. | Version-control metadata. Never copied, never read, never reaches an agent. |

- **Only exact names match:** `thumbs.db`, `.DS_STORE` and a directory named `._x` are **not** excluded; they are inventoried and scanned.
- A symlink with an excluded name is REJECTED (I-T), not excluded.
- **Excluded entries are never copied** into an agent directory or into the snapshot store. Post-write verification (§2.3 rule S-W) also checks that no excluded name is present at the destination.

#### 2.1.4 Immutable snapshot

| Rule | Proposed |
|---|---|
| Store | Local and content-addressed: each blob is named by its SHA-256, created exclusively, never rewritten, and set read-only where the filesystem supports it |
| Immutability guarantee | It does not rely on file permissions (exFAT has none). Every read **re-verifies the digest against the blob's name and the manifest**. |
| Scanner input | The scanner reads only snapshot blobs, never the source |
| **Digest before and after scanning** | Before scanning each file, the scanner recomputes its SHA-256 and compares it with F5. After scanning, it recomputes it again. Any mismatch **invalidates the whole scan** → **NOT_SCANNED**, and the incident is recorded. |
| Activation input | Activation copies only from the snapshot (pre-activation revalidation and post-write verification, §2.3) |
| Cost | Local disk only; zero-cost |

**Effects on the two consumers** (each decides independently):

| Inventory condition | Fingerprint engine | Security scanner |
|---|---|---|
| COMPLETE | computes `content_hash` and `security_manifest_hash` | scans every non-excluded regular file in the snapshot |
| INCOMPLETE | **UNIDENTIFIED**: no approval can bind | **NOT_SCANNED** |
| REJECTED | UNIDENTIFIED | not scanned; the skill state is **REJECTED** and cannot be excepted |
| new `manifest_id` | new identity; approvals bound to the old one → **APPROVAL_INVALIDATED** | the previous scan does not apply → **NOT_SCANNED** |

### 2.2 OPEN-T — content identity and security manifest

All inputs are inventory fields (§2.1.1). Portable identity and security metadata are separate. Portability never weakens security: an `unavailable` value is recorded as `unavailable`, never as "safe".

| Element | Computed from | Purpose |
|---|---|---|
| `content_hash` | For each non-excluded `regular` entry, in manifest order: F1, NUL, F4, NUL, the snapshot bytes (whose digest = F5). Raw bytes, no newline normalization. | Portable identity |
| `security_manifest` | For **every** entry: F1, F3, F7, F8, F9, F10, F11 | All security-relevant metadata |
| `security_manifest_hash` | SHA-256 over the canonical `security_manifest` | Detects metadata changes |
| Skill identity | the pair (`content_hash`, `security_manifest_hash`) | What approvals bind to |

| Rule | Proposed |
|---|---|
| T-S symlinks | Rejected by I-T; never resolved or hashed |
| T-C collisions | Rejected by I-C |
| **T-U unavailable modes** | If F7 is unavailable and F8 is available, the security evaluation uses F8. If both are unavailable, every file is treated as **possibly executable**: script rules apply to every text file, and no "keep executable" grant can be given. Approvals stay valid, with "mode unknown" recorded. |
| T-M metadata change | Any change in F3, F7, F8, F9, F10 or F11, including known → `unavailable` or the reverse, changes `security_manifest_hash` → security re-evaluation and **APPROVAL_INVALIDATED** |
| T-K stability | Approvals bind to the snapshot's stored manifest, not to a re-observation of the store's own filesystem. Moving REALITY OS's data between drives therefore does not change identities. |
| T-P provenance | The upstream Git tree SHA is stored as evidence only, never as identity |

**Comparison of options**

| Criterion | O1 SKILL.md blob SHA (prototype) | O2 content hash only | **O2+SM (recommended)** | O3 content hash incl. exec bit | O4 upstream Git tree SHA |
|---|---|---|---|---|---|
| Nested files | ✗ | ✓ | ✓ | ✓ | ✓ |
| Exec permissions | ✗ | ✗ | ✓ F7 / F8 in the security manifest; rule T-U | ✓ in identity | ✓ (Git mode) |
| Hard links | ✗ | ✗ | ✓ F9; rule I-L | ✗ | n/a |
| Portability | ✓ | ✓ | ✓ (T-K) | ✗ | local copies not computable |
| Symlinks | ✗ | rejected | rejected | rejected | target string hashed |
| Path collisions | ✗ | ✗ | rejected | ✗ | ✗ |
| Exclusions | n/a | 4 names | X1–X4, exact, closed | 4 names | none |
| Deterministic | ✓ | ✓ | ✓ | ✗ | upstream only |
| Approval invalidation | ✗ bypass | content only | content **or** metadata | content or mode | upstream only |

#### 2.2.1 Migration, invalidation, rescanning, states, audit, rollback

| Topic | Proposed |
|---|---|
| Migration | The prototype `blob_sha` identity is replaced. Each existing record → **IDENTITY_UPGRADE_REQUIRED**; then inventory, snapshot, identity and scan are produced. |
| Approval invalidation | No approval, grant (A1), exception (§2.3) or classification (A3) is carried over. Each must be given again against the new identity. |
| Rescanning | Every migrated skill is fully rescanned before it can leave the inactive state |
| Already-activated copies | Not deleted automatically. They are reported as "unverified under the new identity" until re-approved; the user decides. |
| Audit history | Append-only records: old identity, new identity, reason (`identity-scheme-migration`, `content-change`, `metadata-change`, `scan-invalidated`), date, previous approval reference. Old approvals are marked *superseded*, never erased. |
| Rollback | A backup of the database files is taken before migration. Rollback restores the backup and the previous code version. Approvals never transfer between schemes in either direction. |

### 2.3 SEC-SCAN — complete scanning, exceptions and safeguards

- **Basis (REQ):** MP-4 *"Hidden instructions in references"*, *"Dangerous scripts"*; GN-E *"Static security analysis … Script inspection"*.
- **Mechanism:** V4-PROPOSED.

**Scan states (single list, used everywhere in this document)**

| State | Condition | Activatable? |
|---|---|---|
| NOT_SCANNED | no valid scan for the current `manifest_id` (never scanned, inventory INCOMPLETE, digest mismatch, change after scan, revalidation failure) | No |
| **BLOCKED** | at least one blocking finding in any scanned file | **No. Cannot be excepted or overridden.** Only a content change, followed by a new scan, can leave it. |
| NEEDS_APPROVAL | 100% of scannable files scanned with no blocking finding, but ≥1 unscannable file without a valid exception | No |
| **ADMISSIBLE** | **100%** of non-excluded regular files scanned; no blocking finding; no unscannable file | Yes, after the remaining gates |
| **ADMISSIBLE_WITH_EXCEPTION** | every scannable file scanned with no blocking finding; **every** unscannable file covered by a valid file exception | Yes, with the restrictions below |

This resolves the v3 contradiction. ADMISSIBLE always means 100% coverage. Unscannable files lead only to NEEDS_APPROVAL or ADMISSIBLE_WITH_EXCEPTION, never to ADMISSIBLE.

| Rule | Proposed |
|---|---|
| S-1 scope | Every non-excluded regular file in the snapshot, at every depth |
| S-2 text files | Full content scanned by all A- rules |
| S-3 unscannable | Binary, larger than the size limit, or a decode error: recorded with the reason in the coverage record |
| S-4 coverage record | Every entry with: scanned / unscannable (reason) / excluded (rule); bound to `manifest_id` |
| **S-B blocking findings** | **Never excepted, never overridden, never downgraded.** No approval item, flag or exception can change this. |
| **S-G no generic override** | No "ignore warnings", "force", blanket flag or configuration value can activate a NOT_SCANNED, BLOCKED or NEEDS_APPROVAL skill |
| **S-E file exception** | Only for an **unscannable** file. Explicit owner authorization at **Level 4**, given in the CLI (OPEN-UI1), per file, after the file list and the reasons are shown and a per-file confirmation is typed. |
| S-E evidence | Recorded in the append-only audit log: skill identity pair, F1, F5, unscannable reason, the owner's written reason, date |
| S-E validity | Void on any change to that file's F5 or to the skill identity. Never automatic. Never inherited by another version. |
| **S-X restriction (scripts)** | No exception for any file under `scripts/`: such a skill stays NEEDS_APPROVAL. Proposed; separate item **Q-S7**. |
| **ADMISSIBLE_WITH_EXCEPTION restrictions** | (1) never eligible for L3 autonomous promotion (P1–P9); (2) never added by automatic curation (S13); (3) never exported by the contribution exporter (S15b); (4) shown with a permanent "exception" label in the library, the health report and the activation output; (5) all other gates still apply |
| **S-V pre-activation revalidation** | Activation copies only from the snapshot. Immediately before writing, every blob's digest is re-verified against the manifest, and the `manifest_id` against the scanned one. Any mismatch aborts the activation: the outcome REVALIDATION_FAILED is recorded, and the state becomes NOT_SCANNED. |
| **S-W post-write verification** | After writing, the destination is inventoried and its file digests are compared with the manifest. It must also contain no excluded name and no exec bit unless granted (Q-11a). A mismatch rolls back that write. |
| **S-C change after scan** | Any change → new `manifest_id` → NOT_SCANNED. Approvals → APPROVAL_INVALIDATED (§2.2 T-M), and exceptions become void. |
| **S-D digest checks during the scan** | §2.1.4: before and after each file; a mismatch → NOT_SCANNED |
| Tests | nested injection in `references/a/b/c.md`; truncated tree → NOT_SCANNED; binary asset → NEEDS_APPROVAL; exception → ADMISSIBLE_WITH_EXCEPTION; exception void after the file changes; blocking finding plus an exception attempt → still BLOCKED; generic override rejected; snapshot blob altered during the scan → NOT_SCANNED; file swapped between scan and activation → abort; symlink, NFC or case collision, hard link → REJECTED; `.DS_STORE` scanned, `.DS_Store` excluded and absent at the destination |

**Activation-blocking states (complete list):**
- Inventory: INCOMPLETE, REJECTED.
- Identity: UNIDENTIFIED, IDENTITY_UPGRADE_REQUIRED.
- Scan: NOT_SCANNED, BLOCKED, NEEDS_APPROVAL.
- Approval: APPROVAL_INVALIDATED.

REVALIDATION_FAILED is an activation **outcome** that sets NOT_SCANNED.

### 2.4 OPEN-R — release sequencing

**Invariants (both alternatives):**
- AP-1…12, AP-FO, PC-1…8 stay **mandatory** with full scope; none is removed, split off or weakened.
- Traceability and acceptance criteria are unchanged.
- v2 is complete only when R0–R3 are all accepted.

**Dependency changes required by any release plan** (each is a separate approval item):

| Item | Change | Why |
|---|---|---|
| Q-R1 | Split S11 into **S11-G** (admission and activation of class-G imported skills; no personal data; depends on S2, S4, S6, S7, S0b) and **S11-P** (activation paths involving personal skills; depends on S11-G, S9a, S9d, S0b). Rewire the dependents: S14 ← S11-G; S13 ← S11-G, S11-P; S15 ← S11-G, S11-P. | v4 has S11 ← S9a, so S11 could not ship before S9a |
| Q-R4 | Split S15c into **S15c-1** (essential docs; depends on S1) and **S15c-2** (the rest; depends on S15, S15c-1); S16b ← S15c-1 | v4 / CU-8 inferred: S15c ← S15. **Alternative to Q-12.CU-8:** approving one rejects the other. |
| Q-R5 (optional) | Early read-only dashboard S15-RO in R2 (depends on S3, S6, S7, S8) | v4 has S15 ← S4–S14. Without Q-R5, no dashboard before R3. |

**S11-P safeguard.** S11-P cannot activate a personal skill before S9a and S9d exist:
- it depends on both (graph check below);
- at runtime it refuses any personal-origin version without a passed S9d gate record for that exact identity pair;
- test: activation of a P-class version without a gate record → refused.

**Release map (R-SEQ-1, recommended)**

| Release | Stages | Requirements completed (C) or advanced (A) | Depends on | Acceptance | Usable at the end |
|---|---|---|---|---|---|
| **R0 Foundation** | S0b; S1 (policy: P/G, L1–L4, P1–P9, forbidden categories, K6 boundary, exclusion constant; `net.py`); S2; S3 (catalog, migrations, profile layout, `ProfileHandle`); INV, snapshot, OPEN-T and SEC-SCAN cores | C: ZC-*, MP-14. A: MP-4, GN-E, BR-11, AP-3, PC-3, PC-7 (structure, isolation T1–T2), AP-7 (definitions), AP-10 | S0 | S1–S3 criteria; socket guard; isolation T1–T2; every test in §2.1–§2.3 | validator CLI only |
| **R1 Safe Skills Toolkit** | S4; S5; SK batch 1; **S6** (personal relevance = `null` until S9a, per A4b); S7; S8; **S11-G**; S15c-1 and S16b (if Q-R4); agent targets per Q-R3 | C: MP-5, MP-6, P0 items of MP-16. A: BR-4, BR-5, BR-12, MP-8, MP-13, GN-A…D | R0; Q-R1; **M3 for the public release step only** | SK passes all 37 rules; activation only in ADMISSIBLE / ADMISSIBLE_WITH_EXCEPTION with identity and approvals | install, discover, scan and activate class-G skills safely; health report |
| **R2 Intelligence + personal P1** | **S9a**; S10; S12c; S14 (with S11-G only); more SK batches; more agents after S0b; S15-RO (if Q-R5) | C: MP-10 (A4b), **MP-16 P1 items**. A: AP-1, PC-1 (explicit and confirmed, K5), PC-2 (local, CU-3), PC-4 and AP-9 (controls), PC-6, PC-7 (multi-user tests) | R1 | proposal §9 tests for S9a; C3-a; K6 (owner decision R-c) tests | personal interest profiles and personalized matching, local only |
| **R3 Personal evolution** | S9b; S9c; **S9d**; **S11-P**; S12a; S12b; S13; S15; S15b; S15c-2 (or S15c, if Q-12.CU-8); S16 | C: AP-1…12, AP-FO, PC-1…8 (all), MP-12, MP-16 P2/P3 | R2 | P1–P9 rejection tests; S9d fixtures; hook consent and revoke; K7 de-dup; S11-P refusal test | full personal evolution; voluntary contribution export |

**Consequences of each alternative**

| Element | R-SEQ-1 (recommended) | R-SEQ-2 |
|---|---|---|
| S9a | R2 | R3 |
| S11-G | R1 | R1 |
| S11-P | R3 (after S9a and S9d) | R3 (after S9a and S9d) |
| S14 | R2 (needs S9a) | **R3** (moved, because S14 ← S9a) |
| S12c | R2 | **R3** (moved, so that no P2 item ships before P1) |
| S9d | R3 | R3 |
| S6 personal relevance | `null` in R1; computed from R2 | `null` in R1–R2; computed from R3 |
| MP-16 | P0 by R1; all P1 by R2; P2 from R2 (same release as P1) | P0 by R1; P1 and P2 both in R3. **The order is preserved** because no P2 item precedes P1. P1 arrives one release later, and R2 is thinner (S10, SK batches). |
| AP / PC | mandatory and full scope; complete in R3 | same; complete in R3 |

> **Correction of v3:** v3 said R-SEQ-2 needs an owner override of MP-16. That holds only if S12c stays in R2. With S12c and S14 moved to R3 as above, no override is needed. The difference between the alternatives is **timing** of P1 personal items, not priority or scope.

**Dependency graph check (2026-11-26):**
- 30 stage nodes, using the v4 dependencies plus Q-R1, Q-R4 and the Q-12.A4 / A7 dependencies.
- The graph is **acyclic**.
- No stage depends on a stage in a later release, under **both** R-SEQ-1 and R-SEQ-2.
- S11-P depends on S9a and S9d in both.

---

## 3. Open item

| ID | Item | Status |
|---|---|---|
| **M3** | Remote repository: public, private, or none | **OPEN**. Depends on it: CI execution, a real Python 3.10 CI run, the S16b release step, GitHub Pages. No approval item below decides M3. |

---

## 4. Unresolved conflicts, omissions, dependencies and duplications

| # | Type | Finding | Where |
|---|---|---|---|
| U1 | Pending approval | The **PRESENTED FORMS** of K1–K7, the P1–P9 text, the K5 thresholds and the P/G gate: pending since FINAL; they stay pending | FINAL §0, v4 §1 |
| U2 | Contradiction (labeling) | v4 still labels inferred details as owner decisions → Q-09 | v4 §2.3, §8.4, §12, §17 |
| U3 | Omission | FINAL lacks CU-1…CU-11 and A1–A7b; the matrix shows everything "awaiting approval" | FINAL, matrix |
| U4 | Omission | v4 lacks A1–A7b, C1, C3, M6, INV and the OPEN items | v4 |
| U5 | Security omission | Full-tree scanning required by MP-4 / GN-E → SEC-SCAN | §2.3 |
| U6 | Dependency | R1's public release step and CI depend on M3 | §2.4, §3 |
| U7 | Dependency | INV and OPEN-T must be decided before S3 and S11 | §2.1, §2.2 |
| U8 | Tension | OPEN-UI vs MP-12 "manage" actions (sequencing, not removal) | §2 |
| U9 | Conflict (resolved by either alternative) | MP-16 order is preserved by R-SEQ-1, and by R-SEQ-2 as corrected | §2.4 |
| U10 | Duplication | Decisions recorded in 5 places → OPEN-D1 | docs/architecture |
| U11 | Outdated document | The handover report says "17 gate codes" | handover |
| U12 | Unverified facts | Copilot profile; [DOC-summary] hook fields; inferred skill signals; Ollama / OSV / Pages / HF terms; Antigravity refs/assets; Python 3.10 runtime | v4 §19 |
| U13 | Dependency conflict | v4 S11 ← S9a, S14 ← S9a, S15 ← S4–S14 and S15c ← S15 conflict with an early R1 → Q-R1, Q-R4, Q-R5 | §2.4 |
| U14 | Evidence gap | No owner text approves rev 3.1 as a whole; C1-a stays "for approval" | §1.6 |
| U15 | Open security choice | No exceptions under `scripts/` → Q-S7 | §2.3 |
| U16 (new) | Missing dependency | S9d's own dependency was never stated anywhere; proposed S9d ← S9a → Q-12.A4-5 | §2.4 |
| U17 (new) | Missing dependency | S12c's dependencies were never stated; proposed S12c ← S3, S8 → Q-12.A7-1 | §2.4 |
| U18 (new) | Open security choice | Hard links (`link_count` > 1) on local sources → REJECTED (Q-INV-L); the alternative is NEEDS_APPROVAL | §2.1.2 |

---

## 5. Approval table (final review revision)

**Rules for this table:**
- Each item approves **only** its stated scope.
- No item approves another item, a PRESENTED FORM, an inferred detail, an unlisted dependency or M3.
- "Depends on" means the item cannot take effect unless the listed item is approved.
- "Alternative to" means that approving one item rejects the other.
- Items may be approved, modified, rejected or left pending one by one.

### 5.1 Register and corrections

| ID | Scope (exactly what is approved) | NOT included | Depends on | Consequence |
|---|---|---|---|---|
| **Q-01** | The OWNER DECISION rows of §1.1–§1.5 are an accurate record | inferred-detail columns; PRESENTED FORMS; §1.6–§1.8; §2 | — | The record becomes the reference for the corrected v4 |
| **Q-02** | C1-a: *"Stored only in an environment variable, never written to disk by REALITY OS."* restored to v4 | C1-b; any test | — | An approved token-storage rule |
| **Q-03** | C1-b: the token is sent only to `api.github.com`, never logged, with a test | C1-a | — | A new rule and test |
| **Q-04** | C3-a: personal-scope results only in `personal.db`; `catalog.db` rejects them | other K6 mechanisms | — | Schema rule and rejection test |
| **Q-05** | C3-c: no personal data to any local model runtime until its network behavior is verified; 127.0.0.1 only; user-enabled | enabling any runtime | — | Applies to every local runtime |
| **Q-06** | M6: PC-2's precedence sentence placed verbatim in v4 | any mechanism | — | Requirement text in the plan |
| **Q-07** | M7-a: traceability text corrections (MP-2, MP-3, MP-11, MP-15, MP-16, GN-C, AP-3, PC-2) | any status change | — | Matrix text corrected |
| **Q-08** | M7-b: MP-8 status → P (partial) with a declared limit | other statuses | — | MP-8 reported as partial |
| **Q-09** | M4: inferred details in v4 re-labeled V4-PROPOSED | approving those details | — | Labels only |
| **Q-10** | Minor-doc: (1) update the stale wording in v4 §0.1, §18, §20, §21 V4-14 and §22; (2) ADR-0011…0018 kept only as an S1 deliverable; (3) state "S9 = S9a+S9b+S9c+S9d; S12 = S12a+S12b+S12c"; (4) v4 §12 refers only to the new §12 | any behavior | — | Text fixes only |
| **Q-11a** | *"Activation never adds execute permission to any file. Making a script executable is a separate Level-4 grant, per file, recorded in the audit log."* | — | — | Activated scripts are not executable until granted; post-write verification (S-W) checks this |
| **Q-11b** | *"The rare-words rule of the S9d re-identification gate is labelled 'needs calibration'. S9d is accepted only with a measured blocking rate on a fixed sample set; the acceptable rate is set by the owner at S9d."* | any number for the rate | — | S9d cannot be accepted without calibration evidence |
| **Q-11c** | MP-5 restated verbatim in v4 §6: *"Do not require users to provide API keys simply to use the basic skills directory."*, with a test that the directory works with no key | — | — | No key is ever required for the basic directory |
| **Q-11d** | *"'After meaningful user activity' (AP-5) means a new event in the local observation spool or a change in the skill library, processed within the configured budget. Nothing else starts a run. Pause and disable controls are unchanged."* | the budget values | — | Defines when background evolution runs |

### 5.2 Inferred details (one item each; no wildcard)

| ID | Inferred detail (V4-PROPOSED) | Source row | Depends on / relation | Consequence |
|---|---|---|---|---|
| **Q-12.S0-16** | The integration text of the 16 S0 corrections in v4 | §1.1 S0-16 | — | That text becomes approved |
| **Q-12.CU-1** | The Copilot hook adapter is built only after S0b confirms that hooks exist | §1.4 CU-1 | — | No Copilot observation before S0b evidence |
| **Q-12.CU-2** | Any "free" container runtime is labelled UNVERIFIED (audit Minor 5) | §1.4 CU-2 | — | No cost claim without evidence |
| *(none)* | CU-5 "content defined by A2": already settled by owner decision A2; no item needed | §1.4 CU-5 | — | — |
| **Q-12.CU-8** | v4 dependencies S15c ← S15 and S16b ← S15c | §1.4 CU-8 | **alternative to Q-R4** | Docs and release work only after the full UI (R3) |
| **Q-12.A1** | The per-permission Level-4 rule also applies to equivalent permission fields of other agents | §1.5 A1 | — | Same protection for every agent |
| **Q-12.A3-1** | The automatic "no new text" check, through P6, used to keep a T1–T3 result in class G | §1.5 A3 | — | Defines how a G result is recognized |
| **Q-12.A3-2** | Attribution of derivation (which source a derived text came from) | §1.5 A3 | — | Provenance recorded for derived text |
| **Q-12.A4-1** | S11-P ← S9d (or S11 ← S9d, if Q-R1 is not approved) | §1.5 A4 | — | No personal activation before the gate |
| **Q-12.A4-2** | S11-G and S11-P ← S0b (or S11 ← S0b, without Q-R1) | §1.5 A4 | — | Activation waits for the docs facts |
| **Q-12.A4-3** | S12b ← S9d | §1.5 A4 | — | Personal evolution after the gate |
| **Q-12.A4-4** | S15b ← S9d | §1.5 A4 | — | Export after the gate |
| **Q-12.A4-5** (new) | S9d ← S9a | U16 | — | The gate comes after the personal core |
| **Q-12.A5b** | Enforcement mechanism for A5b: dedicated types, class P, tests | §1.5 A5b | — | How the prohibition is enforced |
| **Q-12.A6** | The exact `A-` rule names | §1.5 A6 | — | Analyzer IDs fixed |
| **Q-12.A7-1** (new) | S12c ← S3, S8 | U17 | — | Knowledge-graph work after discovery |
| **Q-12.A7-2** | S12c content, including the `alternative` relation | §1.5 A7 | — | Scope of S12c |

### 5.3 Inventory, identity and scanning

| ID | Scope | NOT included | Depends on | Consequence |
|---|---|---|---|---|
| **Q-INV** | §2.1.1 schema F1–F11, §2.1.2 rules I-P, I-T, I-C and the states, and the consumer-effects table | I-L; X1–X4; the snapshot | — | One shared manifest |
| **Q-INV-L** | Rule I-L: `link_count` > 1 on a local source → REJECTED | — | Q-INV | Hard links refused (U18) |
| **Q-INV-X** | §2.1.3 exclusions X1–X4, exact and closed | any other pattern | Q-INV | A fixed exclusion set; never copied |
| **Q-S8** | §2.1.4 immutable snapshot and the digest checks before and after the scan | — | Q-INV | The scanner inspects exactly the hashed bytes |
| **Q-T1** | `content_hash` (§2.2) | — | Q-INV | Portable identity |
| **Q-T2** | `security_manifest` (F1, F3, F7–F11), its hash, and rules T-U, T-M, T-K | — | Q-INV | Metadata changes are never silent |
| **Q-T3** | Approvals, grants, exceptions and classifications bind to the identity pair; any change → APPROVAL_INVALIDATED | migration | Q-T1, Q-T2 | Approval bypass closed |
| **Q-T4** | §2.2.1 migration, states, audit and rollback | — | Q-T3 | One-time reset of all existing approvals; a code change in S1 / S3 when implementation is authorized |
| **Q-T5** | Upstream Git tree SHA stored as provenance only (T-P) | use as identity | — | Extra evidence |
| **Q-S1** | Rules S-1…S-4 (scope, text files, unscannable, coverage) | states | Q-INV, Q-S8 | Every file scanned from the snapshot |
| **Q-S2** | The scan states NOT_SCANNED, BLOCKED, NEEDS_APPROVAL, ADMISSIBLE (100% only) | ADMISSIBLE_WITH_EXCEPTION | Q-S1 | Fail-closed |
| **Q-S3** | S-B (blocking findings never excepted or overridden) and S-G (no generic override) | — | Q-S2 | No bypass of any kind |
| **Q-S6** | S-E file exception and the state ADMISSIBLE_WITH_EXCEPTION, with its 5 restrictions and its audit evidence | S-X | Q-S2, Q-S3 | Unscannable non-script files can be accepted, one by one, by the owner |
| **Q-S7** | S-X: no exception for files under `scripts/` | — | Q-S6 | Unscannable script files block activation |
| **Q-S4** | S-V pre-activation revalidation and S-W post-write verification | — | Q-S8, Q-S1 | Swap attacks fail |
| **Q-S5** | S-C: any change after a scan → NOT_SCANNED; exceptions become void | approval invalidation (that is Q-T3) | Q-INV, Q-S1 | Scans never apply to changed files |

### 5.4 Sequencing, documentation and UI

| ID | Scope | NOT included | Depends on | Consequence |
|---|---|---|---|---|
| **Q-R1** | Split S11 into S11-G / S11-P, with their dependencies and the rewiring of S13, S14 and S15 (§2.4), plus the S11-P runtime refusal and its test | release assignment | — | S11-G can ship before S9a; S11-P stays after S9a and S9d |
| **Q-R2** | Release assignment: **R-SEQ-1** or **R-SEQ-2**, exactly as in the §2.4 tables | Q-R3, Q-R4, Q-R5, M3, Q-12.* | Q-R1 | Delivery order R0–R3; AP / PC mandatory status and scope unchanged |
| **Q-R3** | R1 agent targets = Claude Code + `.agents/skills` | other agents' profiles | — | Narrower first release; CU-1 kept |
| **Q-R4** | Split S15c into S15c-1 / S15c-2; S16b ← S15c-1 | M3 | **alternative to Q-12.CU-8** | Essential docs and the release mechanism in R1; the public release still waits for M3 |
| **Q-R5** | Early read-only dashboard S15-RO in R2 | dashboard writes | Q-R2, Q-UI2 | A dashboard view before R3 |
| **Q-D1** | One canonical decision register (location and name to be proposed) | retention of other documents | — | Single source of truth |
| **Q-D2** | Standing policy: `docs/requirements/` files are immutable (from DOC-REQ) | Q-D3 | — | Requirements never edited |
| **Q-D3** | Permanent retention and immutable status of FINAL, the matrix, v4 §1/§2.3 and handover §9 (from DOC-KEEP) | Q-D2 | — | Historical documents frozen |
| **Q-UI1** | Approvals (including S-E exceptions) only in the CLI, initially | dashboard writes | — | MP-12 write actions go through the CLI |
| **Q-UI2** | Dashboard read-only until its security design is independently verified | — | — | No dashboard writes until a later approval |
| **PF** | PRESENTED FORMS (U1) | — | — | **Not requested. All stay pending** until separately approved at their stage. |
| **M3** | — | — | — | **OPEN; no decision requested** |

### 5.5 Approval-graph check

**Edges ("depends on"):**
- Q-INV → Q-INV-L, Q-INV-X, Q-S8, Q-T1, Q-T2, Q-S5;
- Q-S8 → Q-S1, Q-S4;
- Q-T1, Q-T2 → Q-T3 → Q-T4;
- Q-S1 → Q-S2 → Q-S3 → Q-S6 → Q-S7; Q-S2 → Q-S6;
- Q-S1 → Q-S4, Q-S5;
- Q-R1 → Q-R2 → Q-R5; Q-UI2 → Q-R5.

**Alternatives:** Q-R4 ↔ Q-12.CU-8.

**Result:**
- Acyclic; the edges were checked automatically on 2026-11-26.
- There is no edge between the Q-T and Q-S groups.
- Every other item has no dependency.

**Mapping from the v2 and v3 tables:**

| v2 | v3 | this revision |
|---|---|---|
| 1 | Q-01 | Q-01 |
| 2 | Q-02…Q-11 | Q-02…Q-10; Q-11a, b, c, d enumerated |
| 3 | Q-12.x | Q-12.S0-16 … Q-12.A7-2 (17 items) |
| 4 | Q-R1…Q-R4 | Q-R1…Q-R5 |
| 5 | Q-D1…Q-D3 | unchanged |
| 6 | Q-INV, Q-INV-S/C/X, Q-T1…T5 | Q-INV (now includes I-T and I-C), Q-INV-L (new), Q-INV-X, Q-T1…T5 |
| 7 | Q-UI1, Q-UI2 | unchanged |
| 8 | Q-S1…Q-S5 | Q-S1…Q-S8 (Q-S3 narrowed; Q-S6, Q-S7, Q-S8 new) |
| 9 | PF | PF |

After approval, the corrected v4 will be prepared as a separate file, and its diff will be shown before anything else changes.

---

## 6. Verification and consistency audit (2026-11-26)

| Check | Result |
|---|---|
| §0–§1.5, §1.7, §1.8 | Byte-identical to v3. The only edit in §1 is the §1.6 Minor-beh row (see §7). |
| R-b and R-c (§1.2) | Unchanged; R-SEQ-1/2 used for the alternatives |
| Identifier reuse | Q-INV-S and Q-INV-C (v3) were retired; their rules moved into Q-INV. No retired ID is reused. Q-12.A4-1…5 replaces the A4 wording, so no ID looks like owner decision A4b. |
| Fields | Every field used in §2.2 and §2.3 (F1–F11) is defined in §2.1.1; `link_count` = F9 |
| States | One list per layer: inventory (§2.1.2), scan (§2.3), identity and approval (§2.2.1, §2.3); the activation-blocking list is complete |
| Dependencies | Stage graph acyclic; no later-release dependency under either alternative; S11-P ← S9a, S9d |
| Approval graph | Acyclic; one declared alternative pair; no Q-T ↔ Q-S edge |
| Wildcards | None (Q-11 and Q-12 fully enumerated) |
| AP / PC | Mandatory and full scope under both alternatives; all complete in R3 |
| Inferred details marked approved | None |
| PRESENTED FORMS | All pending |
| M3 | OPEN |

## 7. Change log of this document

- **v1** (`ca8ac7ee…`) and **v2** (`2f8c1124…`): preserved unchanged.
- **v3** (`51727bf2…`): replaced by this revision. A backup of v3 is in the session scratchpad only, not in the project.
- **This revision:**
  - §1.6 Minor-beh row aligned with Q-11a…d; Minor 5 routed to Q-12.CU-2.
  - §2.1: canonical schema F1–F11 (including F9 `link_count`); rule I-L; closed exclusions X1–X4 with exact matching; immutable snapshot with digest checks.
  - §2.2: security manifest built only from F-fields; rules T-U, T-M, T-K.
  - §2.3:
    - BLOCKED and ADMISSIBLE_WITH_EXCEPTION states; ADMISSIBLE = 100% only;
    - rules S-B and S-G (blocking findings never excepted; no generic override);
    - S-E exception evidence; S-X restriction;
    - S-V and S-W kept; S-D added.
  - §2.4:
    - S11-P safeguard; Q-R4 / Q-R5;
    - R-SEQ consequences table; v3's MP-16 claim about R-SEQ-2 corrected;
    - dependency graph check.
  - §4: U9 updated; U13 extended; U16–U18 added.
  - §5 rewritten with enumerated Q-11a–d and Q-12 items, plus new Q-INV-L, Q-S6, Q-S7, Q-S8 and Q-R5.
  - §6 consistency audit.
