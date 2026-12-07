# Personal Intelligence & Evolution — Detailed Technical Review

Status: **review for approval. The main plan, code and configuration are unchanged.** Nothing installed, nothing committed.
Date of all doc reads: 2026-11-23. Companion to [personal-intelligence-proposal.md](personal-intelligence-proposal.md). Where this review differs from the proposal, **this review supersedes it** (changes listed in §0).

Evidence labels: **[DOC]** stated in official docs (URL given) · **[DOC-summary]** from a section our reader only saw summarized, so it needs a re-read before building · **[INFERRED]** two documented facts combined, not stated directly · **[NOT STATED]** · **[IMPLEMENTED]** none yet · **[VERIFIED-MANUALLY]** none yet.

---

## 0. Changes from the proposal (because of what the docs say)

| # | Proposal said | Review now says | Why |
|---|---|---|---|
| Δ1 | An `interaction-patterns` adapter may read local agent session files | **Never read session or transcript files.** Use only documented hook payload fields. | No agent documents its transcript schema. Codex: "the transcript format isn't a stable interface" [DOC]. Transcripts are full conversations (Claude Code stores them "in plaintext" [DOC]). Hooks are documented, structured, per-event. |
| Δ2 | Adapters were passive readers | Observation **requires installing a REALITY OS hook into the agent's config**. That is an agent-configuration change, so it is a **Level-4 action**: explicit human approval, per agent, per scope | Hooks "execute shell commands with your full user permissions" (Claude Code) [DOC] |
| Δ3 | — | **New conflict K6:** an activated personal working-style skill is loaded into the agent's context, which the agent sends to its model provider | PCI 3 forbids transmitting cognitive profiles externally. See §4.6. |
| Δ4 | — | **New conflict K7:** Cursor loads Claude Code hooks by default ("The setting is on by default.") [DOC] | One installed hook can fire in two agents; events must be attributed and deduplicated |
| Δ5 | L3 allowed "low-risk optimizations" | L3 is limited to **behavior-preserving transformations** (§2.3). Adding edge cases or error handling changes behavior, so it is L2 + human approval. | Deterministic tests cannot prove that new instructions are safe |

---

## 1. Agent observation adapters

### 1.1 What the official docs say each agent exposes

| | Claude Code | OpenAI Codex | Cursor | Antigravity CLI | Gemini CLI (legacy) |
|---|---|---|---|---|---|
| Hook config (user) | `~/.claude/settings.json` [DOC] | `~/.codex/hooks.json` or `[hooks]` in `~/.codex/config.toml` [DOC] | `~/.cursor/hooks.json` [DOC] | `~/.gemini/config/hooks.json` [DOC] | `~/.gemini/settings.json` [DOC] |
| Hook config (project) | `.claude/settings.json`, `.claude/settings.local.json` [DOC] | `.codex/hooks.json` (trusted projects only) [DOC] | `.cursor/hooks.json` [DOC] | `.agents/hooks.json` [DOC] | `.gemini/settings.json` [DOC] |
| Trust model | workspace trust checked before any settings-file hook; `-p`/SDK treat the folder as trusted [DOC] | hooks hashed; new or changed hooks "skipped until trusted"; review with `/hooks` [DOC] | project hooks need a trusted workspace [DOC] | [NOT STATED] | changed hooks treated as "new, untrusted" [DOC] |
| Global off switch | `disableAllHooks` [DOC] | `[features] hooks = false` [DOC] | [NOT STATED] | per hook `"enabled": false` [DOC]; global [NOT STATED] | `/hooks disable-all` [DOC] |
| Prompt-submit event + prompt text | `UserPromptSubmit` (prompt field [DOC-summary]) | `UserPromptSubmit` with `prompt` [DOC] | `beforeSubmitPrompt` with `prompt` [DOC-summary] | common field `lastUserInput` on every event [DOC] | `BeforeAgent` with `prompt` [DOC] |
| Tool events | `PreToolUse` / `PostToolUse` with `tool_name`, `tool_input` [DOC] | `PreToolUse` / `PostToolUse` [DOC] | `preToolUse` / `postToolUse` + file and shell events [DOC-summary] | `PreToolUse` / `PostToolUse` with `toolCall.name`, `toolCall.args` [DOC] | `BeforeTool` / `AfterTool` with `tool_name`, `tool_input` [DOC] |
| **Skill-use signal** | `UserPromptExpansion` matcher: "your skill or command names" [DOC] (user-invoked). A `Skill` tool name: [DOC-summary] | [NOT STATED] | [NOT STATED]. Possible: `beforeReadFile` on a `…/SKILL.md` path [INFERRED] | `view_file` arg `IsSkillFile` [DOC] → PreToolUse on `view_file` with `IsSkillFile` [INFERRED] | Skills page: the model calls `activate_skill` [DOC] + tool events carry `tool_name` [DOC] → `BeforeTool` with `activate_skill` [INFERRED] |
| Session end/outcome | `Stop`, `SessionEnd` [DOC] | `Stop`, `SessionEnd`; `notify` on `agent-turn-complete` [DOC] | `stop`, `sessionEnd` [DOC-summary] | `Stop` with `terminationReason` [DOC] | `AfterAgent`, `SessionEnd` [DOC] |
| Payload also contains | `transcript_path`, `cwd` [DOC] | `transcript_path`, `cwd`, `model` [DOC] | `transcript_path`, `workspace_roots`, **`user_email`** [DOC] | `transcriptPath`, `workspacePaths`, `modelName` [DOC] | `transcript_path`, `cwd` [DOC] |

