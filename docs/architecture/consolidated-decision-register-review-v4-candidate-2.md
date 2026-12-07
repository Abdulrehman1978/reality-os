# REALITY OS — Consolidated Decision Register (v4 candidate 2, for review)

> **Candidate review document. Not approved.**
> - It approves nothing and converts no PRESENTED FORM, V4-PROPOSED or OPEN item into an OWNER DECISION.
> - It modifies no other file and authorizes no implementation.

| Item | Value |
|---|---|
| Date | 2026-11-26 |
| Source | `consolidated-decision-register-review-v4-candidate.md` (candidate 1), SHA-256 `9b9bbf2f6fcac9558130b00d56fe51b62061612af82d71acac18d0c11ecfa635`. Base register: v3 `923b5bce…`. **Neither modified.** |
| Preserved earlier versions | `…review.v1.md` (`ca8ac7ee…`), `…review.v2.md` (`2f8c1124…`). Not modified. |
| Scope | Corrections for the owner's six findings, plus the additional audit |

**Evidence tags used in this document**

| Tag | Meaning |
|---|---|
| **[VERIFIED-LOCAL]** | Observed by a command run on 2026-11-26 on this Mac; the command is named in the text |
| **[DOC]** | Taken from a dated documentation read (s0-baseline, 2026-11-23) or a cited source |
| **[ASSUMPTION]** | Believed but not verified; listed in §10 |
| *(no tag)* | Proposed mechanism; its status label applies |

---

## 0. Status labels

