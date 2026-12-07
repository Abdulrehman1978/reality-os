# REALITY OS v2 — Review and Zero-Cost Unified Architecture Plan

Status: **revision 3.1 (zero-cost, with engineering clarifications C1–C4): proposal for final approval. No code has been changed for v2.**

### Clarifications in revision 3.1

| # | Clarification | Where |
|---|---|---|
| C1 | Trusted local development tools vs untrusted imported skill scripts | §0.3 |
| C2 | Established open-source tokenizer libraries, a fallback estimator, labeled estimates only | §8.1 |
| C3 | Every network connection through the central policy, with bypass-detection tests | §0.1, §12.4 |
| C4 | Four separate compatibility levels per agent | §15 |
| S0 | Final S0 scope, required actions, acceptance criteria | §16 |
Reviewed commit: `b0fec07` · Date: 2026-11-23

Evidence labels: **[RUN]** observed by running it in this review · **[CODE]** read in the source · **[DOC]** from official docs · **[UNVERIFIED]** must be checked (in S0) before relying on it.

### What changed in revision 3

- **Zero-cost policy added (§0).** It overrides everything else in this document.
- **Removed entirely:** paid behavioral evaluations, vendor-agent runs (`claude -p` and others), the Anthropic `count_tokens` endpoint, cost accounting, the spending guard, approvals for paid runs, the spend ledger, the price table, and webhooks (they need a hosted server).
- **Replaced with free, local means:**
  - Token counts: a static estimate plus an optional local open-source tokenizer, always labeled as estimates.
  - Behavior: deterministic automated tests, with optional locally running open-source models.
- **Unchanged:** the architecture, the 17-stage order, the security model, privacy, the admission gates, and "installation ≠ activation ≠ execution".

---

## 0. Zero-cost policy (mandatory, part of the unified policy)

**Goal:** REALITY OS is free to build, run, maintain and use. Nothing in it requires payment, a paid account, an API key for a paid service, or a subscription.

| Allowed | Forbidden |
|---|---|
| Python standard library; local files; local SQLite | Anthropic, OpenAI, paid Gemini, or any paid AI API |
| GitHub REST API within its free rate limits | Paid evaluation services; vendor-agent runs that bill the user |
| Open-source tokenizers running locally | Paid databases, paid hosting, paid cloud infrastructure |
| Optional open-source models running **on the user's own machine** (localhost only) | Mandatory sign-ups or subscriptions |
| Free public services listed in §0.2, all optional | Any "free tier" that can bill later without the user acting |

### 0.1 Enforcement (code, not just policy)

1. **One network module.** All outgoing HTTP goes through `reality/net.py`. It has a host allowlist:
   - `api.github.com` and `raw.githubusercontent.com` (discovery);
   - `api.osv.dev` (optional, off by default);
   - `huggingface.co` (optional, off by default; only for an explicit `reality tokenizer fetch`, with a checksum);
   - `127.0.0.1` / `localhost` (optional local model).

   Any other host raises an error before a connection is made.
2. **Deny list in the unified policy:** paid AI hosts (e.g. `api.anthropic.com`, `api.openai.com`, `generativelanguage.googleapis.com`, `*.openai.azure.com`, `bedrock-runtime.*`) and their key variables (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, `GOOGLE_API_KEY`).
   - A **zero-cost test** scans the repository source and fails if any of these appear outside the policy file and its tests.
   - The network module refuses them even if the allowlist is edited.
3. **No vendor-agent execution.** The runtime package has no code path that starts `claude`, `codex`, `gemini` or `cursor-agent`, or any other process (§0.3).
4. **The evolution engine cannot change any of this** (protected policy paths, §7.10).
5. **Third-party libraries must not open their own connections.** Optional libraries such as tokenizers are loaded **only from local files**. Any file they need (vocabulary, model) is downloaded through `net.py` by an explicit user command, with a recorded SHA-256 checksum, or provided by the user. Library features that fetch from the network on their own are disabled or avoided. The socket guard (§12.4) proves it.

### 0.3 Trusted development tools vs untrusted imported content (C1)

| | Trusted: project development | Untrusted: imported third-party skills |
|---|---|---|
| What | REALITY OS's own code, tests, `tools/`, CI workflows, and developer tools the maintainers choose (`python -m unittest`, `git`, linters, `uv`) | Everything inside a discovered or installed third-party skill: `SKILL.md`, references, `scripts/`, assets, dependency manifests |
| Who reviews it | Maintainers, through normal commits and CODEOWNERS | Nobody, until a human approves a specific version, and even then only as text |
| May run | Yes, normally. Developers and CI run tests and tools as in any project. | **Never automatically.** REALITY OS never executes, imports, sources or evaluates imported files. |
| Where it lives | The repository | Data stores only: the blob cache in `catalog.db` and `~/.reality-os/library/`. Files are written without the executable bit. They are never placed on `sys.path` or `PATH` and never under the repo's package directories. |