**Status for every cell: [IMPLEMENTED] none · [VERIFIED-MANUALLY] none.** Each adapter will be built only from these docs and then checked against a real local run by you (manual verification, recorded with agent version and date) before it is marked verified.

### 1.2 Exact data sources REALITY OS will use

| Adapter | Source | Fields kept | Fields read in memory then dropped | Never touched |
|---|---|---|---|---|
| `explicit` | REALITY OS UI/CLI: profile, feedback, approvals, corrections | all (they are already structured and user-authored) | — | — |
| `reality-activity` | REALITY OS's own actions: search, compose, install, activate, rollback | action, skill id, timestamp, outcome | free-text queries → reduced to catalog terms | — |
| `hook:<agent>` | The documented hook payload of the agent (§1.1), delivered to a REALITY OS hook script | `agent`, `agent_version` if present, `event`, `timestamp`, `skill_name` (when the event identifies one), `tool_category` (mapped to read/write/shell/mcp/other), `outcome`, `session_hash` (salted hash of the session id), and **signal flags** derived from prompt text (§1.3) | prompt text, `tool_input`, `tool_response`, file paths, `cwd`, `workspace_roots`, `model` | `transcript_path` (never opened), `user_email` (never kept), conversation files, any other file |

### 1.3 How prompt text is processed (Δ1, data minimization)

- The hook script receives the prompt on stdin, applies **deterministic, published rules** (e.g. "asks for comparison", "asks for sources", "asks for shorter", "asks for steps", "rejects explanation", "prefers free option"), and writes only the resulting flags.
- The prompt string is never written to disk, never logged, and never passed to another process.
- If the user enables the optional local model, classification happens in the **later** processing step, not in the hook, and only on the flags plus an optional redacted snippet (≤80 characters, off by default, PII-scrubbed).
- **Preference injection defense:** only user-prompt events can produce cognitive or preference flags. Tool outputs and file contents never do. A prompt that matches the policy's injection patterns produces no flags.

### 1.4 Consent: how it is obtained and revoked

| Step | Mechanism |
|---|---|
| Global switch | `personalization` off by default; turning it on starts nothing except the `explicit` and `reality-activity` adapters |
| Per agent, per scope | `reality observe enable <agent> --scope user\|project`. It shows: the exact config file to change, the exact hook entry, the events, the fields kept and dropped, which **other agents** may also run it (K7: Cursor loads Claude Code hooks), and how to undo it. It is a Level-4 action: it needs explicit confirmation typed by the user. |
| Install method | REALITY OS writes **only** its own clearly marked entry, makes a backup of the config file first, and verifies the result by re-reading it. Alternative: print the snippet for the user to paste themselves (`--manual`). |
| Per category | Signal categories (thinking / working / decision / skill-use) each have their own toggle; forbidden categories cannot be toggled on |
| Revoke | `reality observe disable <agent>` removes exactly the REALITY OS entry (and restores the backup if the file was otherwise unchanged), stops processing, and offers to delete that adapter's data. Revoking in the agent itself (e.g. Codex `/hooks`, Gemini `/hooks disable`, Claude `disableAllHooks`) also works; REALITY OS detects the missing events and shows "observation inactive". |
| Visibility | `reality observe show` lists every collected event with its fields; the dashboard shows the same |

