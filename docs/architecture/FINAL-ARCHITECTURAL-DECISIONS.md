# REALITY OS — Final Architectural Decisions

> **Reference document only. This document records agreed architectural decisions. It does not authorize implementation or modify the main architecture plan.**

Recorded: 2026-11-23, at the end of the development session, before pausing development.
Main plan (unchanged by this document): [v2-review-and-plan.md](v2-review-and-plan.md) (revision 3.1).
Sources: [s0-baseline.md](s0-baseline.md), [personal-intelligence-proposal.md](personal-intelligence-proposal.md), [personal-intelligence-review.md](personal-intelligence-review.md), [PROJECT-HANDOVER-REPORT.md](PROJECT-HANDOVER-REPORT.md).

## 0. Decision status: what is agreed, and what was only presented

To avoid overstating agreement, each item below carries one of these labels:

| Label | Meaning |
|---|---|
| **OWNER DECISION** | Stated by the owner in writing during the session (quoted or closely paraphrased in §1) |
| **PRESENTED FORM** | The concrete design proposed in response to an owner decision and presented in the final decision matrix. The owner asked for this document to preserve it, but has **not** confirmed it item by item. |
| **OPEN** | Not yet decided |

### Owner decisions on record (2026-11-23)

1. "Accept K1 through K5, subject to their documented safeguards and tests."
2. Accept K6 only after changing the proposal:
   - personal profiles, cognitive patterns, working patterns, and private learning histories must never be transmitted to external AI providers;
   - explicit consent does not override this mandatory privacy boundary;
   - do not automatically inject personal profiles or generated personal skill instructions into cloud-agent contexts;
   - keep personal learning local;
   - any general, non-personal agent configuration must be clearly distinguished from private personal intelligence.
3. Accept K7: implement reliable agent attribution; prevent duplicate event counting; test overlapping hooks across Claude Code and Cursor.
4. Keep Ollama optional and disabled by default until its network behavior is verified. All external network access must follow the centralized network policy.
5. Include all nine autonomous promotion conditions P1–P9 explicitly, with enforceable checks and tests.
6. Preserve all original REALITY OS requirements, including zero-cost operation, strict user isolation, local-first personal intelligence, and immutable security gates.
7. Integrate the 16 S0 corrections and the approved personal intelligence architecture into one consistent architecture plan.
   - The plan and supporting docs may be updated only after the exact proposed file changes are presented and approved.

**Earlier owner decisions still in force:**
- the zero-cost policy (no paid APIs, services, subscriptions or paid evaluations);
- clarifications C1–C4 (rev 3.1);
- minimum Python 3.10 (S0 option b);
- Antigravity CLI added, Gemini CLI kept as legacy;
- the technical review accepted as the basis for refinement.

**OPEN items:** formal approval of the presented forms below, the plan revision-4 file changes, and the commit decision.

### Refinements approved by the owner (2026-11-23, after comparing this document with `final-decision-matrix.md`)

These are **OWNER DECISIONS**. They do not turn the surrounding PRESENTED FORMS into approved decisions.

| # | Approved refinement | Where applied |
|---|---|---|
| R-a | Add the two missing planned-change details (s0-baseline; personal-intelligence docs) to §6 | §6, item 2 |
| R-b | **K7:** unknown-source events may be retained for diagnostic purposes only, and must never contribute to usage statistics, personal learning, or preference inference | §1 K7, final form item 2 |
| R-c | **K6:** additional test verifying that personal intelligence data never reaches agent skill directories, agent contexts, or external providers | §1 K6, tests |
| R-d | Preserve the distinction between approved architectural decisions and proposed implementation mechanisms | This section and the labels throughout |

---

## 1. Decisions K1–K7

### K1 — Agent observation via documented hooks
**Status:** OWNER DECISION (accepted with safeguards and tests). Concrete form: PRESENTED FORM.

**Rationale:**
- Personal Evolution (APE §1) and Personal Cognitive Intelligence (PCI §1) need usage signals, but REALITY OS does not see agent conversations.
- Transcript files are unsuitable:
  - no agent documents their schema;
  - Codex docs say the transcript format "isn't a stable interface";
  - Claude Code stores transcripts "in plaintext".