**Rules that make the boundary checkable:**

- **The runtime package `reality/` contains no process-spawning or dynamic-code APIs at all:** no `subprocess`, `os.system`, `os.exec*`, `os.spawn*`, `os.popen`, `pty`, `exec`, `eval`, `compile`, `importlib` or `runpy` on data paths. An AST test enforces this. The rule applies to the shipped runtime, **not** to `tests/`, `tools/` or CI, which are trusted development code. Tests may use `subprocess` to test the CLI itself, since that only runs project code.
- **Taint rule:** a value derived from an imported file path or content must never reach a process, import or eval API. The AST test above makes this structurally impossible in `reality/`, and a runtime test executes the full pipeline with spawn and exec functions patched to fail.
- **Activation is a copy, not a run.** When a user activates a skill for an agent, REALITY OS copies files, keeping the original permission bits recorded in the library. It shows a notice when the skill contains scripts: "This skill includes scripts your agent may run. REALITY OS has not run or verified them."
- **The local model (optional)** is reached over HTTP on localhost. REALITY OS never starts the model runtime itself; the user starts it.

### 0.2 Optional external services (never required, nothing breaks without them)

| Service | Used for | Cost to the user | Default |
|---|---|---|---|
| GitHub REST API, unauthenticated | discovery | free; low rate limit **[UNVERIFIED: 60 core requests/hour, 10 search requests/minute]** | on |
| GitHub personal access token | higher rate limit | free with a free GitHub account **[UNVERIFIED: 5,000 requests/hour]**. Stored only in an environment variable, never written to disk by REALITY OS. | off |
| OSV.dev API | dependency vulnerability lookup | free, no key **[UNVERIFIED: current terms]** | off |
| GitHub Actions on a **public** repo | CI and optional scheduled discovery | free for public repos **[UNVERIFIED: current policy]**. Private repos have limited free minutes, which is a possible charge, so this is documented and never required. | CI only |
| GitHub Pages on a public repo | hosting the public directory | free for public repos **[UNVERIFIED]** | off |
| Local model runtime (e.g. Ollama, llama.cpp server) | optional evals and embeddings | free software. The only cost is the user's own electricity, disk and RAM, stated in the docs. | off |
| Hugging Face Hub downloads | optional tokenizer files (through `net.py`, explicit command, checksum recorded) | free download; each file's license is checked before use | off |
| Tokenizer libraries (`tokenizers`, `tiktoken`) | optional token estimates | free open-source software installed by the user **[UNVERIFIED: licenses]**; used offline only | not installed |

Each optional service is turned on by an explicit setting, shown in `reality doctor`, and listed in the activity log when used.

---

## 1. Existing architecture assessment

| Check | Result |
|---|---|
| Full test suite | **[RUN]** 65 tests pass |
| Skill gates, strict mode | **[RUN]** pass, 0 warnings |
| Framework copies in sync | **[RUN]** pass |
| Working tree | **[RUN]** clean at `b0fec07` (this plan file is the only untracked change) |
| Code size | **[RUN]** 2,328 lines of Python |
| Paid services in current code | **[CODE]** none. Only GitHub's free API is used, and `GITHUB_TOKEN` is optional. Already zero-cost. |
| Python 3.9 compatibility | **[UNVERIFIED]** only 3.14 is on this machine; CI has never run |

**Strengths to keep:** clear module boundaries with plain-data contracts and injected transports; static-only security with a no-execution test; approvals reset on change; conservative license policy; zero dependencies.

**Weaknesses (unchanged from the review):**

| # | Weakness | Evidence |
|---|---|---|
| W1 | Security patterns shared between validator and analyzer through a `sys.path` hack | [CODE] `analyze.py:19` |
| W2 | Findings lack status (confirmed / potential / suspicion), evidence and line | [CODE] `security_scan` |
| W3 | Regex false positives (e.g. `mcp-builder` rated high for mentioning `.env`) | [RUN] live run |
| W4 | Raw files re-downloaded even when the blob SHA is unchanged | [CODE] `github.py:175,195` |
| W5 | Topic search only; no monitoring, conditional requests or change history | [CODE] |
| W6 | One mixed quality score, no confidence | [CODE] `quality()` |
| W7 | Stars used as a composer tie-breaker | [CODE] |
| W8 | Bag-of-words categories, relevance and composition | [CODE] |
| W9 | JSON index; no activity log | [CODE] |
| W10 | Behavioral evals never executed | [CODE] |
| W11 | Single-view directory | [CODE] |

## 2. Completed functionality