### 1.5 How observation stays local

1. The hook script is part of REALITY OS's runtime: stdlib only, **no network modules** (AST test, plan §12.4), **no process spawning** (plan §0.3).
2. It appends one JSON line to a spool file in the active profile directory (0600) and exits. It never waits on anything else. **Design target:** under 100 ms per event, to be measured in the stage that builds it. Not a claim.
3. Batch processing reads the spool, applies the rules, writes to `personal.db`, and truncates the spool, all under the socket guard in tests.
4. Nothing is exported. The data classes are never-exportable (proposal §7).
5. **Honest limit:** the agent itself sends prompts to its own model provider as part of its normal work. REALITY OS observing it adds no transmission, but cannot prevent the agent's own.

---

## 2. Autonomous promotion (Level 3)

### 2.1 The nine mandatory conditions

L3 is evaluated only if the user turned L3 on (precondition, checked first). Then **all nine** must pass. The checks live in `reality/security/gates.py` (hash-protected policy, plan §7.10) and run in `GateService`, outside the candidate.

| # | Condition | Enforcement (deterministic) |
|---|---|---|
| P1 | **Eligible target:** the skill is personal (authored by REALITY OS templates or by the user) or a license-permitted private overlay. Never an imported third-party original. | Provenance record + library origin field; originals are read-only in the store; a write attempt raises |
| P2 | **Permission-neutral:** frontmatter unchanged except `metadata.version`; no change to `name`, `description`, `allowed-tools`, `compatibility`, `license`, hooks, `paths`, or any agent-specific field | Field-by-field frontmatter diff |
| P3 | **No executable change:** no added, removed or changed file under `scripts/`; no new or changed fenced code block in a shell, Python or JS language; no new tool-invocation instructions | File-tree diff + fenced-block diff + instruction pattern list |
| P4 | **No new external connection:** no new URL, host, IP, email, or MCP server reference anywhere in the diff | URL/host extractor on the diff |
| P5 | **Security not worse:** the unified scan of the candidate yields no finding of any status that the original lacks; risk class not higher | Finding-set comparison |
| P6 | **Behavior-preserving transformation only (Δ5):** the normalized instruction set is preserved (every imperative sentence of the original appears in the candidate, allowing moves to references and removal of exact or near-exact duplicates); completeness and instruction coverage not lower | Sentence-multiset equivalence check + completeness + coverage |
| P7 | **No regression:** every deterministic scenario that passed on the original passes on the candidate under the **same manifest hash** | Manifest A/B (plan §12.1) |
| P8 | **Efficiency:** token estimate (same tokenizer, same kind) ≤ original; diff ≤ 30% of the body | Token engine + diff size |
| P9 | **Reversible and reported:** the previous version stored content-addressed; rollback dry-run verified (hash match) before promotion; user notified with a diff link; the promotion written to the personal audit log | Version store + rollback self-test + log |

**Fail-closed:** any check error = no promotion.

### 2.2 Explicit prohibitions (never by L1–L3; L4 only, with human approval)

- Changes to security policies, gates, the policy manifest, the validator, the framework, CI, or the zero-cost lists.
- Permission changes: `allowed-tools`, hooks, scripts, agent configs, file modes.
- New external connections: URLs, hosts, MCP servers, network-capable code.
- Any modification of imported third-party originals, and any redistribution.
- Activating a skill, installing third-party content, sharing data, deleting user data.

A test exists for each item: an attempted change through the L3 path is refused, and the refusal reason is logged.

### 2.3 What L3 may promote (allowed transformation classes)

| Class | Example | Why behavior-preserving |
|---|---|---|
| T1 Progressive disclosure | Move a long example table from `SKILL.md` to `references/examples.md` and link it | Same instructions; content still reachable |
| T2 De-duplication | Remove a paragraph repeated in two sections | P6 checks equivalence |
| T3 Structure normalization | Heading levels, list formatting, whitespace | No sentence changes |

Everything else, including added edge cases, error handling, rewritten wording and local-model drafts, is **L2: experimental + human approval.**

### 2.4 Rollback and regression protection