| Label | Meaning | Who can create it | Where it appears in this document |
|---|---|---|---|
| **OWNER DECISION** | Stated by the owner in writing (dated) | Only the owner | §1.1–§1.5 only, copied unchanged from v3. Elsewhere the label is used only in references to those rows. |
| **PRESENTED FORM** | Mechanism presented and recorded, not confirmed item by item | Assistant (presenting) | K1–K7 mechanisms, P1–P9 text (including P6's presented enforcement rule), K5 thresholds, P/G gate. **All pending.** |
| **V4-PROPOSED** | Implementation detail or correction proposed by the assistant within the existing v4 structure; needs approval | Assistant | §1.6 corrections; the inferred-detail columns of §1.4–§1.5 (items Q-12.*). Not used for any §2 proposal. |
| **PROPOSED (new)** | A new architecture proposal; not approved | Assistant | **The eight §2 proposals:** INV, OPEN-T, SEC-SCAN, **EXEC**, **P6-M**, OPEN-R, OPEN-D, OPEN-UI. Every rule inside §2.1–§2.6 carries the label of its parent proposal. |
| **OPEN** | Undecided; no assumption made | — | §3 (M3) and the questions in §8 |
| **REQ** | Original requirement text (74 IDs, §13) | The owner's requirement documents | quoted with the ID |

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

## 2. New architecture proposals (NOT approved) — corrected

| ID | Proposal | Status (single label) | Basis or related items (not a status) |
|---|---|---|---|
| **INV** | File Inventory Engine: safe source reading, immutable snapshot, exclusion record (§2.1) | PROPOSED (new) | MP-4, GN-E |
| **OPEN-T** | Identity = `content_hash` + `security_manifest_hash` (§2.2) | PROPOSED (new) | professional review B.2-1, P0-1 |
| **SEC-SCAN** | Full scanning, file categories, limited exception state, non-exceptable BLOCKED (§2.3) | PROPOSED (new) | requirement MP-4, GN-E (REQ) |
| **EXEC** | Execution layers and the activation / execution boundary (§2.4) | PROPOSED (new) | D-C1, CU-2, A1 (OWNER DECISIONS, unchanged) |
| **P6-M** | Enforcement method for P6 (§2.5) | PROPOSED (new) | P6 requirement (OWNER DECISION P1–P9); P6 presented text (PRESENTED FORM, unchanged) |
| **OPEN-R** | Release sequencing, R-SEQ-1 / R-SEQ-2 (§2.6) | PROPOSED (new) | professional review §M; MP-16 (REQ) |
| **OPEN-D** | OPEN-D1 / OPEN-D2 | PROPOSED (new) | professional review §D |
| **OPEN-UI** | OPEN-UI1 / OPEN-UI2 | PROPOSED (new) | professional review §E, G.4 |

The owner decisions **R-b** and **R-c** (§1.2) are unchanged; the release alternatives use the identifiers R-SEQ-1 and R-SEQ-2.

### 2.1 INV — inventory, snapshot and exclusions

#### 2.1.1 Order of processing (exclusion is decided before any content read)

1. **Enumerate metadata only.**
   - Local source: `lstat` on every entry, links never followed.
   - Remote source: the recursive Git tree listing (names, modes, blob SHAs).
   - No file content is read in this step.
2. **Classify each entry** using its name and type only, in this order:
   1. path validity (I-P);
   2. type (I-T);
   3. collisions (I-C);
   4. exclusion (X1–X4);
   5. link count (I-L).
3. **Read content only for non-excluded regular entries:** copy their bytes into the snapshot store and compute F4/F5 during the copy.
4. **Write the manifest** (non-excluded entries) and the **exclusion record** (excluded entries) separately.

This ordering is what guarantees that excluded content is **never read**.

#### 2.1.2 Canonical entry schema and field applicability

| # | Field | Measured how | Non-excluded regular | Directory | Excluded entry (X1–X4) |
|---|---|---|---|---|---|
| F1 | `path` | Relative path, `/` separators, Unicode NFC | required | required | required (in the exclusion record) |
| F2 | `path_raw` | Original name bytes; must be valid UTF-8 | required | required | required |
| F3 | `type` | Local: `lstat`. Remote: Git mode (§2.1.3) | `regular` | `directory` | `regular`, or `directory` (X4) |
| F4 | `size` | Bytes actually copied (local: also checked against `lstat`; remote: blob length) | required | n/a | **not applicable: never read** |
| F5 | `sha256` | Computed while copying into the snapshot | required | n/a | **not applicable: never read** |
| F6 | `git_blob_sha` | Remote tree; checked against the copied bytes | remote: required; local: n/a | n/a | not recorded |
| F7 | `mode_observed` | Local `lstat` mode, **only** on filesystems that keep POSIX modes (§2.1.5) | value or `unavailable` | value or `unavailable` | not recorded |
| F8 | `mode_source` | Remote Git mode `100644` / `100755` | remote: required; local: n/a | n/a | not recorded |
| F9 | `link_count` | See §2.1.4 | value, `fs-no-hardlinks`, `not-applicable-remote` or `undetermined` | n/a | not recorded |
| F10 | `excluded` | `true` only through X1–X4 | `false` | `false` | `true` |
| F11 | `exclusion_rule` | `X1`…`X4` | empty | empty | required |

**Value encoding.** Each field holds exactly one of:
- a value;
- `unavailable` (could not be measured on this source);
- `n/a` (meaningless for this entry kind);
- one of the named states of F9.

**Correction of v3:** v3 required F5 for excluded entries implicitly, because F4/F5 were "No → INCOMPLETE" for every entry, while X1–X4 said excluded entries are never read. Excluded entries now carry **only** F1, F2, F3, F10 and F11. Their identity is their **path, type and matched rule**, never their content.

#### 2.1.3 Remote Git modes

| Git mode | Meaning | F3 | Rule |
|---|---|---|---|
| `100644` | regular file | regular | — |
| `100755` | executable regular file | regular | F8 = `100755` |
| `040000` | tree | directory | — |
| `120000` | symlink | symlink | REJECTED (I-T) |
| `160000` | submodule | other | REJECTED (I-T) |

#### 2.1.4 Hard links (rule I-L, revised)

**Verified facts:**
- **[VERIFIED-LOCAL]** On this Mac, APFS reports `st_nlink = 2` for a file with one extra hard link (scratchpad test, `ln` + Python `os.lstat`).
- **[VERIFIED-LOCAL]** The My Passport volume is mounted as `exfat, local, nodev, nosuid, noowners, … fskit`, and project files report `st_nlink = 1` (`mount`, `os.lstat`).
- **[DOC]** Microsoft's file-system specification (MS-FSA product behavior) lists hard-link support for NTFS, UDFS and ReFS ≥ 3.5, and not for exFAT. The FAT family has no hard links (C++ filesystem specification note).
- **[DOC]** Python fixed `st_nlink` for `os.stat` / `os.lstat` on Windows in the 3.2 timeframe (bpo-10027). A 2020 report shows that `st_ino` can be unstable on network drives.

**Correction of v3.** v3 said `link_count` is "unavailable" on NTFS. That is **not supported** by the evidence:
- NTFS **does** support hard links;
- Windows Python reports `st_nlink`;
- on macOS, NTFS volumes are read through a driver whose link-count reporting was **not verified**.

The safety of a source is **never** inferred from link count being unavailable.

| F9 state | When | Behavior |
|---|---|---|
| a number | The filesystem supports hard links and is known to report link counts: APFS, HFS+, ext4, XFS, Btrfs and NTFS on Windows **[ASSUMPTION for all but APFS: not tested here]** | 1 → allowed; **> 1 → REJECTED** |
| `fs-no-hardlinks` | The filesystem type has no hard links (exFAT, FAT12/16/32) [DOC] | allowed; the reason is recorded |
| `not-applicable-remote` | Remote Git source: Git has no hard links, and every blob is fetched and copied independently | allowed; no hard-link risk from the source |
| `undetermined` | Unknown filesystem type, network filesystems (SMB, NFS, AFP), FUSE or FSKit drivers not in the lists above, NTFS on macOS (not verified) | **fail-closed: NEEDS_APPROVAL, reason `link-count-undetermined`.** It is not covered by the file exception (§2.3.3). The skill leaves NEEDS_APPROVAL only through a separate per-skill **Level-4 link-count acknowledgment** (item Q-INV-L-ACK; CLI, bound like S-E, invalidated by any identity change), which gives ADMISSIBLE_WITH_EXCEPTION. **OPEN Q-OPEN-4:** REJECT instead. |

- **Why fail closed.** A hard link can expose the bytes of a file that lies outside the skill tree (for example a credential file) to the snapshot and later to an agent directory. The snapshot already removes the later-change risk, because the bytes are captured once. The confidentiality risk remains.
- **Remote and local implications.**
  - Remote sources never carry hard links.
  - Local sources depend on the filesystem.
  - The owner's own drive is exFAT, so F9 there = `fs-no-hardlinks`: allowed by filesystem property, not by measurement.

#### 2.1.5 Execute bits on non-POSIX filesystems

**[VERIFIED-LOCAL]** On the exFAT drive (mounted with `noowners`), every project file reports mode `0o100700`. The owner-execute bit appears **set on all files**. The value is synthesized by the driver, not stored.

Rule:
- F7 = `unavailable` on exFAT, FAT, NTFS-on-macOS, network filesystems and unknown filesystem types.
- F7 is a value **only** on APFS, HFS+, ext4, XFS and Btrfs **[ASSUMPTION for all but APFS]**.
- Identification uses the mount's filesystem type (`statfs` `f_fstypename` on macOS) **[ASSUMPTION: the method is not yet tested]**.

#### 2.1.6 Exclusions (closed list), exclusion record, prevention

| Rule | Exact match (case-sensitive, byte-exact after NFC) | Recursive behavior | Why it is safe not to read or scan |
|---|---|---|---|
| X1 | basename starts with `._`, F3 = regular | any depth | never read, never copied to the snapshot or an agent directory, so no agent can load it |
| X2 | basename = `.DS_Store`, F3 = regular | any depth | same as X1 |
| X3 | basename = `Thumbs.db`, F3 = regular | any depth | same as X1 |
| X4 | basename = `.git`, F3 = directory or regular | any depth; a `.git` directory is **not descended** (the only non-enumerated subtree) | same as X1 |

**Rules:**
- A symlink with an excluded name → REJECTED; a directory named `._x` → not excluded.
- The list is a constant in the S1 policy, with a test asserting the exact set. No configuration can extend it, and a new pattern needs a new approval item.

**Exclusion record schema (matches the §2.1.2 "Excluded entry" column exactly):**
- One record per excluded entry, sorted by F1 bytes.
- Fields: **F1, F2, F3, F10 (= `true`), F11**.
- F4–F9 are not recorded, because they are not applicable to excluded entries.
- *Correction of candidate 1, which omitted F10.*

**The exclusion record is not part of `manifest_id`, `content_hash` or `security_manifest_hash`.**
- Reason: excluded entries cannot reach an agent. Including them would invalidate approvals whenever the operating system creates a `.DS_Store` in a **source** folder.
- **OPEN Q-OPEN-5:** include their names anyway.

**Prevention (four independent controls):**
1. The copier receives only manifest entries with F10 = `false`.
2. Snapshot blobs are addressed only by F5, so an excluded entry has no blob.
3. Activation writes only manifest paths.
4. Destination verification (S-W, §2.3.4) **rejects every extra entry, including excluded names**.

**Correction of candidate 1:** it tolerated extra X1–X4 names at the destination. Under S-W, any operating-system artifact that appears in the staging directory before verification causes a rollback (fail-closed); the activation may be retried. Artifacts that appear **after** a successful activation are drift, reported by the health check (§2.3.4), never silently ignored.

#### 2.1.7 Canonical serialization and `manifest_id`

| Element | Definition |
|---|---|
| Header | ASCII `REALITY-INV` + schema version byte `0x01` |
| Entry order | sorted by the UTF-8 bytes of F1 |
| Entry encoding | fields F1–F9 in fixed order. Each field: a tag byte (`0x00` value, `0x01` unavailable, `0x02` n/a, `0x03` named F9 state), then a 4-byte big-endian length and UTF-8 bytes. Numbers are decimal ASCII. |
| `manifest_id` | SHA-256 over header + entries (non-excluded entries only) |
| `content_hash` | SHA-256 over: ASCII `REALITY-CONTENT` + `0x01`, then for each non-excluded regular entry in order: length-prefixed F1, 8-byte big-endian F4, the F4 snapshot bytes |
| Determinism | Unicode NFC, byte ordering, length prefixes (no delimiter ambiguity) and a schema version (a format change gives new IDs, never a silent collision) |
| Verification | **Not yet executed:** a cross-platform test must show the same IDs for the same tree on macOS, Linux and Windows (§7) |

#### 2.1.8 Immutable snapshot

- Content-addressed blobs: created exclusively, never rewritten.
- **Integrity relies on digests, not permissions.** exFAT has no permission model ([VERIFIED-LOCAL] `noowners`).

| Point | Check |
|---|---|
| Scan start | every blob of the manifest re-hashed = F5 |
| Each file, before and after scanning | re-hashed = F5 |
| Scan end | every blob re-hashed = F5 |
| Any mismatch | scan invalid → **NOT_SCANNED**; incident logged |
| Pre-activation (S-V) | every blob re-hashed; `manifest_id` = scanned `manifest_id` |

**States.**
- **COMPLETE**: every non-excluded regular entry copied, with F4 and F5.
- **INCOMPLETE**: any copy or fetch failure, a size or digest mismatch, a truncated tree, or a Git blob SHA mismatch.
- **REJECTED**: I-P, I-T, I-C, or I-L with a count > 1.

#### 2.1.9 Source integrity (local) — reading between enumeration and copy

**Source integrity** = the bytes copied are the bytes of the entry that was enumerated, unchanged during the copy.
**Snapshot integrity** (§2.1.8) = the copied blobs do not change afterwards.
They are separate controls.

| Step | Rule |
|---|---|
| SI-1 directory walk | Open the skill root with `O_RDONLY \| O_DIRECTORY \| O_NOFOLLOW`. Descend **one component at a time** with `dir_fd` (`openat`-style). Each directory is opened `O_DIRECTORY \| O_NOFOLLOW` relative to its parent descriptor. On macOS, `O_NOFOLLOW_ANY` is also set. |
| SI-2 file open | `os.open(name, O_RDONLY \| O_NOFOLLOW \| O_CLOEXEC [\| O_NOFOLLOW_ANY], dir_fd=parent)`. Opening a symlink fails, so the entry is REJECTED. |
| SI-3 identity before reading | `fstat(fd)` must equal the enumeration `lstat` on: type (regular), `st_dev`, `st_ino`, `st_size`, `st_mtime_ns`, `st_nlink` (when F9 is numeric) and mode bits (when F7 is a value) |
| SI-4 copy | Read through the descriptor only; hash while writing to a **temporary** blob; count bytes |
| SI-5 identity after reading | bytes read = `st_size`; a second `fstat(fd)` and a fresh `lstat` (relative to `dir_fd`, no-follow) both equal the SI-3 values |
| SI-6 outcome | Any mismatch → **source changed during copy**: the temporary blob is deleted, the inventory is **INCOMPLETE** (reason `source-changed`), and nothing is promoted to the snapshot. On success, the temporary blob is renamed to its SHA-256 name (exclusive). |

**Evidence for SI-1, SI-2 and SI-3:**
- **[VERIFIED-LOCAL]** On this Mac (Python 3.14.7, darwin):
  - `O_NOFOLLOW` refuses a final-component symlink (`errno 62`), but **does not** refuse a symlink in an intermediate component;
  - `O_NOFOLLOW_ANY` refuses an intermediate symlink;
  - `os.open`, `os.mkdir` and `os.rename` support `dir_fd`.

  This is why SI-1 walks component by component.
- **[VERIFIED-LOCAL]** On the exFAT drive, `st_ino` values were distinct and stable across two reads in one session, and `fstat` matched `lstat` (dev, ino).

**Not verified:**
- `st_ino` stability across remounts on exFAT;
- the equivalent Windows method (reparse-point handling): **Q-OPEN-17**;
- Linux behavior.

**Remote sources (separate method):**
- The tree is fetched for a **pinned commit SHA**, never a moving branch name.
- Each blob is checked against its F6 Git blob SHA.
- A mismatch or a truncated tree → INCOMPLETE.
- No local no-follow logic applies, because Git symlinks are already rejected by mode `120000`.

### 2.2 OPEN-T — identity

| Element | Computed from |
|---|---|
| `content_hash` | §2.1.7 |
| `security_manifest` | per non-excluded entry: F1, F3, F7, F8, F9 |
| `security_manifest_hash` | SHA-256 over the same canonical encoding, restricted to those fields |
| Identity | (`content_hash`, `security_manifest_hash`) |

- **T-U** (`unavailable` F7): if F8 is known, it is used; otherwise every file is "possibly executable". This only **affects reporting and scan rules, never approval validity**, because execute bits are not a security control (§2.4).
- **T-M:** any change of F3, F7, F8 or F9 values or states → new `security_manifest_hash` → re-evaluation, **APPROVAL_INVALIDATED**.
- **T-K:** identity is computed from the snapshot's stored manifest, so moving REALITY OS data between drives does not change it.
- **T-P:** the upstream tree SHA is evidence only.
- §2.2.1 (migration, audit, rollback) is unchanged from v3, with one addition: exceptions (§2.3) are invalidated like approvals.

### 2.3 SEC-SCAN — categories, exceptions and blocking

#### 2.3.1 File categories (decided from content signatures and the extension together)

| Cat. | Files | May an agent read or interpret it? | Scanned? | If unscannable |
|---|---|---|---|---|
| **E0 executable / script** | anything under `scripts/`; a shebang (`#!`); script or executable extensions (`.sh .bash .zsh .fish .py .js .mjs .cjs .ts .rb .pl .php .ps1 .bat .cmd .exe .dll .so .dylib .jar .class .wasm`); ELF, Mach-O or PE magic | Yes: agents may run it with their own permissions (§2.4) | Yes, as text when it decodes | **BLOCKED** (`unscannable-executable`); never exceptable |
| **E1 agent-readable text** | anything that decodes as UTF-8 (or UTF-16 with a BOM): Markdown, txt, JSON, YAML, CSV, HTML, XML, **SVG** | Yes | Yes, in full | Size limit exceeded → **BLOCKED** (`unscannable-text-too-large`); never exceptable |
| **E1-D declared text that fails decoding** | text extension (`.md .txt .json .yaml .yml .csv .html .xml .svg`), but the content does not decode | Yes (as presented) | — | **BLOCKED** (`decode-failure`): possible obfuscation; never exceptable |
| **E2 documents and archives** | PDF, DOCX, XLSX, PPTX, ZIP, TAR, GZ, 7z | Yes: agents may read documents or extract archives | Not with the stdlib today | **BLOCKED** (`unscannable-document`). OPEN Q-OPEN-6: a future free local extractor. |
| **E3-F fonts** | TTF, OTF, WOFF, WOFF2, with magic and extension in agreement | Not as instructions **[ASSUMPTION]** | No (binary) | **exceptable** (S-E) |
| **E3-I raster images** | PNG, JPEG, GIF, WEBP, ICO, with magic and extension in agreement | **Yes, by multimodal agents** (text in images can be read) | No | **BLOCKED by default.** Exceptable only if the owner approves **Q-S6-IMG**. |
| **E4 unknown or mismatched** | magic not recognized, or magic ≠ extension | Unknown | No | **BLOCKED** (`unknown-format`); never exceptable |
| any | a media file above the media size cap | — | — | BLOCKED; the cap value is OPEN (Q-OPEN-7) |

**Correction of v3.** v3 allowed exceptions for any unscannable non-script file. That included text over the size limit, decode failures, documents and unknown formats, which agents may interpret. Now **only E3-F** (and E3-I, if Q-S6-IMG is approved) can be excepted.

#### 2.3.2 Scan states

| State | Condition | Activatable |
|---|---|---|
| NOT_SCANNED | no valid scan for the current `manifest_id` | No |
| **BLOCKED** | a blocking finding, **or** an unscannable file of a non-exceptable category (E0, E1, E1-D, E2, E4, E3-I without Q-S6-IMG, or above the media cap) | **No. Never exceptable or overridable.** |
| NEEDS_APPROVAL | no BLOCKED condition; ≥1 exceptable file without a valid exception; or F9 = `undetermined` | No |
| **ADMISSIBLE** | 100% of non-excluded regular files scanned, no finding that blocks, no unscannable file, F9 settled | Yes (after the other gates) |
| **ADMISSIBLE_WITH_EXCEPTION** | as ADMISSIBLE, except that every unscannable file is exceptable and covered by a valid exception, and/or F9 `undetermined` is covered by a link-count acknowledgment | Yes, with restrictions |

- **S-B:** blocking findings are never excepted, overridden or downgraded.
- **S-G:** there is no generic override ("force", "ignore", configuration or flag).

#### 2.3.3 File exception (S-E)

| Element | Rule |
|---|---|
| Eligible | E3-F only (E3-I only after Q-S6-IMG) |
| Authorization | Explicit owner action at **Level 4**, in the CLI (requires OPEN-UI1), per file, after the file, its category and the reason are shown, with a typed confirmation |
| **Binding (all required)** | skill identity pair; F1; F5; category; unscannable reason; the owner's written reason; approver (local OS account + REALITY OS profile ID **[ASSUMPTION: local identity is not strongly authenticated on a single-user machine]**); UTC date (ISO-8601); policy-manifest hash |
| Wording required in every record and display | *"Content not inspected. Accepted by the owner. This is not a safety finding."* An exception is **never** described as proof that a file is safe. |
| Void when | F5, the identity pair or the policy-manifest hash changes |
| Restrictions of ADMISSIBLE_WITH_EXCEPTION | no L3 promotion; no automatic curation (S13); no export (S15b); a permanent "exception" label; all other gates apply |

#### 2.3.4 Pre-activation and destination verification (type-aware)

**State precedence (applies before any exception or acknowledgment):**
1. any BLOCKED condition → **BLOCKED**;
2. otherwise any unresolved exceptable item or F9 `undetermined` → NEEDS_APPROVAL;
3. otherwise ADMISSIBLE_WITH_EXCEPTION, if any exception or acknowledgment is used;
4. otherwise ADMISSIBLE.

Exceptions and acknowledgments are evaluated **only** when no BLOCKED condition exists, so they can never lift BLOCKED.

**S-V (pre-activation):**
- every snapshot blob is re-hashed = F5;
- `manifest_id` = the scanned `manifest_id`.

A mismatch gives the outcome REVALIDATION_FAILED, and the state becomes NOT_SCANNED.

**S-P (destination path safety, every component):**
- The activation base (for example `~/.claude/skills`, or `<repo>/.agents/skills`) is opened **one component at a time** from a trusted anchor (the user's home directory, or the repository root) with `O_DIRECTORY | O_NOFOLLOW` (plus `O_NOFOLLOW_ANY` on macOS), as in SI-1.
- **If any component is a symlink, activation is refused.**
- This includes a base directory that the user deliberately symlinked (for example to a dotfiles repository). **OPEN Q-OPEN-15:** allow that case with an explicit Level-4 acknowledgment.

**S-W (write and verify):**
1. Create a **staging directory** with exclusive create, inside the opened base (same filesystem), with a random name.
2. Create directories (`mkdir`, `dir_fd`) and files (`O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW`, `dir_fd`) **only for manifest entries**.
3. Verify the staging tree, type-aware, walking with no-follow descriptors:

   | Entry found | Required |
   |---|---|
   | manifest directory | exists, and is a **directory** (not a symlink) |
   | manifest regular file | exists, is a **regular file**, SHA-256 = F5, and has no execute bit unless granted (Q-11a) |
   | symlink, FIFO, socket, device | **reject** |
   | any entry not in the manifest, **including X1–X4 names** | **reject** |

4. If the final skill name already exists → refuse (updates go through a separate versioned replace with rollback, v4 §14). Otherwise rename the staging directory to the final name (`rename` with `dir_fd`).
5. Re-verify the final tree as in step 3.

Any failure → remove what was written, with outcome WRITE_VERIFICATION_FAILED. The scan state is unchanged, because the snapshot is intact.

**S-H (after activation):**
- The health check re-verifies activated trees as in S-W step 3.
- Any difference, including an OS-created `.DS_Store`, is reported as **drift**. The skill is marked "unverified" in the library until the user re-activates it or accepts the drift.
- Drift is never silently ignored.

**S-C:** any change after a scan → NOT_SCANNED; approvals, exceptions and acknowledgments → invalidated.

### 2.4 EXEC — execution layers and the approval boundary

**Owner decisions, quoted as recorded (unchanged):**
- **D-C1** (§1.1): *"Trusted dev tools vs untrusted imported scripts; never auto-execute imported content."* The owner's source message says: *"Prevent automatic execution of imported scripts"* and *"Never automatically execute imported skills."*
- **CU-2** (§1.4): *"No execution in v2; isolated execution 'not provided'; P3 research item."*

**Correction of candidate 1.** Candidate 1 wrote "REALITY OS never executes imported content". That expands D-C1:
- **D-C1 forbids *automatic* execution.**
- The absence of any execution in v2 comes from **CU-2**, a separate owner decision limited to v2.
- Whether REALITY OS may ever execute imported content on explicit user authorization (after v2) is **not decided** in this register and is not proposed here.

| Layer | What it is | What it controls | What it does **not** control |
|---|---|---|---|
| X-a filesystem execute bit | a mode bit | whether `./script.sh` can be started directly | `bash script.sh`, `python script.py` and similar run regardless. On exFAT the bit is synthesized ([VERIFIED-LOCAL] `0o100700`). **It is not a security control.** |
| X-b agent or user invocation | the agent's own permission system (e.g. Claude Code `allowed-tools`; `"disableSkillShellExecution": true` [DOC s0-baseline §5.1]) | whether the agent may run a command or interpreter | enforced by the agent, not by REALITY OS |
| X-c REALITY OS | D-C1: no automatic execution of imported content. CU-2: no execution in v2. Enforcement as planned in v4 §3.2: AST test, runtime spawn guard. | REALITY OS's own process | anything an agent does after activation |

**Approval boundary (PROPOSED (new)):**
1. **Activation is not execution approval.** Activation makes files visible to every agent the path reaches, and REALITY OS cannot stop an agent that is permitted to run a script.
2. **E0 acknowledgment (Q-EXEC1).** Activating a skill with any E0 file needs a Level-4 acknowledgment, bound like S-E:
   - *"This skill contains scripts. Agents reached by this path may run them with their own permissions. REALITY OS does not automatically execute them, does not sandbox them, and has not verified them as safe."*
3. **Relationship to A1 (OWNER DECISION, unchanged).**
   - A1 approves, per permission, what the skill's `allowed-tools` requests from the agent.
   - The E0 acknowledgment records that scripts are present.
   - **Neither implies the other:** a skill with scripts and `Bash(*)` needs both, an E0 acknowledgment grants no permission, and an A1 grant does not acknowledge scripts.
   - A1's refusal rule (A1c: no overlay; inactive unless authorized) is unchanged.
4. Q-11a (execute bit = hygiene only) and Q-EXEC2 (correct the v4 §3.2 wording) are unchanged from candidate 1.

### 2.5 P6-M — behavior-preservation method for T1–T3 (A3 / P6)

**Problem (unchanged).** P6's presented enforcement (sentence multiset) contradicts duplicate removal, and literal equality cannot prove behavioral equivalence.

**Unit classes.** Every unit from M1 is either:
- an **instruction unit**; or
- a **structural link unit**: a unit generated by REALITY OS itself during a T1 move, with exactly the closed template `See [<heading of the moved section>](references/<file>.md).`

Only REALITY OS's T1 transform can emit the template. Any other unit, including a pre-existing link sentence written by the author, is an **instruction unit**.

| Step | Rule |
|---|---|
| M1 units | Parse SKILL.md and every reference file into units: sentence, list item, table row, heading text, fenced code block (atomic) |
| M2 normalization | NFC; collapse whitespace; remove Markdown markup and line wraps; normalize quote characters. Case and words are kept. Code blocks are compared byte-exact after trimming trailing whitespace. |
| **M3 set equality (instruction units only)** | Remove structural link units from the **candidate**, and only those generated by this transform. Then the set of the candidate's **instruction** units (across SKILL.md and all reference files) = the set of the original's instruction units. |
| M4 order | Within every numbered or step list, and within each original section, the relative order of instruction units is preserved |
| **M5 link validity** | Every structural link unit must satisfy all of: (a) its target is a manifest path under `references/`, a regular file, inside the skill; (b) the target contains exactly the moved section's instruction units, in order; (c) every moved section has exactly one structural link in SKILL.md, placed where the section was; (d) the link text equals the moved section's heading. A dangling, extra or misplaced link → refused. |
| M6 coverage and other gates | Instruction coverage is computed over the union of SKILL.md and reachable reference files, and must not be lower. Completeness (MP-6) not lower; P2, P3, P4, P5, P7, P8 unchanged. |
| Fallback | Any failure of M3–M5, or a reworded unit → not provable → not eligible for L3. The candidate becomes an L2 proposal needing explicit user approval, and per A3 its new derived text is class P until the S9d gate. |

**Limitation (kept).**
- M1–M5 prove that no instruction text was added, removed, reworded or reordered, and that moved text stays reachable.
- They **do not prove identical agent behavior**. A moved section is loaded only when the agent follows the link, so the timing changes. P7's deterministic scenarios cover this only partly.
- **OPEN Q-OPEN-8:** whether T1 moves stay eligible for L3 at all.

### 2.6 OPEN-R — release sequencing (corrected checks)

The v3 release map and alternatives are carried over, with these corrections.

| # | Correction |
|---|---|
| R-c1 | **Cross-agent reach of Q-R3.** Per [DOC s0-baseline §5.6]: workspace `.agents/skills/` is read by Codex, Gemini CLI, Cursor and Antigravity; `.claude/skills/` by Claude Code and Cursor. R1 as drafted reaches **five** agents. **OPEN Q-OPEN-9.** |
| R-c2 | **GitHub Copilot.** CU-1 unchanged: supported, but the profile stays **UNVERIFIED** until S0b. No R1 target includes it. |
| R-c3 | **MP-16 inside R2 (R-SEQ-1).** Q-R6: S9a accepted before S12c and S14. |
| **R-c4 (corrected)** | **Q-R5 conflicts with MP-16 under both alternatives.** The rerun stage check (§2.6.1) shows that an early read-only dashboard (S15-RO; MP-16 P3 "Advanced dashboards") in R2 precedes the P2 stages S12a, S12b and S13 under R-SEQ-1, and also S9a (P1) and S12c / S14 under R-SEQ-2. Candidate 1 said Q-R5 is valid with R-SEQ-1; **that was wrong**. Q-R5 now requires either an explicit owner override of MP-16, or an owner ruling that a read-only dashboard is not an "Advanced dashboard": **OPEN Q-OPEN-16**. |
| R-c5 | **S15c-1 in R1.** BR-7/8/9 files; not MP-16 items. CONTRIBUTING overlaps the P3 "community contribution ecosystem" only as a file. Recorded as a minor tension. |
| R-c6 | **M3** is modelled as an external node. S16b ← M3 (stage level). S16b cannot complete until M3 is decided. **This is not an approval dependency of Q-R4.** |
| R-c7 | **Inferred dependencies** (Q-12.A4-1…5, Q-12.A7-1) are included in the graph. Removing an edge cannot break a valid assignment; adding edges requires a rerun. |

#### 2.6.1 Stage DAG rerun (executed 2026-11-26)

**Method (script):**
- **Nodes:** S0, S0b, S1–S8, SK1, SK2, S9a–S9d, S10, S11-G, S11-P, S12a–S12c, S13, S14, S15, S15b, S16, S16b, S15c-1 / S15c-2 (with Q-R4) or S15c (with Q-12.CU-8), optional S15-RO (Q-R5), and **M3** as an external node.
- **Edges:** the v4 §17 dependencies, plus Q-R1 (S11 split and rewiring), Q-R4 or Q-12.CU-8, Q-12.A4-1…5, Q-12.A7-1, S16b ← M3, Q-R6 (S12c ← S9a, R-SEQ-1 only) and Q-R5.
- **Checks:**
  1. cycles;
  2. any stage depending on a stage in a later release;
  3. M3 dependents;
  4. MP-16 order: no stage that delivers a lower-priority MP-16 item is in an earlier release than a stage that delivers a higher-priority item.

**Results:**

| Scenario | Nodes | Edges | Cycles | Later-release deps | Stages ← M3 | MP-16 order |
|---|---|---|---|---|---|---|
| R-SEQ-1 + Q-R4 | 31 | 73 | none | none | S16b | **OK** |
| R-SEQ-1 + Q-R4 + Q-R5 | 32 | 77 | none | none | S16b | **violated:** S15-RO (P3) before S12a, S12b, S13 (P2) |
| R-SEQ-1 + Q-12.CU-8 | 30 | 71 | none | none | S16b | **OK** |
| R-SEQ-1 + Q-12.CU-8 + Q-R5 | 31 | 75 | none | none | S16b | violated (as above) |
| R-SEQ-2 + Q-R4 | 31 | 72 | none | none | S16b | **OK** |
| R-SEQ-2 + Q-R4 + Q-R5 | 32 | 76 | none | none | S16b | violated: S15-RO before S9a (P1), S12a, S12b, S13, S12c, S14 |
| R-SEQ-2 + Q-12.CU-8 | 30 | 70 | none | none | S16b | **OK** |
| R-SEQ-2 + Q-12.CU-8 + Q-R5 | 31 | 74 | none | none | S16b | violated (as above) |

**Notes:**
- The edge counts include the M3 edge.
- The MP-16 mapping used in the check is an assumption of this document. [ASSUMPTION] The MP-16 item each stage delivers was mapped as follows:

  | Priority | Stages |
  |---|---|
  | P0 | S6 |
  | P1 | S7, S8, S9a |
  | P2 | S12a, S12b, S12c, S13, S14 |
  | P3 | S15, S15-RO, S15b, S16 |

- Candidate 1 stated that the stage graph "was not rerun because no stage dependency changed". That was **incorrect**, because S16b ← M3 was new. This rerun replaces it.

**MP-16 table (corrected):**

| Priority | R-SEQ-1 | R-SEQ-2 |
|---|---|---|
| P0 | R0–R1 | R0–R1 |
| P1 | complete in R2 (S9a, after S7 / S8 in R1) | personal P1 items in R3 |
| P2 | S12c, S14 in R2 after S9a (Q-R6); the rest in R3 | all in R3 |
| P3 | R3 (Q-R5 not allowed without Q-OPEN-16) | R3 (Q-R5 not allowed without Q-OPEN-16) |
| Result | consistent without Q-R5 | consistent without Q-R5 |

---

## 3. Open item

| ID | Item | Status |
|---|---|---|
| **M3** | Remote repository: public, private, or none | **OPEN**. Depends on it: CI execution, a real Python 3.10 CI run, the S16b release step, GitHub Pages. No approval item below decides M3. |

---

## 4. Approval table (corrected)

**Rules:**
- Each item approves only its scope.
- No item approves another item, a PRESENTED FORM, an inferred detail, an unlisted dependency or M3.
- "Depends on" = cannot take effect without that item.
- "Alternative to" = approving one rejects the other.

**Retired identifiers** (not reused):
- Q-INV-S, Q-INV-C (v3, merged into Q-INV);
- **Q-S7** (merged into Q-S9, category E0);
- **Q-S8** (renamed Q-INV-SNAP, because the snapshot belongs to the inventory layer, not to scanning).

### 4.1 Register and corrections

| ID | Scope | NOT included | Depends on | Consequence |
|---|---|---|---|---|
| Q-01 | OWNER DECISION rows of §1.1–§1.5 are accurate | inferred columns; PF; §1.6–§1.8; §2 | — | reference record for the corrected v4 |
| Q-02 | C1-a: *"Stored only in an environment variable, never written to disk by REALITY OS."* | C1-b | — | approved token-storage rule |
| Q-03 | C1-b: token sent only to `api.github.com`, never logged, with a test | C1-a | — | new rule and test |
| Q-04 | C3-a: personal-scope results only in `personal.db` | other K6 mechanisms | — | schema rule and test |
| Q-05 | C3-c: local runtime rule (verified network behavior first; 127.0.0.1; user-enabled) | enabling a runtime | — | applies to every local runtime |
| Q-06 | M6: PC-2's precedence sentence placed verbatim | mechanism | — | text in the plan |
| Q-07 | M7-a traceability text | status changes | — | matrix text |
| Q-08 | M7-b: MP-8 → P with a declared limit | — | — | MP-8 reported as partial |
| Q-09 | M4 re-labeling | the details themselves | — | labels only |
| Q-10 | Minor-doc fixes (4 listed in v3) | behavior | — | text only |
| **Q-11a (reworded)** | *"Activation writes files without the execute bit as **hygiene only**. This does not prevent execution through an interpreter. Setting the execute bit on a file is a separate Level-4 grant, per file, recorded in the audit log."* | any claim of execution security | **Q-T3, Q-UI1** | no file is directly executable after activation; execution control stays with A1 and §2.4 |
| Q-11b | Re-identification rare-words rule "needs calibration"; S9d accepted only with a measured blocking rate on a fixed sample; the rate is set by the owner at S9d (Q-OPEN-3) | the rate value | — | S9d cannot be accepted without evidence |
| Q-11c | MP-5 verbatim: *"Do not require users to provide API keys simply to use the basic skills directory."* + test | — | — | no key needed for the basic directory |
| Q-11d | AP-5 trigger = a new event in the local spool, or a library change, within the budget; nothing else | budget values | — | defines when evolution runs |

### 4.2 Inferred details (unchanged from v3; one item each)

Q-12.S0-16, Q-12.CU-1, Q-12.CU-2, Q-12.CU-8 (**alternative to Q-R4**), Q-12.A1, Q-12.A3-1, Q-12.A3-2, Q-12.A4-1 … Q-12.A4-5, Q-12.A5b, Q-12.A6, Q-12.A7-1, Q-12.A7-2. That is 17 items. The wording is as in source v3 §5.2; CU-5 needs no item (settled by A2).

> Q-12.A3-1 ("no new text" check through P6) and Q-P6M (§2.5) concern the same check. **Q-P6M replaces the mechanism that Q-12.A3-1 refers to.** They are recorded as **alternatives**: approving Q-P6M rejects the sentence-multiset form of Q-12.A3-1, but keeps its intent.

### 4.3 Inventory, identity, scanning, execution

| ID | Scope | Depends on | Consequence |
|---|---|---|---|
| Q-INV | §2.1.1 order; §2.1.2 schema and applicability; §2.1.3 Git modes; I-P, I-T, I-C; the states; §2.1.7 serialization | — | one deterministic manifest |
| Q-INV-L | §2.1.4 F9 states and rules: `> 1` → REJECTED; `undetermined` → NEEDS_APPROVAL | Q-INV | fail-closed on unknown filesystems |
| Q-INV-L-ACK (new) | The per-skill Level-4 link-count acknowledgment that moves an `undetermined` skill to ADMISSIBLE_WITH_EXCEPTION (bound like S-E) | Q-INV-L, Q-T3, Q-UI1 | without it, `undetermined` skills stay NEEDS_APPROVAL |
| Q-INV-M | §2.1.5: F7 a value only on listed POSIX filesystems | Q-INV | no synthesized modes are trusted |
| Q-INV-X | §2.1.6 exclusions X1–X4, the exclusion record outside the IDs, the four prevention controls | Q-INV | excluded content never read or activated |
| Q-INV-SNAP | §2.1.8 snapshot and digest checks | Q-INV | the scanner and hashing see the exact recorded bytes |
| Q-INV-SRC (new) | §2.1.9 source integrity SI-1…SI-6 and commit-pinned remote trees | Q-INV | a source change during the copy → INCOMPLETE |
| Q-T1 | `content_hash` | Q-INV, Q-INV-SNAP | portable identity |
| Q-T2 | `security_manifest` (F1, F3, F7, F8, F9), its hash; T-U, T-M, T-K | Q-INV, Q-INV-L, Q-INV-M | metadata changes are never silent |
| Q-T3 | Approvals, grants, exceptions, acknowledgments and classifications bind to the identity pair; any change → invalidated | Q-T1, Q-T2 | bypass closed |
| Q-T4 | Migration, states, audit, rollback | Q-T3 | one-time reset of approvals |
| Q-T5 | Upstream tree SHA as evidence only | — | extra evidence |
| Q-S1 | S-1…S-4: scope, coverage record | Q-INV, Q-INV-SNAP | every file scanned from the snapshot |
| Q-S9 (new) | §2.3.1 categories E0–E4, with their non-exceptable defaults | Q-S1 | interpretable files can never be excepted |
| Q-S2 | §2.3.2 states (BLOCKED includes the non-exceptable unscannable categories) | Q-S1, Q-S9 | fail-closed |
| Q-S3 | S-B, S-G | Q-S2 | no override of any kind |
| Q-S6 | S-E exception for **E3-F**, its binding, wording and restrictions; ADMISSIBLE_WITH_EXCEPTION | Q-S2, Q-S3, Q-S9, **Q-T3**, **Q-UI1** | fonts can be accepted one by one; never called "safe" |
| Q-S6-IMG | Raster images (E3-I) become exceptable under S-E | Q-S6 | images readable by multimodal agents may be activated unscanned |
| Q-S4 | S-V, S-P (every destination component no-follow), S-W (type-aware, staging, no extra entries), S-H (drift reporting) | Q-INV-SNAP, Q-S1 | swap, redirect and extra-file attacks fail |
| Q-S5 | S-C | Q-INV, Q-S1 | scans never apply to changed files |
| Q-EXEC1 | §2.4 boundary: the Level-4 E0 acknowledgment for activation | Q-S9, Q-T3, Q-UI1 | activation of scripts is acknowledged, never presented as safe |
| Q-EXEC2 | Correct the v4 §3.2 wording (execute bit = hygiene, not enforcement) | — | text only |
| Q-P6M | §2.5 method M1–M6 and fallback | — (**alternative to Q-12.A3-1**) | P6 becomes consistent with duplicate removal; anything unprovable needs a human |

### 4.4 Sequencing, documentation, UI

| ID | Scope | Depends on | Consequence |
|---|---|---|---|
| Q-R1 | Split S11 into S11-G / S11-P, the rewiring, the S11-P runtime refusal and test | — | S11-G before S9a; S11-P after S9a and S9d |
| Q-R2 | R-SEQ-1 or R-SEQ-2 (v3 §2.4 tables, plus §2.6 corrections) | Q-R1 | release order; AP / PC unchanged |
| Q-R3 (corrected) | R1 activation paths `.claude/skills/` and `.agents/skills/`. **Consequence stated:** these reach Claude Code, Cursor, Codex, Gemini CLI and Antigravity [DOC]. See Q-OPEN-9. | — | five agents reached in R1; Copilot not included (CU-1, UNVERIFIED) |
| Q-R4 | S15c-1 / S15c-2 split; S16b ← S15c-1. **No approval dependency on M3**; S16b's *completion* requires M3 (stage dependency, R-c6). | alternative to Q-12.CU-8 | docs and release mechanism in R1 |
| Q-R5 | S15-RO in R2. **Conflicts with MP-16 under both alternatives (§2.6.1)**; valid only after an owner ruling on Q-OPEN-16 | Q-R2, Q-UI2 | early read-only dashboard |
| Q-R6 (new) | Within R2, S9a is accepted before S12c and S14 | Q-R2 (R-SEQ-1) | MP-16 order inside R2 |
| Q-D1 / Q-D2 / Q-D3 | as in v3 | — | as in v3 |
| Q-UI1 | Approvals, exceptions, acknowledgments and grants only in the CLI, initially | — | — |
| Q-UI2 | Dashboard read-only until verified | — | — |
| PF | PRESENTED FORMS: **not requested; all pending** | — | — |
| M3 | **OPEN; no decision requested** | — | — |

---

## 5. Dependency audit

### 5.1 Check A: structural (cycle) check

Executed by script on 2026-11-26 over the §4 edges. Results are in §12.

**A cycle-free graph proves only that the order of decisions is possible. It does not prove that the edges are right.**

### 5.2 Check B: architectural correctness of each edge (manual review)

| Edge | Reason it exists | Missing in v3? |
|---|---|---|
| Q-INV-L, Q-INV-M, Q-INV-X, Q-INV-SNAP → Q-INV | they refine fields and states that Q-INV defines | — |
| Q-INV-L-ACK → Q-INV-L, Q-T3, Q-UI1 | the acknowledgment is an approval record bound to the identity, given in the CLI. **Check A found a cycle** (Q-INV-L → Q-T3 → Q-T2 → Q-INV-L) in the first draft of this candidate; it was removed by splitting the acknowledgment out of Q-INV-L. | **yes (new)** |
| Q-T1 → Q-INV-SNAP | `content_hash` is computed from snapshot bytes | **yes**: v3 had Q-T1 → Q-INV only |
| Q-T2 → Q-INV-L, Q-INV-M | the security manifest uses the F9 states and the F7 rule | **yes** |
| Q-T3 → Q-T1, Q-T2 | binding needs the identity pair | — |
| Q-S1 → Q-INV-SNAP | the scanner reads the snapshot | — (was Q-S8) |
| Q-S2 → Q-S9 | BLOCKED is defined using the categories | **yes (new item)** |
| Q-S6 → Q-UI1 | the exception is a CLI-only Level-4 action | **yes (owner finding 4)** |
| Q-S6 → Q-T3 | the exception binds to the identity pair | **yes** |
| Q-11a → Q-T3, Q-UI1 | the execute grant is an approval record | **yes** |
| Q-EXEC1 → Q-S9, Q-T3, Q-UI1 | it uses E0 and binds an acknowledgment | new |
| Q-R2 → Q-R1 | both alternatives place S11-G in R1 | — |
| Q-R5 → Q-R2, Q-UI2 | R-SEQ-1 only; the dashboard is read-only | condition "R-SEQ-1 only" new |
| Q-R6 → Q-R2 | it applies to the R-SEQ-1 R2 contents | new |
| Q-R4 ↛ M3 | verified: Q-R4 decides placement only; S16b's completion depends on M3 at the **stage** level (R-c6) | v3 stated it correctly as "NOT included: M3", but did not name the stage dependency |

**Check C: release stages.**
- No approval item needs the output of a later release stage in order to be decided.
- Deferred parameters are explicitly OPEN, not dependencies: Q-11b's rate (S9d, R3) and the size caps (Q-OPEN-7).
- The stage graph (30 nodes, v3 §2.4) was not changed by this revision.

**Q-T ↔ Q-S edges.** The only edges between the groups go **from S to T**:
- Q-S6 → Q-T3: an exception is an approval record and must bind to an identity.

This is a real dependency, not an artificial link between hashing and scanning:
- no T item depends on any S item;
- the fingerprint engine and the scanner remain independent consumers of INV.

---

## 6. Security-state transition table

| From | Event | To |
|---|---|---|
| — | import starts | inventory COMPLETE / INCOMPLETE / REJECTED |
| INCOMPLETE | a later fetch succeeds (new manifest) | COMPLETE, scan NOT_SCANNED |
| REJECTED | — (only a changed source, re-imported) | new inventory |
| COMPLETE | identity computed | identity IDENTIFIED, scan NOT_SCANNED |
| INCOMPLETE | — | identity UNIDENTIFIED, scan NOT_SCANNED |
| NOT_SCANNED | scan completes: blocking finding, or a non-exceptable unscannable file | **BLOCKED** |
| NOT_SCANNED | scan completes: exceptable files without exception, or F9 `undetermined` | NEEDS_APPROVAL |
| NOT_SCANNED | scan completes: 100% coverage, clean, F9 settled | ADMISSIBLE |
| NOT_SCANNED | digest mismatch during the scan | NOT_SCANNED (scan invalid, incident) |
| NEEDS_APPROVAL | every exceptable file excepted (S-E) and any F9 acknowledgment given | ADMISSIBLE_WITH_EXCEPTION |
| BLOCKED | an exception or override attempt | BLOCKED (refused, logged) |
| BLOCKED / NEEDS_APPROVAL / ADMISSIBLE / ADMISSIBLE_WITH_EXCEPTION | content or metadata change (new `manifest_id`) | NOT_SCANNED; approvals, exceptions and acknowledgments → APPROVAL_INVALIDATED |
| any scan state | policy-manifest hash change | NOT_SCANNED; exceptions void |
| ADMISSIBLE / ADMISSIBLE_WITH_EXCEPTION | activation: S-V fails | outcome REVALIDATION_FAILED → NOT_SCANNED |
| ADMISSIBLE / ADMISSIBLE_WITH_EXCEPTION | activation: S-W fails | outcome WRITE_VERIFICATION_FAILED; write rolled back; scan state unchanged (the snapshot is intact) |
| legacy record | migration (Q-T4) | IDENTITY_UPGRADE_REQUIRED → NOT_SCANNED; no approval carried over |

**Activation requires:**
- inventory COMPLETE;
- identity IDENTIFIED;
- scan state ADMISSIBLE or ADMISSIBLE_WITH_EXCEPTION;
- approvals, exceptions and acknowledgments bound to the current identity (A1 permissions; E0 acknowledgment per Q-EXEC1);
- S-V passed, then S-W passed.

---

## 7. Tests required to validate the proposed mechanisms

**None of these tests exists yet.** They are specifications.

| Area | Tests |
|---|---|
| Inventory | excluded entries never opened (an instrumented reader asserts no read); `._x` directory scanned; `.DS_STORE` scanned; a symlink named `.DS_Store` → REJECTED; `.git` not descended; truncated remote tree → INCOMPLETE; Git blob SHA mismatch → INCOMPLETE; submodule → REJECTED |
| Collisions | NFC/NFD pair; case pair (`A.md` / `a.md`); a file vs a directory with the same path → REJECTED |
| Serialization | same tree → same `manifest_id` and `content_hash` on macOS, Linux and Windows; a path containing the literal text `unavailable` is not confused with the tag; a schema-version change gives a new ID |
| Hard links | APFS hard link → REJECTED; exFAT → `fs-no-hardlinks`; remote → `not-applicable-remote`; unknown or network filesystem → NEEDS_APPROVAL; the acknowledgment is invalidated by an identity change |
| Modes | exFAT synthesized `0700` → F7 `unavailable`; APFS mode change → new `security_manifest_hash` → APPROVAL_INVALIDATED |
| Snapshot | a blob altered before, during or after the scan → NOT_SCANNED; a moved data directory → same identity (T-K) |
| Categories | an unscannable file in each of E0, E1, E1-D, E2, E4 → BLOCKED; E3-F → NEEDS_APPROVAL → exception → ADMISSIBLE_WITH_EXCEPTION; E3-I → BLOCKED unless Q-S6-IMG; a PNG named `.md` → E1-D / E4 → BLOCKED |
| Exceptions | binding fields all present; required wording present in records and in CLI output; void after a file, identity or policy change; not possible through the dashboard; blocking finding + exception attempt → BLOCKED |
| Activation | blob swap before the write → abort; destination replaced by a symlink → rollback; an extra non-excluded file at the destination → rollback; no execute bit after the write; E0 skill without acknowledgment → refused; output lists every reached agent |
| EXEC | AST and spawn-guard tests (existing D-C1 plan); the documentation states that the execute bit is hygiene |
| P6-M | moving a section with a link → pass; duplicate removed while an identical unit remains → pass; a reworded sentence → fallback L2, class P; a new sentence → refused; reordered steps → refused; a moved section without a link → refused |
| Sequencing | S11-P refuses a personal version without an S9d record; stage graph check rerun when dependency items change |

---

## 8. Unresolved questions requiring owner decisions (OPEN)

| ID | Question |
|---|---|
| Q-OPEN-1 | **M3:** remote repository public, private or none |
| Q-OPEN-2 | PRESENTED FORMS: when each is to be decided (all pending) |
| Q-OPEN-3 | Q-11b: the acceptable blocking rate (at S9d) |
| Q-OPEN-4 | F9 `undetermined`: NEEDS_APPROVAL + acknowledgment (proposed), or REJECT |
| Q-OPEN-5 | Include excluded names in `manifest_id` (proposed: no) |
| Q-OPEN-6 | A future free local extractor that would make E2 documents scannable |
| Q-OPEN-7 | Size limits: the text scan limit and the media cap |
| Q-OPEN-8 | Whether T1 moves to `references/` stay eligible for L3 |
| Q-OPEN-9 | R1 activation paths: only `.claude/skills/` (reach: Claude Code, Cursor), or also `.agents/skills/` (+ Codex, Gemini CLI, Antigravity) |
| Q-OPEN-10 | Q-S6-IMG: whether raster images may ever be excepted |
| Q-OPEN-11 | Q-R2: R-SEQ-1 or R-SEQ-2 |
| Q-OPEN-12 | I-L: `link_count` > 1 → REJECTED (proposed), or NEEDS_APPROVAL |
| Q-OPEN-13 | Whether a local OS account + profile ID is an acceptable "approver" identity |
| Q-OPEN-14 | C1-a (U14): no owner text approves rev 3.1 as a whole; decide Q-02 explicitly |
| Q-OPEN-15 | S-P: allow a deliberately symlinked activation base with a Level-4 acknowledgment, or refuse (proposed) |
| Q-OPEN-16 | MP-16: override, or rule that a read-only dashboard is not an "Advanced dashboard" (needed for Q-R5) |
| Q-OPEN-17 | Windows equivalent of SI-1/SI-2 and S-P (reparse points); until decided, local Windows sources and destinations are unsupported |
| — | Every Q-item in §4 is pending. Nothing in this document is approved. |

---

## 9. Findings register (carried over and updated)

- U1–U18 from v3 are carried over unchanged in meaning.
- U15 is now answered by the Q-S9 E0 row; Q-S7 is retired.
- U18 → Q-OPEN-12.

New findings:

| # | Finding |
|---|---|
| U19 | F5 vs exclusions conflict (owner finding 1): **corrected** in §2.1.2 |
| U20 | NTFS link-count claim: **corrected**; NTFS supports hard links [DOC] |
| U21 | v3 exceptions covered interpretable files: **corrected** (§2.3.1) |
| U22 | Missing dependency edges (Q-S6 → Q-UI1, Q-S6 → Q-T3, Q-T1 → snapshot, Q-T2 → Q-INV-L/M, Q-11a → Q-T3/Q-UI1): **corrected** |
| U23 | P6 multiset vs duplicate removal: proposed fix **Q-P6M** |
| U24 | The execute bit presented as enforcement in v4 §3.2 and in v3 Q-11a: **corrected** wording (Q-11a, Q-EXEC2) |
| U25 | Q-R3 understated the cross-agent reach: **corrected**; Q-OPEN-9 |
| U26 | MP-16 order inside R2, and Q-R5 vs R-SEQ-2: Q-R6 and the restriction on Q-R5 |
| U27 | exFAT reports synthesized modes: F7 rule Q-INV-M |
| U28 | The destination may be a symlink, which Claude Code follows: S-W check added |
| U29 | Exclusion record omitted F10: corrected |
| U30 | S-W tolerated extra excluded names: corrected |
| U31 | No source TOCTOU protection between enumeration and copy: §2.1.9 |
| U32 | P6-M M3 / M5 contradiction: corrected |
| U33 | Candidate 1 claimed the stage graph did not need a rerun: withdrawn; rerun in §2.6.1 |
| U34 | D-C1 expanded beyond the owner's wording: corrected |
| U35 | Q-R5 conflicts with MP-16 in both alternatives: Q-OPEN-16 |

---

## 10. Facts that remain unverified

| Fact | Status |
|---|---|
| Link-count reporting for NTFS on macOS, network filesystems, FUSE / FSKit drivers other than this exFAT mount | **not verified** |
| That HFS+, ext4, XFS, Btrfs keep POSIX modes and report link counts reliably through Python | [ASSUMPTION]; only APFS (links) and exFAT (modes, link count = 1) were observed |
| Current Windows Python `st_nlink` behavior | [DOC] only historical bug threads (fixed around 3.2); not tested on Windows |
| exFAT has no hard links | [DOC] Microsoft MS-FSA product-behavior note, read through a search summary, not the page itself |
| Filesystem detection with `statfs` `f_fstypename` | not tested |
| Cross-platform determinism of `manifest_id` / `content_hash` | not tested |
| Fonts are not interpreted by agents as instructions | [ASSUMPTION] |
| Which agents read images | general knowledge; not verified per agent |
| GitHub Copilot skills paths, frontmatter, hooks | UNVERIFIED until S0b (CU-1) |
| Antigravity refs/assets handling; hook payload fields; inferred skill signals | UNVERIFIED (U12) |
| Ollama, OSV, Pages, HF current terms | UNVERIFIED |
| Python 3.10 real CI run | not done (depends on M3) |
| Agent paths and cross-agent reach | [DOC] read 2026-11-23; may have changed |
| The exFAT `0o100700` observation | [VERIFIED-LOCAL] only for this Mac's FSKit exFAT driver |
| Strength of local approver identity | [ASSUMPTION] weak on a single-user machine |
| `st_ino` stability on exFAT across remounts | not verified (stable within one session [VERIFIED-LOCAL]) |
| No-follow behavior on Linux and Windows | not verified (macOS only [VERIFIED-LOCAL]) |
| The MP-16 priority mapping of stages used in §2.6.1 | [ASSUMPTION] of this document |

---

## 11. Change log

### 11.1 Candidate 1 → candidate 2 (this file)

| # | Change | Owner finding |
|---|---|---|
| CH2-1 | The exclusion record carries F10 (= `true`); its schema matches the §2.1.2 "Excluded entry" column | 1 |
| CH2-2 | S-W is type-aware, with staging, exclusive create and rename; every extra entry is rejected, including X1–X4 names; S-H drift reporting | 2 |
| CH2-3 | S-P: no-follow check of every destination path component | additional check |
| CH2-4 | §2.1.9 source integrity (SI-1…SI-6), distinct from snapshot integrity; remote sources pinned to a commit | 3 |
| CH2-5 | P6-M: structural link units (closed template, generated only by T1) are excluded from M3; M5 link validity; coverage over the reachable references; the limitation is kept | 4 |
| CH2-6 | §2.6.1 full stage DAG rerun (8 scenarios, M3 node); R-c4 corrected (Q-R5 conflicts with MP-16 in both alternatives); candidate 1's "graph not rerun" statement withdrawn | 5 |
| CH2-7 | D-C1 restored to "no automatic execution"; CU-2 quoted separately; no new prohibition proposed | 6 |
| CH2-8 | §0 lists EXEC and P6-M under PROPOSED (new); the §2 table has one status label per item | 7 |
| CH2-9 | §13 complete 74-ID matrix with Covered / Partial / Not covered / N/A and implementation evidence | 8 |
| CH2-10 | State precedence rule (BLOCKED first); Q-INV-L-ACK lists all affected files | additional checks |
| CH2-11 | New approval items Q-INV-SRC and Q-S4 (scope extended to S-P and S-H); Q-R5 now depends on Q-OPEN-16 | 3, 5 |
| CH2-12 | §8: Q-OPEN-15…17; §9: U29…U35; §10: new unverified items | — |
| CH2-13 | §12 regenerated from the new checks; §14 added | — |

### 11.2 v3 → candidate 1 (history, unchanged)

CH-1 … CH-18, as recorded in candidate 1 (`9b9bbf2f…`).

---

## 13. Requirement traceability matrix (all 74 IDs)

**How to read this matrix:**
- **Coverage** = coverage *by the plan* (v4 §22, as corrected by this register). Values: **Covered**, **Partial**, **Not covered**, **N/A**.
- **Implementation** = what exists today:
  - **Done**: an existing artifact;
  - **Prototype**: `intel/` code from the initial commit;
  - **None**: planned only.
- **No v2 stage has been implemented.** "Covered" never means "implemented".
- "Covered" under an owner decision that restricts the *method* (for example K1: hooks only) stays Covered.
- An owner decision that removes part of the *capability* (for example CU-2: isolated execution not provided) gives **Partial**.
- Requirement items that depend on a pending approval item are **Partial** until it is approved.
- Source: v4 §22 (rows 531–626 of `v4-proposed-plan.md`), checked on 2026-11-26.

| ID | Requirement (pointer) | Coverage | Explanation | Reference | Implementation |
|---|---|---|---|---|---|
| BR-1 | Vision; philosophy; audiences | Covered | stated in the plan introduction and README | v4 §3 | Done (README) |
| BR-2 | Research before development | Covered | research report exists | `docs/research/phase-1-2-report.md` | Done |
| BR-3 | Reality Verification Framework | Covered | protocol and validator FW/SC rules | `framework/reality-protocol.md` | Done |
| BR-4 | 15 domains / 15 skills | Partial | 1 of 15 skills exists; the rest are scheduled in SK batches (CU-9) | v4 §22.1; SK | Done (1 skill) |
| BR-5 | Open format; compatibility incl. Copilot | Partial | Copilot profile UNVERIFIED until S0b (CU-1); per-agent L3 / L4 not verified | v4 §8.4; R-c2 | Prototype (validator) |
| BR-6 | QA checks, scoring, gates | Partial | execution reliability not measurable (N); accuracy and usefulness `null` (CU-7) | v4 §4, §9 | Done (37-rule validator) |
| BR-7 | Documentation set (13 items) | Partial | README and index exist; the rest in S15c / S15c-1 (Q-R4 or Q-12.CU-8 pending) | v4 §16 | Done (partial) |
| BR-8 | License, contribution, versioning, release automation | Partial | MIT and validation exist; release automation S16b depends on M3 (OPEN) | v4 §16; R-c6 | Done (partial) |
| BR-9 | Brand, tagline, visual direction | Partial | tagline only; the rest in S15c | v4 §16 | Done (tagline) |
| BR-10 | Phases 1–9 | Partial | phase 7 L3 / L4 not achievable (N); phases 8–9 depend on M3 | v4 §17 | Partial (phases 1–2) |
| BR-11 | 12 critical development rules | Covered | stage rules and ADRs | v4 §17 | Partial (ADRs) |
| BR-12 | First assignment deliverables | Covered | research report + plans | — | Done |
| GN-A | Discovery; repository metadata | Partial | GitHub covered; registries in S16 (R3) | v4 §10 | Prototype |
| GN-B | Intelligence engine (9 analyses) | Partial | functional analysis to be expanded in S7 (Q-07 pending) | v4 §7, §9 | Prototype |
| GN-C | Knowledge graph (5 relations) | Partial | improvements in S12c (A7); its content and the `alternative` relation are pending (Q-12.A7-2) | v4 §3; A7 | Prototype |
| GN-D | Composer | Covered | S14 | v4 §15 | Prototype |
| GN-E | Untrusted by default; static analysis; script inspection; isolated execution; never auto-execute | Partial | isolated execution not provided (CU-2); full-tree scanning only if SEC-SCAN is approved (the prototype scans `scripts/` only) | v4 §5; §2.3 | Prototype (partial scan) |
| GN-F | Attribution; license-aware redistribution | Covered | ADR-0008; S11 | v4 §14 | Done (ADR) |
| GN-G | Public directory features | Covered | S15 | v4 §16 | Prototype |
| GN-H | Modular services; tests; ADRs | Covered | `intel/`, ADR-0006…0010 | — | Done |
| MP-1 | Understand the project; run real tests | Covered | done in rev 3.1 and the S0 baseline | rev 3.1 §1 | Done |
| MP-2 | Discovery sources and capabilities | Partial | webhooks → polling (D-ZC); registries in S16; "community-contributed repositories" only after Q-07 | v4 §10; Q-07 | Prototype |
| MP-3 | Functional, quality, relationship analysis | Partial | functional analysis in S7 and the `alternative` relation are pending (Q-07, Q-12.A7-2); accuracy `null` (CU-7) | v4 §7, §9 | Prototype |
| MP-4 | Security engine; isolated execution; no auto-exec | Partial | isolated execution not provided (CU-2); `references/` and `assets/` scanning only after SEC-SCAN | v4 §5; §2.3 | Prototype (partial scan) |
| MP-5 | Token engine; no API keys for the directory | Partial | actual usage only from the optional local model (CU-6); the API-key rule pending (Q-11c) | v4 §6; Q-11c | Prototype (static estimate) |
| MP-6 | Completeness (10 elements) | Covered | S7 | v4 §7 | Prototype |
| MP-7 | Evolution steps, proposal fields, rollback | Covered | S12a / S12b | v4 §13 | None |
| MP-8 | Interests, personalized discovery, curation, library | Partial | semantic relevance limited (declared limit); status → P pending (Q-08) | v4 §11, §12, §14; Q-08 | None |
| MP-9 | Composer (10 steps) | Partial | step 10 limited to deterministic contracts | v4 §15 | Prototype |
| MP-10 | Scoring dimensions; strict gates | Partial | accuracy and usefulness `null` (CU-7) | v4 §9, §14 | Prototype |
| MP-11 | Monitoring items | Partial | S8 acceptance items not yet enumerated (Q-07) | v4 §10; Q-07 | Prototype (change detection) |
| MP-12 | 8 UI centers | Covered | S15. Write actions in the CLI first if OPEN-UI is approved (sequencing, not removal). | v4 §16; OPEN-UI | Prototype (static UI) |
| MP-13 | Modular components; compatibility incl. Copilot | Partial | Copilot UNVERIFIED (CU-1) | v4 §3, §8.4 | Prototype |
| MP-14 | Privacy controls; no transmission | Covered | CU-10, A7b, K6 | v4 §11, §12 | None |
| MP-15 | Test areas; real agents | Partial | real agents → user-reported L4 evidence (CU-5); the 18 areas are not mapped to stages yet (Q-07) | v4 §8, §17 | Partial (65 tests) |
| MP-16 | P0–P3 priorities | Covered | order checked for both alternatives (§2.6.1); Q-R5 excluded | §2.6.1 | N/A (planning) |
| MP-17 | Strict engineering rules | Covered | stage rules | v4 §17 | Partial |
| MP-18 | Review deliverables | Covered | rev 3.1 + v4 | — | Done |
| MP-FV | Final vision | Partial | inherits the limits of MP-4 (isolated execution), MP-15 (real agents) and MP-8 (semantic) | v4 §3–§16 | None |
| ZC-1 | No Anthropic API calls | Covered | deny list, `net.py`, source scan | v4 §3.3 | Done (no such calls in code, rev 3.1 [CODE]) |
| ZC-2 | No OpenAI API calls | Covered | same | v4 §3.3 | Done (same) |
| ZC-3 | No paid Gemini API calls | Covered | same | v4 §3.3 | Done (same) |
| ZC-4 | No paid third-party AI services | Covered | same | v4 §3.3 | Done (same) |
| ZC-5 | No paid behavioral evaluations | Covered | deterministic tests; optional local model | v4 §8 | Done (none used) |
| ZC-6 | No mandatory subscriptions | Covered | — | v4 §10.3 | Done |
| ZC-7 | No paid cloud infrastructure | Covered | Pages and Actions optional, public only; depends on M3 for use, never required | v4 §10.3 | Done |
| ZC-8 | No paid database services | Covered | SQLite | v4 §11 | Done |
| ZC-TOK | Local tokenizers; estimates labeled | Covered | S4 | v4 §6 | Prototype (static) |
| ZC-BEH | Deterministic tests; optional local models | Covered | S5 | v4 §8 | None |
| ZC-DIS | Free GitHub API; caching; incremental | Covered | S3, S8 | v4 §10 | Prototype |
| ZC-STO | Local storage; personal data private | Covered | `catalog.db` / `personal.db`; C3-a (Q-04) | v4 §11 | None |
| ZC-IMP | Free improvement methods | Covered | static analysis, local models | v4 §13 | None |
| ZC-DOC | Document optional charging services | Covered | v4 §10.3; C1-a token rule (Q-02) is a related security rule | v4 §10.3 | Done (rev 3.1 §0.2) |
| AP-1 | Observe permitted usage | Covered | within K1 (hooks only; transcripts never read) | v4 §12 | None |
| AP-2 | Personal skill development | Covered | within CU-4 (class P local; G after the gate) | v4 §13 | None |
| AP-3 | Isolated environment (7 items) | Partial | "evaluation history" storage requires C3-a (Q-04) | v4 §11, §12; Q-04 | None |
| AP-4 | Two layers; voluntary contribution | Covered | S15b | v4 §12 | None |
| AP-5 | Continuous local evolution; pause / disable | Partial | the "meaningful activity" trigger is undefined until Q-11d | v4 §13; Q-11d | None |
| AP-6 | Adaptive optimization | Covered | T1–T3 at L3 (P6-M pending), the rest at L2 (K2) | v4 §13; §2.5 | None |
| AP-7 | Approval levels L1–L4 | Covered | FINAL §2; P1–P9 text = PRESENTED FORM (pending) | v4 §13 | None |
| AP-8 | Performance history | Covered | S12b | v4 §11 | None |
| AP-9 | User controls | Covered | S9a, S12b, S15 | v4 §11, §12 | None |
| AP-10 | Zero-cost; hardware disclosure | Partial | hardware figures UNVERIFIED | v4 §10.3, §19 | None |
| AP-11 | Integration with 7 engines | Covered | architecture §3 | v4 §3 | None |
| AP-12 | Required tests | Covered | tests per stage | v4 §17 | None |
| AP-FO | Final objective | Covered | synthetic two-user test; no real-world claims | v4 §12 | None |
| PC-1 | Cognitive pattern learning | Partial | deterministic detection of thinking patterns has low recall; the local model is optional | v4 §12 | None |
| PC-2 | Adaptive assistance; precedence rule | Partial | effect limited to local REALITY OS outputs (CU-3); precedence text pending (Q-06) | v4 §12; Q-06 | None |
| PC-3 | Strict isolation | Covered | K6, S3, S9a | v4 §11, §12 | None |
| PC-4 | Privacy-preserving learning controls | Covered | S9a, S9c (K3 optional encryption) | v4 §11, §12 | None |
| PC-5 | Safe knowledge sharing | Partial | the re-identification gate is uncalibrated (Q-11b) | v4 §12; Q-11b | None |
| PC-6 | Personal evolution loop | Covered | S9a, S12b | v4 §13 | None |
| PC-7 | Security boundaries; multi-user tests | Covered | S3, S9a | v4 §5, §11 | None |
| PC-8 | Final requirement | Partial | no effect inside cloud agents (CU-3 / K6) | v4 §12 | None |

**Totals (counted by script):** 74 rows; Covered 45, Partial 29, Not covered 0, N/A 0. **No ID is marked "Not covered"**; this is reported as found, not assumed. The Partial rows name the reason and the pending item.


---

## 14. Additional checks (2026-11-26)

| Check | Result |
|---|---|
| Symlink protection on every destination component | **Added** (S-P). Candidate 1 checked only the final directory. Evidence: `O_NOFOLLOW` alone does not protect intermediate components ([VERIFIED-LOCAL]). |
| Per-skill link-count acknowledgment when the file list is "unknown" | `undetermined` is a property of the source filesystem, so it applies to **every** non-excluded regular file of the skill. The affected list is therefore known: it is the manifest. The acknowledgment (Q-INV-L-ACK) must list every such file with its F1 and F5. **It records acceptance of an unverified property. It never states that no hard links exist.** Secret scanning still applies. A safer alternative for the user is to import from the Git remote (`not-applicable-remote`). |
| Can an exception bypass BLOCKED? | **No.** By the precedence rule (§2.3.4), exceptions and acknowledgments are evaluated only when no BLOCKED condition exists. The transition table has no exit from BLOCKED except a new `manifest_id` or a policy change, followed by a new scan. |
| F9 / ADMISSIBLE_WITH_EXCEPTION / transitions | **Consistent:** F9 > 1 → REJECTED (inventory); `undetermined` → NEEDS_APPROVAL → (Q-INV-L-ACK) → ADMISSIBLE_WITH_EXCEPTION; numeric 1, `fs-no-hardlinks` and `not-applicable-remote` count as "settled" for ADMISSIBLE. A source change during the copy → INCOMPLETE (§2.1.9) was added to the transition table. |
| E0 acknowledgment vs A1 | Independent and both required where applicable; A1 is unchanged (§2.4 item 3) |
| D-C1 wording | Corrected to "no *automatic* execution". CU-2 is quoted separately (§2.4). |
| Proposed changes kept separate from OWNER DECISION | §1 is byte-identical to v3. "OWNER DECISION" appears after §1 only in references to existing decisions (checked in §12). |

---

## 12. Verification of this document (executed 2026-11-26 by script)

| Check | Result |
|---|---|
| §1 byte-identical to v3 | PASS |
| §3 (M3 OPEN) byte-identical to v3 | PASS |
| traceability rows 74 = 74, all valid, no duplicates | PASS |
| exclusion record lists F10 | PASS |
| no tolerance of extra X1–X4 at destination | PASS |
| D-C1 'never executes imported content' wording removed outside the correction note | PASS |
| §0 lists EXEC and P6-M under PROPOSED (new) | PASS |
| approval items 45, duplicates none | PASS |
| approval graph cycles over 41 edges: none | PASS |
| undefined dependencies: none | PASS |
| no T→S edge | PASS |
| Stage DAG: 8 scenarios, 30–32 nodes, 70–77 edges, no cycles, no later-release dependencies; MP-16 order violated only when Q-R5 is included (§2.6.1) | executed |

**Not executed:** none of the §7 tests exist or were run; cross-platform determinism was not tested.