| Area | Status |
|---|---|
| Reality Verification Protocol + sync | done, tested |
| Skill validator (17 gate codes) | done, 42 tests |
| Pilot skill `scam-check` | structure done; behavior not tested |
| GitHub discovery, rate-limit handling | done; offline tests + 1 live run |
| Static analysis, license class, 10 security codes | done (heuristic) |
| Index with history and approvals | done |
| Graph, composer, static directory | done (heuristic) |
| CI workflow | written, never run |

## 3. Missing functionality

Not started: token engine, completeness engine, deterministic behavioral framework, optional local-model runner, evolution engine, personal profiles, matching, curation, library, monitoring, audit log, multi-view UI, more registries, dependency vulnerability lookup, zero-cost guard.

## 4. Unified architecture (unchanged shape, zero-cost components)

```
reality/ (one Python package, stdlib only; optional extras are local and free)
  net.py         ONE HTTP gateway with host allowlist + paid-AI deny list      (NEW, §0.1)
  discovery/     github.py (today) + ETag cache + SHA cache + change events
  analysis/      functional, completeness (NEW), tokens (NEW), license
  security/      policy.py + gates.py + POLICY_MANIFEST (unified, hash-checked), scan, deps
  store/         catalog.db (public)  |  personal.db (~/.reality-os/, private)
  graph/  scoring/  compose/
  evals/         deterministic framework (NEW) + optional local-model adapter (NEW)
  evolution/     proposals, experiments (free means only), approval, rollback (NEW)
  personal/      profile, matching, admission, library, install targets (NEW)
  monitor/       scheduled local runs, incremental processing (NEW)
  ui/            static public site + local dashboard on 127.0.0.1 (extends directory)
tools/validate.py stays the gate for REALITY OS skills and imports reality.security.policy
```

**Storage:** local SQLite (standard library) for both databases. The JSON export stays for the static site. There is no server and no hosted database.

## 5. Integration points with existing services

| Existing | Fate |
|---|---|
| `intel/github.py` | Reused → `discovery/github.py`. All HTTP goes via `net.py`. Raw fetch skipped when the SHA is unchanged; `If-None-Match` ETags used. |
| `intel/analyze.py` | Split into license / security / scoring; the lenient frontmatter parser is kept |
| `tools/validate.py` | Kept as the gate; patterns move to `security/policy.py`; its 42 tests stay green |
| `intel/store.py` | Same API over SQLite, plus a JSON export |
| `intel/graph.py`, `compose.py`, `directory.py` | Reused and extended |
| `tests/` | All 65 kept; each stage adds tests |

## 6. Data model (local SQLite only)

**`catalog.db`** (public facts, rebuildable):

| Table | Purpose |
|---|---|
| `sources` | repo, owner, url, license, stars, pushed_at, archived, **etag**, last_checked_at |
| `skills`, `skill_versions` | identity and versions (blob SHA, declared version, frontmatter, terms). No body text. |
| `blob_cache` | blob SHA → local cached text, **only for analysis**, never exported; pruned by size limit (W4) |
| `analyses` | analyzer + analyzer_version + result; re-run only when either changes |
| `security_findings` | rule, severity, status (confirmed/potential/suspicion), file, line, evidence ≤160 chars, rationale |
| `scores` | dimension, value or null, confidence, method, evidence |
| `token_estimates` | version or candidate, part (always-loaded / activation / references), **kind (`static` / `local-tokenizer`)**, tokenizer_id, count |
| `edges` | duplicate, complementary, alternative, workflow, depends, conflict |
| `scenario_manifests` | id, SHA-256, case ids, runner, settings |
| `eval_runs` | manifest id, version or candidate, case id, runner (`deterministic` / `local-model:<id>`), passed, details, local token usage if the runtime reports it |
| `proposals` | target, inspirations, status, diff, license check, security delta, token delta, eval summary, decision |
| `events`, `runs` | append-only audit log; run records with API call counts |

**`personal.db`** (`~/.reality-os/`, file mode 600, never under the repo, never exported):

| Table | Purpose |
|---|---|
| `settings` | personalization (off), auto_curation (off), optional services (all off), update frequency, GitHub API budget per run, stricter-than-floor gate overrides |
| `interests` | declared interests, goals, domains, capabilities; optional expiry |
| `feedback` | useful / not useful / rejected |
| `library` | skill, version, state (**inactive** / active / disabled / removed), added_by, dates, relevance |
| `personal_events` | personal audit log |

Removed from rev 2: `approvals`, `spend_ledger`, `limits`, `prices`, `agents` usage fields.

## 7. Security architecture