- **Store:** every version is saved as `sha256 → content`; `personal_skill_versions(skill, version, sha256, parent_sha256, origin, level, created_at)`.
- **Rollback:** `reality skill rollback <skill> [--to <sha>]` restores the bytes, verifies the hash, re-activates in the same agent paths, and logs it.
- **Automatic rollback triggers:** the user rejects the promotion; a later re-check under a new policy or manifest shows a regression; an integrity hash mismatch.
- **Regression gate:** all scenarios under the frozen manifest; plus the security re-scan on every policy-version change.
- **Demonstration tests:**
  - promote → verify the active hash equals the candidate → rollback → verify the active hash equals the original;
  - plant a regression → promotion refused;
  - corrupt a stored version → integrity error, no activation.

---

## 3. Multi-user isolation

### 3.1 Threat model

| ID | Adversary / risk | In scope | Defense |
|---|---|---|---|
| T1 | Another OS user on the same machine | yes | OS permissions: profile dirs 0700, files 0600; REALITY OS resolves only the current user's home |
| T2 | Another person using a different REALITY OS **profile in the same OS account** | yes | Without encryption: logical isolation only (stated limit). With encryption: per-profile key + passphrase (§3.3). |
| T3 | Malicious skill content trying to plant preferences or read profiles | yes | Preference-injection rules (§1.3); imported content never executed; profile APIs bound to the active profile |
| T4 | REALITY OS code or a dependency leaking data | yes | `net.py` allowlist, socket guard, AST network and process scans, never-exportable data classes |
| T5 | Agent vendors receiving personal data | partly | REALITY OS sends nothing. The agent sends its own context, including an activated working-style skill (K6, §4.6). |
| T6 | Malware or another program running as the same OS user | **out of scope** | Cannot be defended in-process; stated plainly. Full-disk encryption + OS account separation recommended. |
| T7 | Device theft / disk forensics | partly | Full-disk encryption (OS) recommended; optional per-profile encryption; crypto-shredding on delete |

### 3.2 Several REALITY OS users in one OS account

- **Layout:** `~/.reality-os/profiles/<profile-id>/` containing `personal.db`, `spool/`, `library/`, `versions/`, `exports/`. There are no shared tables or files between profiles. `catalog.db` is shared only because it is public data.
- **Selection:** the active profile is explicit (`reality profile use <id>`). Every personal API takes a `ProfileHandle` that the profile manager issues after unlocking. There is no API that accepts a raw path or another profile's id.
- **Hooks:** the hook script writes to the spool of the profile bound at install time. If two people share one OS account *and* one agent config, their agent events cannot be told apart. This is **stated as a limit:** for real separation, use separate OS accounts.
- **Recommendation shown at profile creation:** "Profiles in one OS account protect against accidental mixing. Against a person using your login, use encryption with a passphrase, or separate OS accounts."

### 3.3 Encryption, key management, access control, deletion

| Topic | Design | Facts behind it |
|---|---|---|
| Default | No app-level encryption; OS permissions; recommend full-disk encryption | — |
| Optional encrypted profile | Per-profile random 256-bit **data key**; sensitive columns (observation payloads, preferences, notes, snippets) encrypted with **AES-GCM** from the optional `cryptography` library. Row ids, timestamps and types stay plain for indexing, which is stated. | Python's stdlib crypto modules are only `hashlib`, `hmac` and `secrets`; no symmetric cipher [DOC]. `cryptography` provides AESGCM [DOC], is dual Apache-2.0/BSD licensed [DOC], and ships compiled wheels for macOS, Windows and Linux [DOC]. |
| Key wrapping | Data key wrapped by a key derived from the passphrase with **scrypt** (`hashlib.scrypt`, stdlib; parameters stored with the salt). Argon2id is used instead if the user installs a library for it. | `hashlib.scrypt` exists (RFC 7914) [DOC]; availability conditions [NOT STATED], so it is checked at runtime. `cryptography` docs recommend Argon2id for passwords [DOC]. |
| Not Fernet | Fernet puts the creation time in plaintext and suits in-memory data [DOC] | Use AESGCM with a random 96-bit nonce per field |
| Unlock | Passphrase at `profile use`; key in memory only for the process; auto-lock on exit; no OS keychain integration in v2 (it would need another dependency) | — |
| Lost passphrase | Data unrecoverable (stated at creation); an optional user-held recovery key file | — |
| Access control | All personal reads go through `ProfileHandle`; the hook spool is append-only from the hook and readable only by the batch processor under the same handle | — |
| Deletion | Per item, per adapter, per category, whole profile. Unencrypted: delete rows + `VACUUM` + delete files (**stated limit:** SSDs may retain remnants). Encrypted: additionally destroy the wrapped data key (**crypto-shredding**), which makes remnants unreadable. Deletion is logged without content. | — |

