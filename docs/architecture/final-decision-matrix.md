# REALITY OS — Final Decision Matrix (K1–K7, P1–P9, S0 corrections)

**Status: PRESENTED 2026-11-23 — AWAITING OWNER APPROVAL.** Nothing in this document has been applied to the architecture plan yet.

This file preserves the decision matrix that was presented to the owner in the development session, so the decisions survive outside that session. Related documents in this folder:
- [v2-review-and-plan.md](v2-review-and-plan.md) — main plan, rev 3.1
- [s0-baseline.md](s0-baseline.md) — S0 facts and corrections
- [personal-intelligence-proposal.md](personal-intelligence-proposal.md)
- [personal-intelligence-review.md](personal-intelligence-review.md)
- [PROJECT-HANDOVER-REPORT.md](PROJECT-HANDOVER-REPORT.md)

## Owner instructions this matrix responds to (2026-11-23)

1. Accept K1–K5, subject to their documented safeguards and tests.
2. Accept K6 only after changing the proposal:
   - personal profiles, cognitive patterns, working patterns and private learning histories must never be transmitted to external AI providers;
   - explicit consent does not override this boundary;
   - no automatic injection of personal profiles or generated personal instructions into cloud-agent contexts;
   - personal learning stays local;
   - general, non-personal agent configuration must be clearly distinguished from private personal intelligence.
3. Accept K7 with reliable agent attribution, no duplicate event counting, and tests of overlapping hooks across Claude Code and Cursor.
4. Ollama stays optional and disabled by default until its network behavior is verified. All network access goes through the central network policy.
5. P1–P9 must be explicit, enforceable and tested.
6. Preserve all original requirements: zero-cost, strict isolation, local-first personal intelligence, immutable security gates.
7. Integrate the 16 S0 corrections and the approved personal intelligence architecture into one consistent plan.
   - The exact file changes must be presented first and approved before any document is edited.

---

## 1. K1–K7

| # | Decision | Final form | Safeguards | Tests | Stages |
|---|---|---|---|---|---|
| **K1** | Accept | Observation only through **documented agent hooks**; session or transcript files are never read. Installing a hook is a **Level-4** action: explicit consent per agent and per scope. | Backup of the agent config before any change; `--manual` option (print the snippet for the user to paste); revoke removes only the REALITY OS entry; `transcript_path` never opened; `user_email` (Cursor payload) never kept; prompt text processed in memory and discarded | Socket guard (no network); AST scan (no network or process APIs in the hook); stored fields == declared fields; revoke restores the config byte-for-byte | S9a, S9b |
| **K2** | Accept | Level 3 limited to behavior-preserving transformations **T1–T3** (progressive disclosure, de-duplication, structure normalization) under **all** of P1–P9 | Fail-closed (any check error = no promotion); checks live in the hash-protected policy; L3 off by default | One test per P1–P9 condition; one test per prohibited change | S1 (definition), S12b (engine) |
| **K3** | Accept | Optional encrypted profiles: AES-GCM via the optional `cryptography` library; data key wrapped with a key derived by stdlib `hashlib.scrypt` | No custom cryptography; crypto-shredding on delete; directory 0700 and files 0600 always | Wrong passphrase → no data; no plaintext bytes in the DB file; after delete, data cannot be decrypted | S9c |
| **K4** | Accept | One **Evolution Core** with two scopes: global and personal | Separate stores and separate approval rules per scope | A scope cannot read the other scope's store | S12a |
| **K5** | Accept | Only explicit and **confirmed** preferences are used by default | Unconfirmed patterns are used only if the user enables it, and are labeled | Lifecycle test: nothing is used before confirmation | S9a |
| **K6** | **Accept after change** | **Mandatory privacy boundary that consent cannot override:** personal profiles, cognitive and working patterns, and learning histories never enter any agent context and are never sent to any provider. The "working-style skill" is **removed**. Personal intelligence acts only inside REALITY OS, locally: recommendations, composer, library ordering, and the optional local model. | **Two type-level classes:** **P (private intelligence)** = never exportable, never activatable into any agent; **G (general, non-personal configuration)** = generic skills, manual activation only. A personal skill derived from a recurring workflow becomes **G** only after passing a **de-personalization gate**. That gate applies the same PII and re-identification checks as the contribution exporter, and also rejects any preference or pattern statement. A skill that fails the gate stays **P** and is used locally only. | Type tests: P objects rejected by the activation and export paths; de-personalization gate fixtures (PII, rare tokens, user-specific sequences, preference phrases) each block; a G skill passes only with a clean report | S1 (boundary in policy), S9a, S11, S12b |
| **K7** | Accept | **Attribution comes from the event payload, not from the hook command line.** Reason: Cursor runs Claude Code's hooks with the same command, so the command line alone would mis-attribute events. | **Attribution:** Cursor payloads carry the documented `cursor_version` field; each agent's payload shape identifies it; an unidentifiable event is labeled `unknown` and not counted. **De-duplication:** key = (agent, session/conversation id, event type, time bucket, payload hash). **At consent time:** detect whether Cursor imports Claude Code hooks ("Include Third-Party Plugins, Skills, and Other Configs", on by default per Cursor docs) and prevent double installation. | Fixtures with Claude Code and Cursor payload shapes; a shared hook firing in both agents → **counted once**; unknown payload → not counted | S9b |

**Ollama / local models:** off by default. Not recommended until its network and telemetry behavior is verified from an official source (its FAQ URL returned 404 on 2026-11-23). REALITY OS connects only to `localhost`, through `net.py`.

**Residual limit, to be stated in the activation docs:** any skill a user activates, even a general one, exposes its name and description to the agent, and therefore indirectly to the agent's provider. This is inherent to using skills.