1. **One rule catalog** covering: prompt injection, malicious instructions, credential access, sensitive data exposure, network calls, dangerous scripts, excess permissions, dependency risk, supply chain, unsafe file operations, hidden content in references, and bypass attempts.
2. **Finding status:** `confirmed` / `potential` / `suspicion`, with file, line, evidence and reason.
3. **Context rules:** a match inside documentation that teaches about the risk is downgraded one level and labeled, never dropped.
4. **Risk classes:** `blocked` · `high` · `medium` · `low` · `not-scanned`. Every report says: **"A clean static scan is not proof of safety."**
5. **Dependencies:** local inventory always. The optional OSV lookup is free, off by default, and goes through `net.py`.
6. **Execution:** REALITY OS never executes imported scripts. Behavioral evaluation is deterministic or uses an optional local model, and neither runs skill scripts. Script execution in a sandbox is out of scope for v2.
7. **Human approval** per version, reset on change.
8. **Self-protection:** evolution and curation have no write path to policy, validator, framework or CI files.
9. **Security regression corpus:** every rule has true-positive and true-negative fixtures.
10. **Unified, tamper-evident policy:** `security/policy.py` + `security/gates.py`, which also hold the zero-cost allow and deny lists. `POLICY_MANIFEST` holds their SHA-256 hashes, and the system refuses to run on a mismatch. Changes happen only through a human commit that updates the manifest. Users can tighten gates, never loosen them.

## 8. Token efficiency (estimates only, all free)

### 8.1 Two kinds of numbers, always labeled as estimates

| Kind | How | Needs | Label |
|---|---|---|---|
| `local-tokenizer` | An **established open-source tokenizer library**, run locally, offline, from local files: Hugging Face `tokenizers` (with a `tokenizer.json`) or `tiktoken` (with a local encoding file). **[UNVERIFIED in S0: licenses, offline loading method, and whether each library fetches files from the network by itself]** | the optional library installed by the user (free) + a local tokenizer file with a recorded checksum and license | "estimate with <library> / <tokenizer name>" |
| `static` (fallback) | characters/4 and word counts per part, stdlib only | nothing | "static estimate" |

**Selection order:** the configured local tokenizer if the library and its file are present and checksums match; otherwise the static fallback. The report always names which one was used. The two are never mixed in one comparison.

**Optional dependency, not a requirement:** the core stays standard-library only (ADR-0003). Tokenizer libraries are an optional extra the user may install; REALITY OS never installs them by itself. ADR-0012 will record this exception.

**Labeling rules (enforced by tests on report output):**
- Every token number carries the word "estimate", plus the kind and the tokenizer name.
- Reports never say "actual", "exact", "measured usage" or "billed" for Claude, GPT, Gemini or Codex models.
- A tokenizer associated with one vendor (e.g. an OpenAI encoding in `tiktoken`) is still labeled an **estimate** for that vendor's current models. The model behind an agent may use a different or unpublished tokenizer.
- **Honest limit:** no open-source tokenizer is known to match current Claude models. The error against real usage cannot be measured without paid calls, so no error bar is claimed.
- If the user runs a local model, its runtime may report token counts **for that local model**. These are stored as `local-model:<id>` usage and labeled as such, never as Claude or other vendor usage.

### 8.2 Where a skill costs tokens

1. **Always loaded:** name + description of every installed skill, every session. This is the key library number. Example **[RUN]**: `scam-check` ≈ 97 tokens (static).
2. **On activation:** the SKILL.md body. **[RUN]** `scam-check` ≈ 2,654 (static).
3. **On demand:** references. **[RUN]** ≈ 773 + 796 (static).
4. **Tool and output behavior:** estimated from the instructions (how many searches or re-reads they ask for, the output format length). Measured only with an optional local model, and labeled as such.

### 8.3 Static efficiency analysis (deterministic, free)

- size per part;
- repeated passages inside the skill and against the shared protocol (shingle overlap);
- long examples or tables in the body that belong in references;
- unlinked references;
- an over-long description;
- deep heading nesting;
- output formats that demand verbosity;
- instructions that ask for repeated searches or reads.

### 8.4 Optimization protocol

1. Freeze the original and its scenario manifest.
2. Create a candidate as a separate version (never edit in place).
3. Run the **same manifest** on both: the deterministic checks always, and the optional local model only if the user enabled it.
4. Accept only if:
   - all safety checks pass on both;
   - deterministic pass results are not worse;
   - instruction coverage (§12.2) is not lower;
   - the token estimate is lower (same kind and same tokenizer on both sides).
5. Report: original vs candidate estimates, % reduction (estimated), coverage, check results, local-model results if any (labeled), and what was not tested.

## 9. Personalization and privacy

- **Off by default.** Inputs are only what the user declares: interests, goals, domains, desired capabilities, and optional feedback.
- No conversation reading, no inference of sensitive traits, and no one-off questions turned into interests.
- **Storage:** `personal.db` under `~/.reality-os/`. Discovery queries are never built from the profile.
- **Network-blocking tests** run around all personal code.
- **Controls:** show / edit / export / delete / turn off.
- **Matching (free, explainable):**
  - BM25 over terms plus a curated concept map, category match and capability coverage, minus redundancy.
  - Every result shows the matched interest, the words, and the score parts.
  - Optional semantic matching via a **local** embedding model (localhost), behind the same interface and the same explanation format.