### 3.4 Tests for unauthorized cross-user access

| Test | Expectation |
|---|---|
| Two OS-level users simulated with two temp HOMEs | Profile A's API cannot open B's paths (path resolution refuses) |
| File modes after creation | dirs 0700, files 0600, checked on every write |
| Two profiles in one HOME: read B's observations, list B's preferences, modify B's skills, export B's data, roll back B's skill via A's handle | Every call refused; refusal logged without content |
| Path traversal in profile ids, symlinks inside a profile pointing to another | Refused |
| Encrypted profile, wrong passphrase | No data readable; no plaintext in the DB file (byte scan) |
| Crypto-shredding | After delete, the data key is gone; ciphertext no longer decryptable |
| Hook bound to profile A while B is active | Events go only to A's spool |
| Composer and recommendations | Receive only the active profile's `PersonalContext` |
| Export | Bundle contains only the active profile's allowed classes |
| Network during all of the above | Zero connections (socket guard) |

---

## 4. Personal data governance

### 4.1 Data inventory

| Data | Collected from | Stored where | Retention (default, user-changeable) | Processed by | Deleted by |
|---|---|---|---|---|---|
| Declared interests, goals, domains | user | `personal.db.interests` | until deleted / optional expiry | matching, composer | user, per item |
| Feedback & decisions on recommendations | user | `feedback` | 365 days | lifecycle, matching | user; retention job |
| Preferences (explicit) | user | `preferences` (origin=explicit) | until deleted | working-style skill, matching | user |
| Hook events (structured) | agent hooks | `spool` → `observations` | 180 days | pattern detection | retention job; user |
| Signal flags from prompts | hook rules | inside `observations` | 180 days | pattern detection | as above |
| Redacted snippets (optional, off) | hook rules | `observations.snippet` (encrypted if enabled) | 30 days | optional local model | as above |
| Candidate / confirmed patterns | pattern detection | `patterns` | candidates 90 days without new evidence; confirmed until deleted | lifecycle | user; retention |
| Personal skill versions, proposals, experiments, performance history | evolution | `versions/`, `personal.db` | until deleted (versions pruned after N=20 per skill, keeping active + previous) | evolution, rollback | user |
| Audit log | all personal components | `personal_events` | 365 days | review UI | user (deleting it is logged as a count only) |
| **Never collected** | — | — | — | — | prompt text, transcripts, file contents, tool inputs and outputs, emails, paths, any forbidden category |

### 4.2 Explicit vs inferred

| Kind | Origin | Effect | Label in UI |
|---|---|---|---|
| Explicit preference | user typed or confirmed | used by default | "You said" |
| Confirmed pattern | inferred, then confirmed by the user | used by default | "You confirmed" |
| Candidate pattern | inferred, thresholds met | **not used** unless "use unconfirmed patterns" is on; shown for review | "We noticed (unconfirmed)" + evidence count |
| Observation | single events | never used directly | visible in `observe show` |

### 4.3 Confidence thresholds (deterministic, published)

For a candidate pattern *p* in context *c*:
- `support` = number of supporting events;
- `days` = distinct days with support;
- `contradictions` = events showing the opposite (e.g. "asked for more detail" vs "asked for shorter");
- `consistency` = support / (support + contradictions).

| Band | Rule (all must hold) | Effect |
|---|---|---|
| none | support < 3 or days < 2 | not shown |
| low | support ≥ 3, days ≥ 2, consistency ≥ 0.6 | shown as candidate |
| medium | support ≥ 6, days ≥ 3, consistency ≥ 0.75 | shown with a suggestion to confirm |
| high | support ≥ 10, days ≥ 5, consistency ≥ 0.85 | still requires confirmation to be used by default |

- Patterns are scoped to their context (task category, domain); there are no global traits.
- The thresholds are policy values; users can raise them, not lower them below the floor.
- A local-model classification counts as **one** event at most, never more, and is marked by its source.

### 4.4 Correction mechanisms