## 2. P1–P9: Level-3 autonomous promotion conditions

**Precondition:** the user has enabled Level 3. If L3 is off, nothing is evaluated. Then **all nine** conditions must pass.

| # | Condition | Enforcement | Test |
|---|---|---|---|
| P1 | Target is a personal skill (REALITY OS template or user-authored) or a license-permitted private overlay, **never an imported third-party original** | Provenance record; originals stored read-only | A write to an original → refused |
| P2 | Permission-neutral: no frontmatter change except `metadata.version` | Field-by-field frontmatter diff | Changing `allowed-tools` or `description` → refused |
| P3 | No executable change: no added, removed or changed scripts; no new or changed shell/Python/JS code blocks; no new tool-invocation instructions | File-tree diff + fenced-block diff + instruction patterns | Adding a script or a shell block → refused |
| P4 | No new external connection: no new URL, host, IP, email or MCP server | URL/host extractor on the diff | A new link → refused |
| P5 | Security not worse: no new finding of any status; risk class not higher | Finding-set comparison | A new `suspicion` finding → refused |
| P6 | Behavior-preserving: same instruction set (moves and duplicate removal allowed); completeness and instruction coverage not lower | Sentence-multiset equivalence + completeness + coverage | A removed instruction sentence → refused |
| P7 | No regression: every scenario that passed still passes under the **same manifest hash** | Manifest A/B | A regressed scenario → refused |
| P8 | Efficiency: token estimate (same tokenizer, same kind) ≤ original; diff ≤ 30% of the body | Token engine + diff size | Higher estimate, or a 31% diff → refused |
| P9 | Reversible and reported: previous version stored by SHA-256; rollback dry-run verified before promotion; user notified; audit-log entry written | Content-addressed store + rollback self-test | A failed rollback dry-run → refused; promote then rollback → byte-identical |

**Never allowed through L1–L3 (Level 4 only, with explicit human approval):**
- security policies, gates, the policy manifest, the validator, the framework, CI, the zero-cost lists;
- permissions: `allowed-tools`, hooks, scripts, agent configs, file modes;
- new external connections;
- imported third-party originals;
- activation, installation, sharing, deletion of user data.

## 3. The 16 S0 corrections (from [s0-baseline.md §6](s0-baseline.md))

| # | Correction | Proposed decision | Integration note |
|---|---|---|---|
| 1a | Antigravity reads skill folders one level deep, so activation places a skill directly in `skills/` | Accept | S11 |
| 1b | Antigravity support for `references/` and `assets/` not stated | Accept; L1 shows "unknown" | S11 |
| 2 | GitHub limits confirmed (60/h unauthenticated, 5,000/h token; search 10/min unauthenticated, 30/min authenticated) | Accept; remove [UNVERIFIED] | plan §0.2 |
| 3 | A 304 is free of the primary limit **only when authenticated** | Accept | Adjust S3 and S8 criteria |
| 4 | `raw.githubusercontent.com` limits not stated, so treat raw downloads as rate-limited | Accept | Per-run budget + back-off on 429 in S3 and S8 |
| 5 | Actions on private repos: blocked (not billed) without a payment method | Accept | plan §0.2 |
| 6 | GitHub Pages free terms not stated | Accept; Pages stays optional and off | plan §0.2 |
| 7 | OSV terms and data license not stated | Accept; OSV stays off | S2 research task before any enablement |
| 8 | Hugging Face free download not explicit | Accept; prefer user-provided tokenizer files | S4 |
| 9 | `tokenizers` Apache-2.0, `tiktoken` MIT confirmed | Accept; remove [UNVERIFIED] | — |
| 10 | `tiktoken.get_encoding()` downloads through `requests`, bypassing `net.py` | Accept; never call it; local files only; socket-guard test | S4 |
| 11 | Manual L3 methods per agent recorded; not claimed to be model-free | Accept | plan §15 |
| 12 | L2 recorded **per path**, with the agents each path reaches | Accept | **Linked to K7:** the same cross-agent reach logic applies to hooks |
| 13 | Per-agent frontmatter profiles; REALITY OS skills stay spec-strict | Accept | S11 |
| 14 | Update plan text to Python 3.10 | Accept | plan §1, §14 |
| 15 | Agent-specific activation notice | Accept | **Linked to K6:** the notice also says the agent will see the general skill |

## 4. Planned file changes after approval (to be presented exactly before editing)

1. `docs/architecture/v2-review-and-plan.md` → **revision 4**: one consistent plan combining rev 3.1, the matrix above, the S0 corrections and the approved personal intelligence architecture.
2. `docs/architecture/s0-baseline.md` → mark the corrections as applied.
3. `docs/architecture/personal-intelligence-review.md` and `personal-intelligence-proposal.md` → a header note that K6 changed and that the plan is the final reference.
4. `docs/adr/decisions.md` → new ADRs **0011–0018**:

   | ADR | Topic |
   |---|---|
   | 0011 | Zero-cost policy |
   | 0012 | Optional extras |
   | 0013 | Encryption option |
   | 0014 | Observation adapters via hooks |
   | 0015 | Approval levels L1–L4 + P1–P9 |
   | 0016 | Evolution Core scopes |
   | 0017 | P/G privacy boundary |
   | 0018 | Agent event attribution |

## 5. Known follow-up found during migration (needs approval; code change)

`tests/test_validate.py::test_every_real_skill_passes` iterates every entry in `skills/`, including non-directories. On exFAT drives, macOS may create `._*` AppleDouble files that make this test fail. Proposed fix: iterate directories only, matching `validate.discover()`.