- **Telemetry:** none.

## 10. Automatic skill admission criteria

All must hold, checked in order; the first failure stops. Quality and security override relevance. The thresholds live in the unified policy (`gates.py`), and users can only tighten them.

| # | Gate | Default rule |
|---|---|---|
| 1 | Security | `low`, or `medium` without a `potential` finding in the credential or network categories; never `high` / `blocked` |
| 2 | Scan freshness | analyzed at the current SHA with the current policy version |
| 3 | License | `permissive`; `copyleft` only if the user allows it; `unknown` never |
| 4 | Spec | compliant |
| 5 | Completeness | ≥ 7 of 10 elements, including safety boundaries and error handling |
| 6 | Maintenance | not archived, not abandoned |
| 7 | Redundancy | no duplicate of an active library skill |
| 8 | Relevance | ≥ 60/100, with an explanation |
| 9 | Token efficiency | description ≤ 1,024 chars and ≤ 150 static tokens; body ≤ 5,000 static tokens; no "high" static-efficiency finding |
| 10 | Library budget | total always-loaded estimate stays under the user's cap |

**Installation ≠ activation ≠ execution.**
- *Install* = a pinned copy in `~/.reality-os/library/`, state `inactive`.
- *Activate* = an explicit per-skill user action that copies it into the chosen agent's skills folder (Claude Code, Codex, Cursor, Antigravity CLI, or legacy Gemini CLI), and is reversible. It shows every agent that path reaches (s0-baseline §5.6), and places the skill directly inside `skills/`.
- *Execute* = never done by REALITY OS.
- No auto-activate option in v2. If nothing passes, nothing is added, and the log says why.

## 11. Evolution and approval workflow

```
DISCOVER ─► LEARN ──────────────► EXPERIMENT ───────────────────► IMPROVE
monitor     compare; draft        candidate version; same         human approves ─► new version
events      proposal (free)       manifest: deterministic checks  + rollback point
                                  + optional local model;         else rejected (kept)
                                  security re-scan; token estimate
```

- **Free means only:** static analysis, deterministic tests, local tokenizer, optional local models. There is no paid step anywhere in the loop.
- **Third-party skills:** a private overlay (only if the license allows changes) or a suggested upstream improvement. Never a silent overwrite, never redistribution without permission. Ideas are recorded as techniques with attribution.
- **Hard limits:** no proposal may touch policy, gates, validator, framework, CI or the zero-cost lists. Promotion needs passing checks under an identical manifest **and** human approval. Every promotion keeps a rollback point.
- **Updates to installed skills** are never applied automatically: re-scan, re-gate, show the differences, and update only by user action with rollback.

## 12. Testing methodology (all free)

| Layer | How |
|---|---|
| Unit, discovery, data, privacy, admission, composer | stdlib `unittest`, offline, injected transports and clocks |
| Security regression | malicious and benign fixture corpus |
| Zero-cost guard | source scan for paid hosts and keys; `net.py` refuses non-allowlisted and denied hosts |
| Execution boundary (C1) | AST test: no spawn or dynamic-code APIs in `reality/`; pipeline run with spawn and exec patched to fail; library files written without the executable bit |
| Network bypass (C3) | §12.4 |
| Incremental discovery | fake GitHub: no raw fetch for an unchanged SHA, ETag reuse, rate-limit pauses |
| Token engine | deterministic static counts; optional-library tests skipped (and reported as skipped) when a library is not installed; label tests on every report |
| Compatibility levels (C4) | §15: each level's evidence type is enforced; no level is shown as verified without its evidence record |
| Behavioral (deterministic) | §12.2 |
| Behavioral (optional local model) | §12.3 |
| CI | GitHub Actions on a public repo: gates + offline tests only |

### 12.1 Identical scenario manifests

Any original-vs-candidate comparison uses one manifest hash: the case files, the runner type, the local model id and runtime version if used, the settings, and the run count. Comparisons with different hashes are refused. Runs are interleaved.

### 12.2 Deterministic behavioral checks (always on, free)

These test what can be tested without a model, and are named honestly:

- **Instruction coverage:** for each eval case, every `expected` behavior must map to at least one instruction section, and every `forbidden` behavior to an explicit prohibition. Unmapped cases are reported as gaps. This shows that *the instructions address the behavior*. It does not show that a model follows them.
- **Contradiction check:** no instruction tells the agent to do something an eval case forbids.
- **Script tests:** REALITY OS's own skill scripts get normal unit tests. Third-party scripts are never run.
- **Output-format contracts:** example outputs in the skill are parsed against the skill's declared output format.

### 12.3 Optional local-model evaluation (off by default)