- confirm / reject / edit / scope-limit ("only in research tasks") / expire / delete with evidence;
- a rejection suppresses the same pattern for 180 days unless the user re-enables it;
- an edit becomes an explicit preference;
- every correction is logged and immediately regenerates the working-style skill draft, which stays inactive until the user activates the new version.

### 4.5 No external transmission (personal data)

- `net.py` allowlist has no endpoint that accepts personal data (GitHub reads, OSV queries of package names only, Hugging Face file downloads, localhost model).
- Discovery queries are never built from the profile (test).
- Never-exportable data classes (type-level).
- The contribution exporter writes local files only.
- Tests: socket guard around every personal operation; a request-body scan in `net.py` tests that refuses any body containing profile-store values.

### 4.6 Conflict K6: the agent receives what it loads

An activated working-style skill (proposal §5) becomes part of the agent's context, and the agent sends context to its model provider. Options for your decision:

- **(a)** Allowed with explicit consent at activation, a full preview of the exact text, only explicit or confirmed preferences, no observations or history, and a size cap (default ≤ 300 static tokens);
- **(b)** Not allowed: personal intelligence affects only REALITY OS's own recommendations and composer, and nothing reaches the agent;
- **(c)** Allowed only for agents configured to use a local model.

Recommendation: **(a)**, with the notice: "This text will be read by <agent> and sent to its model provider like any other instruction."

---

## 5. Zero-cost operation: dependencies and resources

### 5.1 Dependencies

| Dependency | Required? | License | Used for | Network behavior |
|---|---|---|---|---|
| Python ≥ 3.10 stdlib (`sqlite3`, `json`, `hashlib`, `hmac`, `secrets`, `urllib`, `ast`, `unittest`) | **required** | PSF | everything in the core | only via `net.py` |
| SQLite (bundled with Python) | required | public domain | local stores | none |
| `tokenizers` | optional | Apache-2.0 [DOC] | token estimates | `from_file` only; verified by socket guard |
| `tiktoken` | optional | MIT [DOC] | token estimates | `get_encoding()` downloads [DOC] → never called; local files only |
| `cryptography` | optional | Apache-2.0 / BSD [DOC] | encrypted profiles | none expected; verified by socket guard |
| Local model runtime, e.g. Ollama | optional, user-installed and user-started | MIT [DOC] | classification, drafting | REALITY OS talks to `localhost` only. The runtime's own telemetry and binding behavior: **[NOT STATED]** (its FAQ URL returned 404), to be checked before recommending it. |
| Agent CLIs (Claude Code, Codex, Cursor, Antigravity, Gemini) | not dependencies | vendor terms | the user's own tools | not called by REALITY OS |
| GitHub API, OSV, Hugging Face | optional services (plan §0.2) | — | discovery, vulnerability lookup, tokenizer files | via `net.py` |

There is no paid service anywhere, and the core runs with the standard library alone.

### 5.2 Hardware and resources (targets, not claims)

| Component | Design target | Status |
|---|---|---|
| Hook script per event | ≤ 100 ms wall time, ≤ 1 KB written | to be measured when built |
| Batch processing | incremental; idle cycles do no work; default budget 30 CPU-seconds per run, configurable; pause/disable | to be measured |
| Storage | ≈ 200–500 bytes per event (arithmetic estimate) → 10,000 events ≈ 2–5 MB | estimate |
| Catalog | depends on discovery scope; capped by settings | to be measured |
| Optional local model | depends entirely on the model and runtime; Ollama's README gives no RAM guidance **[NOT STATED]** | REALITY OS will show the chosen runtime's own stated requirements, and never download a model by itself |

---

## 6. Architecture integration

### 6.1 Engines, responsibilities and interfaces

| Engine | Responsibility | Provides | Consumes | Must not |
|---|---|---|---|---|
| Global Intelligence | discovery, catalog, versions, graph | `CatalogQuery` | `net.py` | read personal stores |
| Security Intelligence | unified policy, scans, gates, L1–L4 rules | `GateService.check()` | artifacts | accept changes from engines |
| Token Efficiency | estimates, static efficiency findings | `estimate()`, `findings()` | text | persist; use network |
| Completeness | 10-element analysis | `assess()` | text | — |
| Evaluation harness | manifests, deterministic scenarios, optional local model | `run(manifest, candidate)` | candidates | execute imported scripts; paid calls |
| Evolution Core | proposals, experiments, promotion per scope | `EvolutionCore.run(proposal, scope)` | GateService, harness | change policy; bypass scope rules |
| Personal Intelligence | adapters, observations, patterns, preferences, profiles, consent | `PersonalContext`, `ProfileHandle` | hook spools, user input | share; infer forbidden categories |
| Personal Evolution | needs, personal proposals, template skills, L1–L3 | uses Evolution Core with `scope=personal` | PersonalContext, CatalogQuery | touch originals; L4 actions |
| Composer | workflows | composites | CatalogQuery, PersonalContext | read raw observations |
| Contribution Exporter | sanitized local bundles | files | personal versions | transmit; export never-exportable classes |
| Scheduler | runs discovery (global) and personal jobs with budgets | — | settings | run paid or network jobs outside `net.py` |

