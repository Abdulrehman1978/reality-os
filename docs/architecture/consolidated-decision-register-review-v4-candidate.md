# REALITY OS — Consolidated Decision Register (v4 candidate, for review)

> **Candidate review document. Not approved.**
> - It approves nothing and converts no PRESENTED FORM, V4-PROPOSED or OPEN item into an OWNER DECISION.
> - It modifies no other file and authorizes no implementation.

| Item | Value |
|---|---|
| Date | 2026-11-26 |
| Source | `consolidated-decision-register-review.md` ("Revision v3, final review revision"), SHA-256 `923b5bceb84db3b888754e037147b8ec2235323ca9cdd1d18265c927aee49e87`, 50,828 bytes. **Not modified.** |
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
| **OWNER DECISION** | Stated by the owner in writing (dated) | Only the owner | §1.1–§1.5 only, copied unchanged from v3 |
| **PRESENTED FORM** | Mechanism presented and recorded, not confirmed item by item | Assistant (presenting) | K1–K7 mechanisms, P1–P9 text (including P6's enforcement rule), K5 thresholds, P/G gate. **All pending.** |
| **V4-PROPOSED** | Implementation detail or correction proposed by the assistant; needs approval | Assistant | §1.6; inferred-detail columns; every mechanism in §2–§3 |
| **PROPOSED (new)** | One of the new architecture proposals (INV, OPEN-T, SEC-SCAN, OPEN-R, OPEN-D, OPEN-UI); not approved | Assistant | §2 table |
| **OPEN** | Undecided; no assumption made | — | M3 and the questions in §8 |
| **REQ** | Original requirement text (IDs BR, GN, MP, ZC, AP, PC: 74 IDs, v4 §0.3) | The owner's requirement documents | quoted with the ID |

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

| ID | Proposal | Status |
|---|---|---|
| **INV** | File Inventory Engine with an immutable snapshot and an exclusion record (§2.1) | PROPOSED (new) |
| **OPEN-T** | Identity = `content_hash` + `security_manifest_hash` (§2.2) | PROPOSED (new) |
| **SEC-SCAN** | Full scanning with file categories, a limited exception state and non-exceptable blocking (§2.3) | PROPOSED (new); the requirement is REQ (MP-4, GN-E) |
| **EXEC** (new) | Separates the execute bit, agent invocation of interpreters, and REALITY OS's own non-execution (§2.4) | PROPOSED (new) |
| **P6-M** (new) | Replacement enforcement method for P6 (§2.5). The P6 requirement is unchanged. | PROPOSED (new); P6 text = PRESENTED FORM |
| **OPEN-R** | Release sequencing, alternatives **R-SEQ-1** / **R-SEQ-2** (§2.6) | PROPOSED (new) |
| **OPEN-D** | Split into OPEN-D1 / OPEN-D2 | PROPOSED (new) |
| **OPEN-UI** | Split into OPEN-UI1 (CLI-only approvals) / OPEN-UI2 (read-only dashboard) | PROPOSED (new) |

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
- **Exclusion record:** (F1, F2, F3, F11) per excluded entry, sorted, stored with the snapshot for audit.
- **The exclusion record is not part of `manifest_id`, `content_hash` or `security_manifest_hash`.** Reason: excluded entries cannot reach an agent. Including them would invalidate approvals whenever the operating system creates a `.DS_Store`. **OPEN Q-OPEN-5:** include their names in `manifest_id` anyway.

**Prevention (four independent controls):**
1. The copier receives only manifest entries with F10 = `false`.
2. Snapshot blobs are addressed only by F5, so an excluded entry has no blob.
3. Activation writes only manifest paths.
4. Post-write verification (S-W) fails if the destination contains any entry not in the manifest. The only tolerated extras are X1–X4 names that are not created by REALITY OS; they are reported as OS artifacts and never copied.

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

#### 2.3.4 Pre-activation and post-write verification

- **S-V:** every snapshot blob is re-hashed, and `manifest_id` must equal the scanned one. A mismatch aborts with outcome REVALIDATION_FAILED, and the state becomes NOT_SCANNED.
- **S-W:** after writing, the destination is checked with `lstat`, links never followed:
  - every manifest path exists, as a regular file, with a matching digest;
  - no extra entries, except X1–X4 OS artifacts (reported);
  - the destination directory itself is **not a symlink** (Claude Code follows symlinks in skill directories [DOC s0-baseline §5.1]);
  - a mismatch rolls back the write.
- **S-C:** any change after a scan → NOT_SCANNED; approvals and exceptions → invalidated.

### 2.4 EXEC — execution layers and the approval boundary

| Layer | What it is | What it controls | What it does **not** control |
|---|---|---|---|
| X-a filesystem execute bit | a mode bit | whether `./script.sh` can be started directly | `bash script.sh`, `python script.py`, `node x.js` run regardless. On exFAT the bit is synthesized ([VERIFIED-LOCAL] `0o100700`). **It is not a security control.** |
| X-b agent or user invocation | the agent's own permission system (e.g. Claude Code `allowed-tools`; setting `"disableSkillShellExecution": true` [DOC s0-baseline §5.1]) | whether the agent may run a command, interpreter or script | enforced by the agent, not by REALITY OS |
| X-c REALITY OS non-execution (D-C1, OWNER DECISION) | REALITY OS never executes imported content (AST test, runtime spawn guard) | REALITY OS's own process | anything an agent does after activation |

**Approval boundary (proposed):**
1. **Activation ≠ execution approval.** Activation makes files visible to the agents the path reaches. REALITY OS cannot prevent an agent from running a script if the agent's permissions allow it.
2. Activating a skill that contains **any E0 file** requires a separate Level-4 acknowledgment:
   - *"This skill contains scripts. Agents reached by this path may run them with their own permissions. REALITY OS does not execute or sandbox them, and has not verified them as safe."*
   - The acknowledgment is bound like S-E.
3. The A1 rule (Level-4 approval per `allowed-tools` permission; `Bash(*)` = HIGH) is unchanged and remains the main REALITY OS-side control over agent invocation.
4. **Q-11a reworded:** activation writes files without the execute bit **as hygiene only**. The text must say it does not prevent execution.
5. **v4 §3.2 wording issue (V4-PROPOSED correction):** it lists "files written without the executable bit" as enforcement of the trust boundary. That is misleading, and the corrected v4 should keep it only as hygiene.

### 2.5 P6-M — behavior-preservation method for T1–T3 (A3 / P6)

**Problem.**
- P6's presented enforcement is "sentence-multiset equivalence", but P6 also allows removing duplicates. A multiset comparison fails exactly when a duplicate is removed.
- Literal sentence equality also cannot prove behavioral equivalence.

**Method (deterministic, conservative):**

| Step | Rule |
|---|---|
| M1 instruction units | Parse SKILL.md and reference files into units: sentence, list item, table row, heading text, fenced code block (atomic) |
| M2 normalization | NFC; collapse whitespace; remove Markdown markup (emphasis, list markers, heading levels, line wraps); normalize quote characters. **Case and words are kept.** Code blocks are compared byte-exact after trimming trailing whitespace. |
| M3 set equality | The **set** of normalized units of the candidate = the set of the original. No unit is added, removed or reworded. A duplicate whose identical unit remains elsewhere may be removed, so set (not multiset) equality is used. |
| M4 order | Within every numbered or step-like list, and within each original section, the relative order of units is preserved (subsequence check) |
| M5 moves to references (T1) | A unit may move from SKILL.md to `references/…` only as part of a whole section, and SKILL.md must keep a link to that file |
| M6 other gates | P2 (frontmatter), P3 (code), P4 (connections), P5 (findings), completeness (MP-6) and instruction coverage not lower, P7 (scenarios under the same manifest hash), P8 |
| **Fallback** | If M3 or M4 fails, or a unit is reworded: **not provable** → not eligible for L3. The candidate becomes an **L2 proposal requiring explicit user approval**, and per A3 its new derived text is **class P** until the S9d gate. |

**Honest limit.** M1–M5 prove that no instruction text was added, removed, reworded or reordered. They do **not** prove identical agent behavior:
- moving a section to `references/` changes **when** the agent sees it;
- this risk is covered only partly, by P7's deterministic scenarios;
- **OPEN Q-OPEN-8:** whether T1 moves stay eligible for L3 at all.

### 2.6 OPEN-R — release sequencing (corrected checks)

The v3 release map and alternatives are carried over, with these corrections.

| # | Correction |
|---|---|
| R-c1 | **Cross-agent reach of Q-R3.** "Claude Code + `.agents/skills`" is **not** a narrow target. Per [DOC s0-baseline §5.6], workspace `.agents/skills/` is read by Codex, Gemini CLI, Cursor and Antigravity, and `.claude/skills/` is also read by Cursor. R1 activation would therefore reach **five** agents, and Antigravity's refs/assets handling is unverified (U12). Q-R3 now states this; **OPEN Q-OPEN-9:** whether R1 uses only `.claude/skills/`. |
| R-c2 | **GitHub Copilot.** CU-1 (OWNER DECISION) is unchanged: supported, but its profile stays **UNVERIFIED** until S0b. No R1 target includes Copilot. |
| R-c3 | **MP-16 within R2 (R-SEQ-1).** S12c (P2) has no dependency on S9a (P1), so it could complete first. Proposed **Q-R6:** S9a must be accepted before S12c or S14 are accepted. |
| R-c4 | **Q-R5 vs R-SEQ-2.** An early read-only dashboard (P3 "Advanced dashboards") in R2 would precede P1 personal items under R-SEQ-2. **Q-R5 is valid only with R-SEQ-1.** |
| R-c5 | **S15c-1 in R1.** It contains BR-7/8/9 documentation files. These are BR requirements, not MP-16 items, so there is no MP-16 conflict. CONTRIBUTING overlaps MP-16 P3 "Community contribution ecosystem" only as a file; the ecosystem features (S15b) stay in R3. Recorded as a minor tension, not a violation. |
| R-c6 | **M3.** S16b's completion (a tagged release from CI) requires a remote, hence M3. This is a **stage** dependency on an OPEN item, not an approval dependency of Q-R4. Q-R4 can be decided while M3 stays OPEN, but S16b cannot finish until M3 is decided. |
| R-c7 | **Inferred dependencies.** The stage check used Q-12.A4-1…5 and Q-12.A7-1. If the owner rejects them, the assignment stays valid, because removing a constraint edge cannot break a valid release assignment. If the owner adds different dependencies, the check must be rerun. |

**MP-16 check (from the REQ text, PART 16):**

| Priority | Items | R-SEQ-1 | R-SEQ-2 |
|---|---|---|---|
| P0 | validation; security; token efficiency; real agent behavioral testing; reliable evaluation | R0–R1 (S1–S6). Note: per CU-5 the L4 evidence is user-reported. | same |
| P1 | completeness (S7), discovery (S8), version monitoring (S8): R1; personal profiles and matching (S9a, S6 relevance): R2 | P1 complete in R2 | personal P1 items in R3 |
| P2 | evolution (S12a/b), curation (S13), knowledge graph (S12c), composer (S14) | S12c, S14 in R2 after S9a (Q-R6); the rest in R3 | all in R3, after S9a |
| P3 | dashboards (S15), analytics (S15), more discovery integrations (S16), community ecosystem (S15b) | R3 (S15-RO in R2 only with Q-R5) | R3; Q-R5 not allowed |
| Result | | **Consistent**, given Q-R6 | **Consistent**, without Q-R5 |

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
| Q-S4 | S-V and S-W (including the symlink check on the destination) | Q-INV-SNAP, Q-S1 | swap and redirect attacks fail |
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
| Q-R5 | S15-RO in R2 | Q-R2 (**R-SEQ-1 only**), Q-UI2 | early read-only dashboard |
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

---

## 11. Change log (v3 → this candidate)

| # | Change | Reason |
|---|---|---|
| CH-1 | §2.1.1 processing order: exclusion decided from metadata before any read | owner finding 1 |
| CH-2 | §2.1.2 field-applicability matrix; excluded entries carry only F1, F2, F3, F10, F11 | finding 1 (F5 conflict) |
| CH-3 | Exclusion record kept outside `manifest_id` and both hashes; four prevention controls | finding 1 |
| CH-4 | §2.1.4 F9 states; NTFS claim corrected; `undetermined` → NEEDS_APPROVAL; local and remote implications | finding 2 |
| CH-5 | §2.1.5 F7 is a value only on POSIX filesystems; exFAT synthesized modes verified locally | finding 6 and audit |
| CH-6 | §2.1.7 canonical binary serialization with tags, length prefixes, schema version | audit (serialization) |
| CH-7 | §2.1.8 whole-snapshot verification at scan start and end, in addition to per file | audit (snapshot) |
| CH-8 | §2.3.1 categories E0–E4; only E3-F exceptable (E3-I via Q-S6-IMG); BLOCKED extended | finding 3 |
| CH-9 | §2.3.3 exception binding adds approver, policy-manifest hash and the required "not a safety finding" wording | finding 3 and audit |
| CH-10 | S-W adds the destination symlink check and the extra-file rule | audit (reach and activation) |
| CH-11 | §2.4 EXEC layers and the boundary; Q-11a reworded; Q-EXEC1, Q-EXEC2 | finding 6 |
| CH-12 | §2.5 P6-M method and fallback; alternative to Q-12.A3-1 | finding 5 |
| CH-13 | §2.6 R-c1…R-c7: reach, Copilot, MP-16 in R2, Q-R5 restriction, S15c-1, M3, inferred dependencies | audit |
| CH-14 | §4 edges added (U22); Q-S7 / Q-S8 retired; Q-INV-M, Q-INV-SNAP, Q-S9, Q-S6-IMG, Q-EXEC1/2, Q-P6M, Q-R6 added | finding 4 |
| CH-15 | §5 checks A, B and C separated | finding 4 |
| CH-16 | §6 transition table; §7 tests; §8 OPEN questions; §10 unverified facts | required output |
| CH-17 | §1 copied unchanged from v3 | preservation |
| CH-18 | Q-INV-L split into Q-INV-L / Q-INV-L-ACK after the cycle check found a cycle in the first draft | check A (§12) |

---

## 12. Verification of this document (executed 2026-11-26 by script, unless marked manual)

| Check | Result |
|---|---|
| §1 (owner decisions, corrections, facts, documentation instructions) byte-identical to v3 | PASS |
| §3 (M3 OPEN) byte-identical to v3 | PASS |
| 'OWNER DECISION' occurrences in §1: 46 (v3: 46) | PASS |
| 'OWNER DECISION' lines after §1: 3, each only refers to an existing decision (D-C1, CU-1) or to Q-01 (manual review) | PASS |
| approval items in §4 tables: 44; duplicate IDs: none | PASS |
| retired IDs reused as items: none | PASS |
| dependencies on undefined items: none | PASS |
| check A (cycles) over 40 edges: no cycle | PASS |
| T→S edges: none; S→T edges: [('Q-S6', 'Q-T3')] | PASS |
| Q-S6 depends on Q-UI1 | PASS |
| Q-R4 has no approval dependency on M3 (deps: [], alternative recorded: True) | PASS |
| requirement IDs referenced: 42 of the 74-ID namespace; invalid: none | PASS |
| R-b / R-c appear only as the §1.2 owner decisions and one note | PASS |
| exception records carry the 'not a safety finding' wording | PASS |

**Not executed:**
- no test in §7 exists or was run;
- the cross-platform determinism of the IDs was not tested;
- the architectural edge review (check B) is manual;
- the release-stage graph from v3 was not rerun, because no stage dependency changed in this revision.