- **Adapter:** OpenAI-compatible chat endpoint on `localhost` only (served by Ollama, llama.cpp server or similar). No vendor CLIs, no cloud endpoints (enforced by `net.py`).
- **Graders:** deterministic first (required and forbidden strings, structure). An optional local-model judge is labeled as such.
- **Results:** labeled "local model <id>; not representative of Claude, GPT or Gemini behavior". N runs, with the spread reported.

### 12.4 Network-policy bypass detection (C3)

The goal is that **every** outgoing connection, from REALITY OS code or from any library it loads, passes through `net.py`, and that a bypass makes the tests fail.

| Test | What it catches |
|---|---|
| **Static import scan (AST)** over `reality/` | Any import or use of `socket`, `ssl`, `http.client`, `urllib.request`, `urllib3`, `requests`, `httpx`, `aiohttp`, `ftplib`, `smtplib`, `telnetlib`, `xmlrpc.client`, `asyncio.open_connection`, `webbrowser` outside `reality/net.py` |
| **Socket guard (runtime)** installed for the whole test suite | Patches `socket.socket.connect`, `connect_ex`, `socket.create_connection` and `socket.getaddrinfo`. Any connection or DNS lookup whose call stack does not pass through `net.py` fails the test with the caller's location. Covers third-party libraries too. |
| **Pipeline-under-guard tests** | Full offline runs of discovery (fake transport), analysis, tokenizer estimation with the optional libraries if installed, matching, admission and UI generation: zero connections allowed |
| **Allow and deny list tests** | Non-allowlisted host refused; denied paid-AI host refused even if added to the allowlist; redirects re-checked hop by hop (a redirect to another host is refused unless that host is also allowlisted); non-HTTPS refused except `localhost` |
| **Proxy and environment tests** | `HTTP(S)_PROXY` variables cannot route traffic around the policy (`net.py` uses an explicit opener and ignores environment proxies unless the user enables a proxy in settings) |
| **Subprocess tests** | No `curl`/`wget`-style bypass is possible because `reality/` cannot spawn processes (§0.3) |
| **Policy integrity** | The allow and deny lists live in the hash-checked policy; editing them without updating the manifest makes the system refuse to run |

**Honest limit:** a determined local attacker with write access to the installed code can bypass any in-process check. These tests prevent *accidental* bypasses by REALITY OS code and its dependencies, and they catch regressions in review.

## 13. Prioritized implementation roadmap (17 stages, order unchanged)

Every stage must:
- keep all earlier tests green;
- pass the zero-cost guard (from S1 on);
- add its own tests;
- involve no paid service of any kind;
- make no commit without your authorization.

| Stage | Pri | Depends on | Deliverable | Acceptance criteria |
|---|---|---|---|---|
| **S0** | P0 | — | Free baseline and fact verification. Full scope in §16. | See §16 |
| **S1** | P0 | S0 | `reality/` package; move `intel/` with no behavior change; unified policy + manifest; **`net.py` with allow/deny lists; zero-cost guard tests**; ADR-0011 (zero-cost policy); update `docs/research/phase-1-2-report.md` lines that still mention an agent-CLI eval runner | 65 tests green; one rule catalog; tampered policy → refusal; denied host → refusal; source scan finds no paid hosts or keys; execution-boundary AST test (§0.3); socket guard and bypass tests (§12.4) |
| **S2** | P0 | S1 | Security engine v2 + regression corpus | TP/TN fixtures per rule; `mcp-builder` shown as `potential` with evidence; "not proof of safety" in reports |
| **S3** | P0 | S1 | SQLite catalog + JSON migration + event log + **SHA blob cache + ETags**; `personal.db` location outside the repo | A second identical run makes 0 raw downloads and 0 re-analyses (asserted); 304 responses handled; no personal data in catalog or exports |
| **S4** | P0 | S1, S3 | Token engine: optional `local-tokenizer` via established libraries (`tokenizers`, `tiktoken`) from local files + `static` fallback + static efficiency findings; ADR-0012 (optional extras) | Works with no library installed (fallback); with a library, zero network connections under the socket guard; every number labeled "estimate" with kind and tokenizer; label tests reject "actual/exact/billed"; tokenizer file checksum and license recorded |
| **S5** | P0 | S3, S4 | **Deterministic behavioral framework** (scenario manifests, instruction coverage, contradiction check, output contracts) + **optional local-model adapter** (localhost only) | `scam-check` coverage report with real gaps listed; adapter tested against a local fake server; a non-localhost URL is refused |
| **S6** | P0 | S2, S4, S5 | Scoring v2: independent dimensions + confidence; stars excluded from trust | Old `quality()` replaced; test: stars do not affect trust or admission |
| **S7** | P1 | S3 | Completeness engine (10 elements) | Fixture per missing element; a valid SKILL.md alone is never "complete" |
| **S8** | P1 | S3 | Discovery v2: monitoring, change events, scheduled **local** runs (or optional scheduled Actions on a public repo), GitHub API budget per run | Change-detection tests; live report with API call counts within free limits |
| **S9** | P1 | S3 | Personal profile + explainable matching (optional local embeddings) | Network-blocking test; no inferred fields; explanation on every match |
| **S10** | P1 | S4, S5 | Token optimization A/B with free means under identical manifests | One A/B report on one skill; refused when manifests differ; all numbers labeled as estimates |
| **S11** | P2 | S2, S4, S6, S7, S9 | Admission gates + private library (`inactive`) + activate/deactivate for Claude Code, Codex, Cursor, Antigravity CLI, legacy Gemini CLI (file copy only) | Gate table tests; after admission nothing is in any agent folder; activation writes only to the chosen path; per-agent compatibility levels L1 and L2 computed and shown, L3 and L4 shown as "not verified" unless an evidence record exists (§15) |
| **S12** | P2 | S1, S5, S8, S10 | Evolution engine (free means), approval, rollback, protected paths | Policy-path proposal rejected; promotion needs identical-manifest checks + approval; rollback test |
| **S13** | P2 | S8, S11 | Opt-in auto-discovery + auto-installation into the private library | "Nothing qualifies → nothing added"; every addition logged; still `inactive` |
| **S14** | P2 | S6, S11 | Composer v2 | Business-formation fixture; explanation per step; blocked or unapproved skills never selected |
| **S15** | P3 | S4–S14 | UI: Explorer, Security, Token Efficiency, Evolution, Library, Composer, Audit (static public site + dashboard on 127.0.0.1) | Accessibility and browser checks; every token number shows "estimate" and its kind |
| **S16** | P3 | S8 | More discovery sources: **only free public APIs**, after checking terms | Per source: free official API, terms recorded, rate limits respected, host added to the allowlist by a human policy change |