### 6.2 Duplicated functionality found and resolution

| Duplicate | Resolution |
|---|---|
| Security rules in validator and analyzer (W1) | One policy module (S1) |
| Global evolution (S12) and personal evolution (APE) | One Evolution Core with scopes |
| Interest matching (S9) and cognitive patterns (PCI) | One Personal Intelligence component; preferences and patterns are two record kinds |
| Discovery monitor (S8) and personal background evolution (APE 5) | One scheduler with job scopes and budgets |
| Global audit `events` and personal events | Same code, **two stores** (by privacy design, not duplication) |
| Community PR flow and personal contribution | The exporter emits the same skill format and PR template as community contributions |

### 6.3 Fit into the 17 stages

| Stage | Personal work added | Depends on |
|---|---|---|
| S1 | L1–L4 approval levels, P1–P9 checks and forbidden categories as part of the unified policy (definitions + tests, no engine yet) | S0 |
| S3 | Profile layout, `ProfileHandle`, file modes, isolation tests T1–T2, spool format | S1 |
| S9a | Personal Intelligence: `explicit` + `reality-activity` adapters, lifecycle, thresholds, corrections, controls, retention, PersonalContext | S3 |
| S9b | `hook:<agent>` adapters, one per agent, each built from §1.1 docs and **manually verified** by you before being marked verified; consent flow; K7 attribution | S9a |
| S9c | Optional encrypted profiles (`cryptography`), crypto-shredding | S9a |
| S11 | Working-style skill generation (if K6 = a), activation with preview | S9a |
| S12a | Evolution Core with global and personal scopes | S5, S10 |
| S12b | Personal Evolution: need detection, template skills, L2 experiments, L3 with P1–P9, rollback | S12a, S9a |
| S13 | Scheduler with budgets, pause and disable for personal jobs | S8, S12b |
| S14 | Composer uses PersonalContext | S9a |
| S15 | Personal dashboard: observations, patterns, consent, approvals, history | S9a–S13 |
| S15b | Contribution exporter with PII and re-identification gates | S12b |

The order of S0–S16 is unchanged; the personal work is sub-stages only.

### 6.4 All original requirements preserved

| Requirement set | Where it is preserved |
|---|---|
| Plan R1–R10, C1–C4, zero-cost (§0), compatibility levels (§15) | unchanged; hook adapters add to L3 evidence only when you verify them manually |
| APE 1–12 | §1 (observation), §2 (L1–L4, P1–P9, rollback), §3 (isolation), §4 (governance, controls), §5 (zero-cost, resources), §6 (integration), proposal §9 (tests) |
| PCI 1–8 | §1.3 + proposal §3.4 (patterns, forbidden categories), §4.2–4.4 (observed vs confirmed, corrections), §3 (isolation), §4.5 (no transmission), proposal §7 (sharing), proposal §3.3 (loop), §3.4 (cross-user tests) |

---

## 7. Decisions needed from you

| # | Decision | Recommendation |
|---|---|---|
| K1 | Observation via agent hooks (no transcript reading), each per agent, Level-4 consent | approve |
| K2 | L3 limited to behavior-preserving transformations T1–T3 under P1–P9 | approve |
| K3 | Optional encrypted profiles with `cryptography` + scrypt | approve |
| K4 | One Evolution Core with scopes | approve |
| K5 | Only explicit and confirmed preferences used by default | approve |
| K6 | Working-style skill reaching the agent: (a), (b) or (c) | (a) with preview and notice |
| K7 | Cursor's default import of Claude Code hooks: attribute and deduplicate events by agent; warn at consent | approve |
| S0 | The 16 pending S0 corrections | approve |