- Hook payloads are documented and structured per event, for all five agents (see review §1.1).

**Final form:**
- Observation happens **only** through documented agent hook payloads. Session and transcript files are **never read**; `transcript_path` is never opened.
- Adapters:
  - `explicit` (user input);
  - `reality-activity` (REALITY OS's own actions);
  - `hook:<agent>` (Claude Code, Codex, Cursor, Antigravity CLI, Gemini CLI legacy), each built only from that agent's official docs.
- Installing a hook changes an agent's configuration, so it is a **Level-4 action**: explicit consent per agent and per scope (user/project). The user sees the exact config file, the hook entry, the events, the fields kept and dropped, the other agents that may run it, and how to undo it.

**Safeguards:**
- Backup of the agent config before any change; a `--manual` option prints the snippet for the user to paste.
- Revoking removes only the REALITY OS entry; revoking inside the agent is also detected.
- Prompt text is processed in memory by deterministic, published rules into signal flags, then discarded. It is never written, logged or passed to another process.
- `user_email` (present in Cursor payloads) is never kept. `tool_input`, `tool_response`, file paths, `cwd` and `workspace_roots` are read in memory and dropped.
- Only user-prompt events can produce preference or cognitive flags (preference-injection defense). A prompt matching the policy's injection patterns produces no flags.
- Off by default. Each adapter is marked "verified" only after a manual check by the owner, recorded with agent version and date.

**Tests:**
- Socket guard: zero network connections.
- AST scan: no network or process APIs in the hook script.
- Stored fields exactly equal the declared fields.
- Revoke restores the config byte-for-byte.
- Preference-injection fixtures produce no events.

**Phases:** S9a (`explicit`, `reality-activity`), S9b (`hook:<agent>` adapters + consent flow).

### K2 — Level-3 autonomous promotion
**Status:** OWNER DECISION (accepted); P1–P9 explicitly required by the owner.

**Rationale:**
- APE §7 Level 3 allows promoting low-risk personal optimizations when the user enabled it and all mandatory tests pass.
- Deterministic tests cannot prove that *new* instructions are safe. Level 3 is therefore limited to transformations that preserve behavior.

**Final form:** Level 3 may promote only transformations **T1–T3**, and only when **all** of P1–P9 pass (§2):

| Class | What it does |
|---|---|
| **T1** Progressive disclosure | Move long content from `SKILL.md` to `references/` and link it |
| **T2** De-duplication | Remove repeated passages |
| **T3** Structure normalization | Headings, lists, whitespace |

Everything else is **Level 2** (experimental) + human approval: added edge cases, error handling, rewording, and local-model drafts.

**Safeguards:** fail-closed (any check error = no promotion); the checks live in the hash-protected unified policy; L3 is off by default.

**Tests:** one rejection test per condition P1–P9; one refusal test per prohibited change (§2.2).

**Phases:** S1 (definitions in policy), S12b (engine).

### K3 — Optional encrypted personal profiles
**Status:** OWNER DECISION (accepted).

**Rationale:**
- PCI §4 asks for local encryption where appropriate.
- The Python standard library has no symmetric encryption (its crypto modules are only `hashlib`, `hmac` and `secrets`).

**Final form:**
- Optional per-profile encryption using the optional, open-source `cryptography` library (Apache-2.0 / BSD).
- AES-GCM with a random nonce per field.
- A random 256-bit data key, wrapped by a key derived from the passphrase with stdlib `hashlib.scrypt` (Argon2id if the user installs a library for it). Availability of scrypt is checked at runtime.
- Not Fernet: Fernet stores the creation time in plaintext.
- Default (unencrypted): OS file permissions + recommended full-disk encryption.

**Safeguards:**
- No custom cryptography.
- Key in memory only while unlocked; a lost passphrase means the data cannot be recovered (stated at creation); an optional user-held recovery key.
- Crypto-shredding on deletion.
- Directory 0700 and files 0600 always.

**Tests:**
- Wrong passphrase → no data readable.
- No plaintext in the DB file (byte scan).
- After deletion, ciphertext cannot be decrypted.

**Phase:** S9c.

### K4 — One Evolution Core with scopes
**Status:** OWNER DECISION (accepted).

**Rationale:** global evolution (S12) and personal evolution (APE §2) would otherwise duplicate the engine.

**Final form:** `EvolutionCore.run(proposal, scope, approval_rule)` with `scope ∈ {global, personal:<profile-id>}`. Shared code; separate stores; separate approval rules.

**Tests:** a scope cannot read or write the other scope's store.

**Phase:** S12a.

### K5 — Only confirmed preferences used by default
**Status:** OWNER DECISION (accepted).

**Rationale:** PCI §1 requires separating observed behavior from confirmed preferences; APE §1 says a single interaction is not a permanent preference.

**Final form:**
- Explicit and confirmed (or user-edited) preferences are used by default.
- Candidate patterns are used only if the user enables "use unconfirmed patterns", and are labeled as such.
- Lifecycle: observed → candidate → confirmed / rejected / edited → expired.
- Published thresholds (review §4.3): candidate needs support ≥ 3 on ≥ 2 distinct days and consistency ≥ 0.6. Higher bands still require confirmation.

**Tests:** lifecycle state machine; nothing is used before confirmation; a rejected pattern is not re-proposed (180 days).

**Phase:** S9a.

### K6 — Privacy boundary and P/G separation
**Status:** OWNER DECISION (the boundary, verbatim in §0). The P/G mechanism is the PRESENTED FORM.

**Rationale:**
- The earlier proposal let a "working-style skill" carry confirmed preferences into the agent's context. The agent sends its context to its model provider, which would transmit personal intelligence externally.
- The owner ruled that this is forbidden, and that consent does not override it.

**Final form:**
1. **Mandatory boundary (cannot be overridden by consent):**
   - personal profiles, cognitive patterns, working patterns, decision patterns, observations and private learning histories never enter any agent context;
   - they are never sent to any AI provider and never exported;
   - no automatic injection of personal profiles or generated personal skill instructions into cloud-agent contexts.
2. **The "working-style skill" is removed.**
3. Personal intelligence acts **only inside REALITY OS, locally:** recommendations, composer ranking, library ordering, and the optional local model (localhost).
4. **Two type-level classes:**

   | Class | What it is | Allowed | Never |
   |---|---|---|---|
   | **P — Private intelligence** | Profiles, observations, patterns, preferences, histories, and any personal skill that has not passed the gate | Local use inside REALITY OS | Export; activation into any agent folder; inclusion in any agent context |
   | **G — General, non-personal configuration** | Generic skills with no personal content | Manual activation by the user (a Level-4 action), with the agent-specific notice | Containing preference or pattern statements, or personal data |

5. **De-personalization gate.** A personal skill derived from a recurring workflow becomes **G** only after passing this gate, which applies:
   - the same PII and confidential-data scan as the contribution exporter (emails, phone numbers, URLs, user paths, hostnames, IPs, profile names and terms, project and repo names, secrets);
   - the re-identification checks (rare tokens absent from the public catalog vocabulary, user-specific workflow sequences, timestamps, quoted user text);
   - a rejection of any preference or pattern statement.

   A skill that fails stays **P** and is used locally only.
6. **Residual limit, stated in activation docs:** any activated skill, even a G skill, exposes its name and description to the agent and therefore, indirectly, to its provider.

**Tests:**
- P objects are rejected by the activation and export paths (type tests).
- Each gate fixture blocks: PII, rare tokens, user-specific sequences, preference phrases.
- A G skill passes only with a clean gate report.
- **(OWNER DECISION R-c)** A test verifies that personal intelligence data **never reaches agent skill directories, agent contexts, or external providers**.

**Phases:** S1 (boundary in the unified policy), S9a, S11 (activation), S12b (personal skills).

### K7 — Agent event attribution and de-duplication
**Status:** OWNER DECISION (accepted with attribution, de-duplication and overlap tests). Mechanism: PRESENTED FORM.

**Rationale:**
- Cursor loads Claude Code hooks from `.claude/settings.json`, `.claude/settings.local.json` and `~/.claude/settings.json` when "Include Third-Party Plugins, Skills, and Other Configs" is enabled. Per Cursor docs, "The setting is on by default."
- A Claude Code hook can therefore also run inside Cursor **with the same command line**, so the command line alone would mis-attribute events.

**Final form:**
1. **Attribution comes from documented event content, not from the hook command line.**
   - Cursor payloads carry the documented common field **`cursor_version`**; its presence identifies a Cursor event.
   - Each agent's documented payload shape identifies the others. Examples: Antigravity's camelCase common fields (`conversationId`, `transcriptPath`, `lastUserInput`); Codex and Claude Code's `session_id` plus their own event names.
   - The exact rules are written per agent from its official docs and verified manually before being marked verified.
2. **Unknown source (OWNER DECISION R-b):** an event that matches no documented shape is labeled `unknown`.
   - It **may be retained for diagnostic purposes only**.
   - It **must never contribute to usage statistics, personal learning, or preference inference**.
3. **De-duplication key:** `(agent, session/conversation id, event type, time bucket, payload hash)`. The same event delivered twice (e.g. by Cursor's own hook and an imported Claude Code hook) is counted **once**.
4. **At consent time:** detect whether Cursor's third-party import is on, warn that a Claude Code hook will also run in Cursor, and prevent double installation.
5. Linked to S0 correction 12: the same cross-agent "reach" logic used for skill paths applies to hooks.

**Tests:**
- Fixtures with Claude Code and Cursor payload shapes are attributed correctly.
- A shared hook firing in both agents is counted once.
- An unknown payload shape is not counted.

**Phase:** S9b.

---

## 2. P1–P9 — Level-3 autonomous promotion conditions

**Status:** required by the owner ("include all nine … explicitly, with enforceable checks and tests"). Conditions: PRESENTED FORM.

**Precondition:** the user has enabled Level 3. If not, no evaluation happens. Then **all nine** must pass.

All checks live in `reality/security/gates.py` (part of the hash-protected unified policy) and run in `GateService`, outside the candidate. Any check error means no promotion.

| # | Condition | Enforcement rule | Rejection test |
|---|---|---|---|
| **P1** | Eligible target: a personal skill (REALITY OS template or user-authored) or a license-permitted private overlay; **never an imported third-party original** | Provenance record and library origin field; originals stored read-only; a write raises | Attempted write to an original → refused |
| **P2** | Permission-neutral: no frontmatter change except `metadata.version` (no change to `name`, `description`, `allowed-tools`, `compatibility`, `license`, hooks, `paths`, or agent-specific fields) | Field-by-field frontmatter diff | Changing `allowed-tools` or `description` → refused |
| **P3** | No executable change: no added, removed or changed file under `scripts/`; no new or changed shell/Python/JS fenced code block; no new tool-invocation instructions | File-tree diff + fenced-block diff + instruction pattern list | Adding a script or a shell block → refused |
| **P4** | No new external connection: no new URL, host, IP, email or MCP server reference anywhere in the diff | URL/host extractor on the diff | A new link → refused |
| **P5** | Security not worse: no finding of any status (confirmed / potential / suspicion) that the original lacks; risk class not higher | Finding-set comparison from the unified scan | A new `suspicion` finding → refused |
| **P6** | Behavior-preserving (T1–T3 only): the normalized instruction set is preserved (moves to references and removal of duplicates allowed); completeness and instruction coverage not lower | Sentence-multiset equivalence + completeness + coverage | Removing an instruction sentence → refused |
| **P7** | No regression: every deterministic scenario that passed on the original passes on the candidate under the **same scenario-manifest hash** | Manifest A/B comparison | A regressed scenario → refused |
| **P8** | Efficiency: token estimate (same tokenizer, same kind) ≤ original; diff ≤ 30% of the body | Token engine + diff size | Higher estimate, or a 31% diff → refused |
| **P9** | Reversible and reported: previous version stored content-addressed (SHA-256); rollback dry-run verified (hash match) before promotion; user notified with a diff link; audit-log entry written | Version store + rollback self-test + log | A failed rollback dry-run → refused. Promote then roll back → byte-identical. |

### 2.1 Rollback and regression protection
- Versions are stored as `sha256 → content` with parent links.
- `reality skill rollback <skill> [--to <sha>]` restores the bytes, verifies the hash, and logs the action.
- Automatic rollback happens when the user rejects a promotion, when a later re-check under a new policy or manifest shows a regression, or when an integrity hash does not match.

### 2.2 Never allowed through L1–L3 (Level 4 only, explicit human approval each time)
- Security policies, gates, the policy manifest, the validator, the framework, CI, the zero-cost allow and deny lists.
- Permissions: `allowed-tools`, hooks, scripts, agent configs, file modes.
- New external connections: URLs, hosts, MCP servers, network-capable code.
- Modification or redistribution of imported third-party originals.
- Activating a skill, installing third-party content, sharing data, deleting user data.

Each item has a refusal test, and the refusal reason is logged.

### 2.3 Approval levels (reference)

| Level | Allowed |
|---|---|
| **L1** | Analyze and recommend locally |
| **L2** | Isolated experimental versions + free deterministic tests |
| **L3** | T1–T3 promotion under P1–P9, only if enabled by the user |
| **L4** | Never autonomous |

---

## 3. The 16 S0 corrections

**Status:** the owner instructed "Integrate the 16 S0 corrections … into one consistent architecture plan". Integration into the plan is **OPEN** (it requires the file-change approval). Details and sources: [s0-baseline.md §6](s0-baseline.md).

| # | Correction | Decision | Implementation phase |
|---|---|---|---|
| 1a | Antigravity reads skill folders one level deep, so activation places each skill directly in `skills/` | Integrate | S11 |
| 1b | Antigravity support for `references/` and `assets/` is not stated; L1 profile shows "unknown" | Integrate | S11 |
| 2 | GitHub limits confirmed: 60/h unauthenticated; 5,000/h with a token; search 10/min unauthenticated, 30/min authenticated | Integrate; remove [UNVERIFIED] | plan §0.2 |
| 3 | A conditional request returning 304 does not count against the primary limit **only when authenticated** | Integrate | S3, S8 criteria |
| 4 | `raw.githubusercontent.com` limits are not stated, so raw downloads are treated as rate-limited | Integrate: per-run budget + back-off on 429 | S3, S8 |
| 5 | GitHub Actions on private repos: blocked, not billed, without a payment method; free for public repos with standard runners | Integrate | plan §0.2 |
| 6 | GitHub Pages free terms not stated | Integrate; Pages optional and off | plan §0.2 |
| 7 | OSV: no limits currently; key, cost, terms and data license not stated | Integrate; OSV off | S2 (research before any enablement) |
| 8 | Hugging Face: free download not explicitly stated; anonymous limits documented | Integrate; prefer user-provided tokenizer files | S4 |
| 9 | Licenses confirmed: `tokenizers` Apache-2.0, `tiktoken` MIT | Integrate; remove [UNVERIFIED] | S4 |
| 10 | `tiktoken.get_encoding()` downloads through `requests`, bypassing `net.py` | Integrate: never call it; local files only; socket-guard test | S4 |
| 11 | Manual L3 methods per agent recorded (`/skills`, `/skills list` / `gemini skills list`, Cursor Customize → Skills, Antigravity `/skills`); not claimed to be model-free | Integrate | plan §15 |
| 12 | L2 recorded **per path**, with the agents each path reaches | Integrate; linked to K7 | §15, S11 |
| 13 | Per-agent frontmatter profiles; REALITY OS skills stay spec-strict (FD001) | Integrate | S11 |
| 14 | Plan text updated to Python 3.10 | Integrate | plan §1, §14 |
| 15 | Agent-specific activation notice (e.g. Cursor may run scripts without asking; Gemini asks consent) | Integrate; linked to K6 (the notice also says the agent will see a G skill) | §0.3, S11 |

---

## 4. Ollama, local models and network policy

**Status:** OWNER DECISION (Ollama off by default until verified; all network access through the central policy).

- **Ollama:**
  - optional, **disabled by default**, and not recommended until its network and telemetry behavior and its localhost-only binding are verified from an official source. Its FAQ URL returned 404 on 2026-11-23.
  - REALITY OS never starts, installs or downloads a model runtime or model.
  - Local-model results never count toward agent compatibility levels L3/L4 and are always labeled.
- **Network policy:**
  - Every outgoing connection goes through `reality/net.py`. It has an allowlist: `api.github.com`, `raw.githubusercontent.com`, `api.osv.dev` (optional, off), `huggingface.co` (optional, off, explicit fetch with a checksum), and `127.0.0.1` / `localhost` (optional local model).
  - It has a deny list of paid AI hosts and their key variables that cannot be overridden by editing the allowlist.
  - Redirects are re-checked per hop; non-HTTPS is refused except localhost; environment proxies are ignored unless enabled in settings.
- **Bypass detection (plan §12.4):**
  - AST import scan;
  - runtime socket guard over the whole test suite (connect, `create_connection`, `getaddrinfo`);
  - pipeline-under-guard tests;
  - allow/deny tests;
  - proxy tests;
  - no-subprocess rule;
  - policy integrity hash.

## 5. Preserved requirements (unchanged)

- Zero-cost policy (plan §0).
- Trusted development tools vs untrusted imported content; imported scripts are never executed (plan §0.3).
- Token numbers are always estimates with the tokenizer named; never "actual" for vendor models (plan §8).
- Four compatibility levels L1–L4 per agent and per path (plan §15).
- Strict user isolation (review §3), local-first personal intelligence, never-exportable personal data classes, and an immutable unified security policy that evolution cannot modify (plan §7.10).

## 6. Outstanding implementation and verification requirements

**Decisions and documentation (OPEN):**
1. Owner approval of the PRESENTED FORMS in this document.
2. Presentation and approval of the exact file changes for (detail per OWNER DECISION R-a):
   - `docs/architecture/v2-review-and-plan.md` → plan **revision 4**;
   - `docs/architecture/s0-baseline.md` → **mark the 16 corrections as applied**;
   - `docs/architecture/personal-intelligence-review.md` and `docs/architecture/personal-intelligence-proposal.md` → **a header note that K6 changed and that the plan is the final reference**;
   - `docs/adr/decisions.md` → ADR-0011 … ADR-0018:

   | ADR | Topic |
   |---|---|
   | 0011 | Zero-cost |
   | 0012 | Optional extras |
   | 0013 | Encryption |
   | 0014 | Observation adapters |
   | 0015 | Approval levels + P1–P9 |
   | 0016 | Evolution Core scopes |
   | 0017 | P/G boundary |
   | 0018 | Event attribution |
3. The decision whether to commit the uncommitted work (currently one commit, `b0fec07`, and no remote).

**Verification still required (nothing assumed):**
4. Re-read the official docs for items marked [DOC-summary] in the review before building them. These include Claude Code `UserPromptSubmit` / `Stop` / `SessionStart` input fields, the Claude Code `Skill` tool name, and Cursor per-event fields.
5. Manual verification by the owner of each hook adapter on a real agent (agent version and date recorded) before marking it verified.
6. Inferred skill-use signals must be checked: Gemini `activate_skill` in `BeforeTool`, Antigravity `view_file` with `IsSkillFile`, Cursor `beforeReadFile` on `SKILL.md`.
7. Ollama network, telemetry and binding behavior; OSV terms and data license; GitHub Pages free terms; Hugging Face free-download terms; Antigravity support for `references/` and `assets/`; Antigravity pricing.
8. A real Python 3.10 runtime run (CI on a remote, or a local 3.10 interpreter).
   - On 2026-11-23, a run under the system Python 3.9.6 failed 1 test (`test_credential_reading_script_is_high_risk`) because `sys.stdlib_module_names` does not exist before 3.10. This confirms the 3.10 minimum.
9. Measured numbers (hook overhead, background budgets, storage per event) replace the design targets when built.
10. No behavioral evaluation of any skill with any agent has been performed.

**Implementation not started:** S1–S16, including all personal sub-stages (S9a, S9b, S9c, S12a, S12b, S15b), and 14 of the 15 planned skills.

**Known follow-up (code change, needs approval):** `tests/test_validate.py::test_every_real_skill_passes` iterates every entry in `skills/`, including non-directories. On exFAT, macOS `._*` AppleDouble files make it fail. Fix: iterate directories only, matching `validate.discover()`.