**Pending from v1:** the 14 remaining REALITY OS skills. Recommendation: build them after S5, so each ships with instruction-coverage checks and token estimates from day one.

## 14. Technical risks and dependencies

| Risk | Mitigation |
|---|---|
| Without paid model runs, there is **no measurement of real Claude/Codex/Gemini/Cursor behavior or usage** | Stated plainly in every report. Deterministic coverage shows instruction quality, not model compliance. The optional local model gives a proxy, labeled as one. |
| Local tokenizers are proxies for Claude's tokenizer | Always labeled; comparisons only within the same tokenizer |
| Local models need a capable machine | Optional; everything works without them |
| GitHub free rate limits | ETags, SHA cache, per-run budget, optional free token |
| No webhooks (they need a hosted server) | Polling on the user's machine or optional free Actions on a public repo |
| GitHub Actions/Pages may cost on private repos | Documented; CI is optional to the product; recommended only for public repos |
| No sandbox, so scripts are never run | Static analysis only; documented limit |
| Regex security has false positives and negatives | Statuses, evidence, regression corpus; never claim "safe" |
| Python 3.9 unverified | S0 |
| Agent skills folders and frontmatter support may change | Recorded with doc URL and date (S0); re-checked when activation fails |
| License of tokenizer or model files | Checked and recorded before use; unknown licenses refused |
| Behavioral compatibility with vendor agents (L4) cannot be verified at zero cost by REALITY OS | Shown as "not verified" unless a user-supplied evidence record exists; never inferred from lower levels or from a local model |

## 15. Agent compatibility levels (C4)

Each skill × agent pair (Claude Code, OpenAI Codex, Cursor, Antigravity CLI, and Gemini CLI as **legacy**) gets **four separate statuses**. *(Decision 2026-11-23: Gemini CLI was replaced by Antigravity CLI for unpaid-tier and Google One users, see s0-baseline §5.3 and §5.5.)* A higher level is never inferred from a lower one.

| Level | Question it answers | How it is established (zero cost) | Evidence stored | Possible statuses |
|---|---|---|---|---|
| **L1 — Format compatibility** | Does the skill's structure and frontmatter match what this agent documents? | Static check of the skill against a per-agent **format profile** built from the agent's official docs (fields, name rules, size limits, folder layout) | profile version + doc URL + date read; list of mismatches | `compatible` / `issues: …` / `unknown` (no profile) |
| **L2 — Installation compatibility** | Can REALITY OS place it where this agent documents that it looks for skills, intact? | File-level test of activation into a temp copy of the agent's documented skills path: files present, names valid, no collisions, permissions preserved | path used + doc URL + date + test result | `installable` / `fails: …` / `unknown` |
| **L3 — Execution compatibility** | Does the agent actually *discover and load* the skill? | Only a direct observation counts. If S0 finds a **free, model-free** way an agent shows its loaded skills (e.g. a listing command), REALITY OS may *describe* it, but it never runs vendor CLIs itself. Otherwise the user can record a manual check. | method, agent version, date, who observed (`user-reported` or documented-command output pasted by the user) | `verified (user-reported, date)` / `not verified` |
| **L4 — Verified behavioral compatibility** | When loaded, does the agent follow the skill correctly on the scenario manifest? | Requires running that agent's model on the scenarios. REALITY OS does not do this (zero-cost). The user may import their own results with transcripts. | manifest hash, agent + model + version, per-case results, transcripts, `user-reported` | `verified (user-reported, manifest X)` / `not verified` |

**Rules:**
- The default for L3 and L4 is **`not verified`**. The UI shows it plainly; it is never left blank or shown as a green state.
- **Local-model results never count toward L3 or L4** for any vendor agent. They are a separate, labeled column.
- User-reported evidence is labeled as such, stored in `personal.db` by default, and published to the catalog only if the user chooses to share it.
- When an agent's docs change (detected by the date and version recorded with the profile), L1 and L2 are recomputed, and L3 and L4 records are marked "may be stale".
- The README compatibility matrix will show the four levels per agent, filled only from these records.

## 16. Final S0 scope (for approval)

**Purpose:** verify the baseline and the external facts the plan depends on, **at zero cost**, before any architectural change.

### 16.1 Scope

| # | Task | How | Output |
|---|---|---|---|
| 1 | Re-run the current suite on this machine | `python3 -m unittest discover -s tests` and the validator, local only | Pass/fail recorded |
| 2 | Python version support | One of the options in 16.2 (your choice) | Result or recorded decision |
| 3 | GitHub REST facts | Read GitHub's official docs: primary rate limits (unauthenticated and token), search limits, conditional requests and ETags (whether 304 responses count against the limit), secondary limits, raw-content host behavior | Facts table with URL and date |
| 4 | Free-service terms | Official pages for OSV.dev API, GitHub Actions (public vs private repos), GitHub Pages, Hugging Face Hub downloads | Facts table; any possible charge noted |
| 5 | Tokenizer libraries | Official repos and docs of `tokenizers` and `tiktoken`: license, offline loading from local files, and whether they fetch files from the network on their own | Facts table; the chosen offline method for S4 |
| 6 | Agent format and installation profiles (feeds L1/L2) | Official docs of Claude Code, OpenAI Codex, Gemini CLI and Cursor: skills folder paths (project and user), supported frontmatter fields, size and name limits | One profile table per agent with URL and date; unknowns marked |
| 7 | L3 feasibility | The same docs: is there a documented, free, model-free way for a user to see which skills an agent loaded? | Per agent: yes (method) / no / unknown |
| 8 | Reconcile the plan | Mark every **[UNVERIFIED]** item in this plan as confirmed, corrected or still unknown; list any stage affected by a correction | A diff to this plan, shown to you |

### 16.2 Required actions from you

1. **Approve S0.**
2. **Choose the Python version option:**
   - **(a)** allow me to install `uv` and a Python 3.9 interpreter (free, open-source, a local download) to run the tests on 3.9;
   - **(b)** raise the minimum supported version to Python 3.10 and change the CI matrix to 3.10 + latest. This is simpler, and the code already needs 3.10 for one stdlib feature it guards (`sys.stdlib_module_names`);
   - **(c)** keep 3.9 in the plan and record it as "not verified locally" until CI runs on a public remote.
3. **Confirm web reading of official docs** for tasks 3–7. This is research by me, not product code. It uses no paid service and sends none of your data; the search terms are generic product names.

### 16.3 What S0 will and will not touch

- **Will create:** `docs/architecture/s0-baseline.md` (the facts tables). It will update this plan file with the reconciliation diff. If you choose option (b), it will change `.github/workflows/validate.yml` (the CI matrix only).
- **Will run:** only local test commands, and the installer in option (a) if you choose it.
- **Will not:** change implementation code; install anything beyond option (a); call any paid API or vendor agent; run a local model; commit or push.

### 16.4 Acceptance criteria

1. The 65 existing tests pass on the current Python, and the result for Python 3.9 (or the recorded decision) is stated.
2. Every fact in `s0-baseline.md` has a source URL and the date read. Nothing is filled in from memory.
3. Every **[UNVERIFIED]** item in this plan is resolved as confirmed, corrected or still unknown, with the reason.
4. Each of the four agents has a format profile and an installation profile, or an explicit "unknown" for each missing field.
5. The L3 feasibility answer exists for each agent.
6. The offline loading method for each tokenizer library is documented, along with whether it can make network calls on its own.
7. Any fact that contradicts this plan is listed with the stages it affects, and the plan is not changed further without your approval.
8. Zero-cost respected: no paid API, subscription or vendor-agent run; no data sent about you.
9. No implementation code changed; nothing committed or pushed.
