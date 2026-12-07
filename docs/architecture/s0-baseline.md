# S0 — Baseline and Fact Verification

Date of all reads: **2026-11-23**. Every fact below comes from the official page linked in its row. Short quotes are given where wording matters. "Not stated" means the official page did not say it. Nothing here is filled in from memory.

Scope and acceptance criteria: [v2-review-and-plan.md §16](v2-review-and-plan.md).

---

## 1. Local baseline

| Check | Result |
|---|---|
| Test suite (`python3 -m unittest discover -s tests`), Python 3.14.7 | **65 tests, OK** |
| Skill gates, strict mode | PASSED, 0 errors, 0 warnings |
| Python version decision | **Option (b): minimum raised to Python 3.10** (your choice) |
| Python 3.10 grammar check (`ast.parse(..., feature_version=(3, 10))`) on all 18 `.py` files | all pass. **Limit:** this checks syntax only, not runtime behavior on a 3.10 interpreter. A real 3.10 run happens when CI runs on a remote. |
| Stdlib APIs newer than 3.10 | none found (`Path.is_relative_to` is 3.9+) |
| Files changed for option (b) | `.github/workflows/validate.yml` (matrix `["3.10", "3.x"]`), `README.md`, `docs/adr/decisions.md` (ADR-0003 amended), `docs/research/phase-1-2-report.md` |

## 2. GitHub REST API

| Fact | Value | Source |
|---|---|---|
| Unauthenticated primary limit | 60 requests/hour per IP: "The primary rate limit for unauthenticated requests is 60 requests per hour." | [rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) |
| Personal access token limit | 5,000 requests/hour | same |
| `GITHUB_TOKEN` in Actions | 1,000 requests/hour per repository | same |
| Secondary limits | ≤100 concurrent requests; ≤900 points/minute for REST (most GETs = 1 point) | same |
| Headers | `x-ratelimit-limit`, `-remaining`, `-used`, `-reset`, `-resource`; `retry-after` | same |
| When limited | Wait until `x-ratelimit-reset`, or `retry-after` seconds. "Continuing to make requests while you are rate limited may result in the banning of your integration." | same |
| `raw.githubusercontent.com` | not stated on this page | same |
| Conditional requests | `etag` / `last-modified` headers; send `if-none-match` / `if-modified-since` | [best practices](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api) |
| Does a 304 count against the limit? | **Only free when authenticated:** "does not count against your primary rate limit if a `304` response is returned and the request was made while correctly authorized with an `Authorization` header." Unauthenticated: not stated. | same |
| Search API | Unauthenticated 10/minute; authenticated 30/minute; code search requires auth, 10/minute | [search](https://docs.github.com/en/rest/search/search) |

## 3. Free-service terms

| Service | Fact | Source |
|---|---|---|
| GitHub Actions | "The use of standard GitHub-hosted runners is free: In public repositories" | [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) |
| GitHub Actions, private repos on Free | Included usage is a dollar amount ($12/month, not stated in minutes). "If your account does not have a valid payment method on file, usage is blocked once you consume the included compute usage." | same |
| GitHub Pages | Limits: site ≤ 1 GB; soft bandwidth 100 GB/month; soft 10 builds/hour. Not for commercial transactions or SaaS. **Whether Pages is free on public repos for GitHub Free is not stated on the pages read.** | [Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits), [about Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages) |
| OSV.dev API | "Currently there are no limits on the API." 32 MiB response cap on HTTP/1.1. **API key, cost, terms of use and the data license are not stated** on the pages read. | [OSV API](https://google.github.io/osv.dev/api), [OSV FAQ](https://google.github.io/osv.dev/faq) |
| Hugging Face Hub | Anonymous limit per IP: 3,000 file-download ("resolver") requests per 5-minute window. "Anonymous and Free users are subject to change". **The pages read do not explicitly state that downloads are free.** The pricing page says "Egress and CDN included at no extra cost." | [HF rate limits](https://huggingface.co/docs/hub/rate-limits), [HF pricing](https://huggingface.co/pricing) |

## 4. Tokenizer libraries

| Library | Fact | Source |
|---|---|---|
| `tokenizers` | License: **Apache-2.0** | [LICENSE](https://raw.githubusercontent.com/huggingface/tokenizers/main/LICENSE) |
| `tokenizers` | Local load: `Tokenizer.from_file("…/tokenizer.json")`; Hub load: `from_pretrained(...)`. Whether `from_file` makes any network call: **not stated**. Packaging (wheels): not stated. The quicktour carries an "rc0 bindings" notice. | [quicktour](https://huggingface.co/docs/tokenizers/quicktour) |
| `tiktoken` | License: **MIT** | [LICENSE](https://raw.githubusercontent.com/openai/tiktoken/main/LICENSE) |
| `tiktoken` | Built-in encodings download from `https://openaipublic.blob.core.windows.net/encodings/…` through the `requests` library, i.e. **outside our network policy** | [openai_public.py](https://raw.githubusercontent.com/openai/tiktoken/main/tiktoken_ext/openai_public.py), [load.py](https://raw.githubusercontent.com/openai/tiktoken/main/tiktoken/load.py) |
| `tiktoken` | Cache: `TIKTOKEN_CACHE_DIR` (or `DATA_GYM_CACHE_DIR`), default in the system temp dir; `""` disables caching. A cached file with a matching SHA-256 `expected_hash` is returned with no fetch. | [load.py](https://raw.githubusercontent.com/openai/tiktoken/main/tiktoken/load.py) |
| `tiktoken` | Local path: `load_tiktoken_bpe(path)` reads a local file when the path has no `://`. `tiktoken.Encoding(name, pat_str, mergeable_ranks, special_tokens)` can be constructed directly (README). Whether `Encoding()` itself does network I/O: **not stated** (core.py not read). | [load.py](https://raw.githubusercontent.com/openai/tiktoken/main/tiktoken/load.py), [README](https://raw.githubusercontent.com/openai/tiktoken/main/README.md) |

**Offline method chosen for S4:**
- **tokenizers:** only `Tokenizer.from_file(<local path>)`; never `from_pretrained`.
- **tiktoken:** never `get_encoding()`. Use `load_tiktoken_bpe(<local path>, expected_hash=<recorded sha256>)` + `tiktoken.Encoding(...)` with `TIKTOKEN_CACHE_DIR=""`.
- **Both:** run under the socket guard (plan §12.4). Any connection fails the test. This covers the "not stated" items with a test instead of an assumption.

## 5. Agent profiles (inputs for compatibility levels L1 and L2)

### 5.1 Claude Code — [docs](https://code.claude.com/docs/en/skills.md)

| Item | Finding |
|---|---|
| Paths | Personal `~/.claude/skills/<name>/SKILL.md`; project `.claude/skills/` in the start dir and every parent up to the repo root; subdirectory skills load when Claude first reads or edits a file there; also enterprise, plugin and `--add-dir` locations |
| Symlinks | followed ("reads `SKILL.md` from the target") |
| Frontmatter | "All fields are optional. Only `description` is recommended". Spec fields plus many Claude Code extensions (`when_to_use`, `disable-model-invocation`, `allowed-tools`, `paths`, `hooks`, `model`, …) |
| Limits | Combined `description` + `when_to_use` "truncated at 1,536 characters in the skill listing"; `compatibility` ≤ 500 chars; "Keep `SKILL.md` under 500 lines" |
| Loading | Descriptions at start, full content on invoke; skill directories watched for changes (except bare mode) |
| Scripts | Skills can run scripts; a project skill's `allowed-tools` applies even in a `-p` run in an untrusted folder; `"disableSkillShellExecution": true` disables shell execution |
| Model-free listing (L3) | `/skills` lists skills (an in-session command; whether it calls the model is not stated) |

### 5.2 OpenAI Codex — [docs](https://learn.chatgpt.com/docs/build-skills.md)

| Item | Finding |
|---|---|
| Paths | `.agents/skills` in each dir from CWD up to the repo root; user `$HOME/.agents/skills`; admin `/etc/codex/skills`; bundled system skills |
| Symlinks | followed |
| Frontmatter | "must include `name` and `description`"; optional Codex-specific `agents/openai.yaml` |
| Limits | Initial skills list uses "at most 2% of the model's context window, or 8,000 characters"; name and description limits not stated |
| Loading | Auto-detects changes; restart if an update does not appear; same-name skills are not merged |
| Model-free listing (L3) | `/skills` in Codex CLI / IDE (whether it calls the model is not stated) |
| Disable | `[[skills.config]]` with `enabled = false` in `~/.codex/config.toml` |

### 5.3 Gemini CLI — [skills](https://geminicli.com/docs/cli/skills/), [using](https://geminicli.com/docs/cli/using-agent-skills.md), [creating](https://geminicli.com/docs/cli/creating-skills.md)

| Item | Finding |
|---|---|
| **Status** | ⚠ **Legacy for free users.** Exact wording: "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026." The replacement is scoped to those users. For a zero-cost project, that is our main audience. Decision (2026-11-23): keep this profile, labeled **legacy**, and add Antigravity CLI (§5.5). |
| Paths | User `~/.gemini/skills/` or alias `~/.agents/skills/`; workspace `.gemini/skills/` or alias `.agents/skills/` |
| Precedence | built-in < extension < user < workspace; `.agents/skills/` beats `.gemini/skills/` within a tier |
| Frontmatter | `name` ("should match the directory name") and `description`; no others named; limits not stated |
| Activation | The model calls `activate_skill`; the user sees a **consent prompt** each time a skill activates; skills "can execute scripts and access your files" |
| Model-free listing (L3) | `/skills list` in session; **`gemini skills list`** in the terminal |

### 5.4 Cursor — [docs](https://cursor.com/docs/skills)

| Item | Finding |
|---|---|
| Paths | Project `.agents/skills/`, `.cursor/skills/`; user `~/.agents/skills/`, `~/.cursor/skills/`; **also loads** `.claude/skills/`, `.codex/skills/`, `~/.claude/skills/`, `~/.codex/skills/` |
| Nesting | "walks the skills root recursively"; nested project `.cursor/skills/` dirs are scoped to their subtree |
| Frontmatter | Required `name` ("Lowercase letters, numbers, and hyphens only. Must match the parent folder name.") and `description`; optional Cursor-specific `paths`, `disable-model-invocation`, `icon`, `color`, `metadata` (+ legacy `globs`) |
| Scripts | "The agent reads these instructions and executes the referenced scripts when the skill is invoked." No consent step stated. |
| Model-free listing (L3) | UI only: **Customize → Skills** |

### 5.5 Antigravity CLI (`agy`) — [skills](https://antigravity.google/docs/skills.md), [customization discovery (CLI tab)](https://antigravity.google/docs/customization-discovery?tab=cli)

| Item | Finding |
|---|---|
| Status | Replaces Gemini CLI for unpaid-tier and Google One users (see §5.3). **Pricing and free use are not stated** on the pages read; the billing pages were not read. |
| Workspace path | `<workspace-root>/.agents/skills/<skill-folder>/`, also in each parent folder up to the repo root; the folder where `agy` starts plus `--add-dir` / `/add-dir` folders. It "doesn't search subfolders below the workspace folder." |
| Global paths | `~/.gemini/config/skills/<skill-folder>/` (shared with the Antigravity App). **CLI only:** `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/`, "which the Antigravity App doesn't read". Plugin skills: `~/.gemini/config/plugins/<plugin>/skills/`. |
| Legacy paths | `.agent/skills` (backward compatibility); also folders named `.agent/`, `_agents/`, `_agent/` |
| Nesting | **One level only:** "A skill folder must sit directly inside `skills/`". Deeper skills need a `skills.json` manifest. |
| Precedence | (1) personal folder inside a repo, if configured; (2) workspace; (3) `~/.gemini/config/`; (4) built-in. In the CLI, `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/` "take priority over all of these". Plugin skills are named `<plugin>:<skill>`. |
| Symlinks | not stated |
| Frontmatter | `name` ("lowercase, hyphens for spaces. Defaults to the folder name if not provided.") and `description` (required). No other fields named; no limits stated. |
| Supporting folders named | `scripts/`, `examples/`, `resources/`. **`references/` and `assets/` are not named.** Not stated whether other folder names are read. |
| Activation | The model decides from names and descriptions shown on every turn; the user can name a skill; each skill becomes a TUI slash command; a consent prompt is not stated |
| Scripts | "Optional helper scripts and data schemas the agent can execute." Permission details are on a separate page (not read). |
| Model-free listing (L3) | `/skills` "to list the available skills, grouped by where they came from" (in-session; whether a model is called is not stated); App: Settings → Projects → Customizations |

### 5.6 Cross-agent path reach (important for activation, S11)

| Path | Read by (per the docs above) |
|---|---|
| `.claude/skills/`, `~/.claude/skills/` | Claude Code, **Cursor** |
| `.agents/skills/` (workspace) | Codex, Gemini CLI (alias), Cursor, **Antigravity CLI and App** |
| `~/.agents/skills/` | Codex, Gemini CLI (alias), Cursor |
| `.codex/skills/`, `~/.codex/skills/` | **Cursor** (Codex's own docs list `.agents/skills`, not `.codex/skills`) |
| `.gemini/skills/` (workspace) | Gemini CLI |
| `~/.gemini/skills/` | Gemini CLI, **Antigravity CLI** (with top priority there) |
| `~/.gemini/config/skills/` | Antigravity CLI and App |
| `~/.gemini/antigravity-cli/skills/` | Antigravity CLI |
| `.cursor/skills/`, `~/.cursor/skills/` | Cursor |

**Consequence:** activating a skill "for one agent" can make it visible to other agents too. For example, workspace `.agents/skills/` now reaches four agents. Activation must show which agents a path reaches, and L2 must be recorded per *path*, not only per agent. Activation must also place each skill **directly** inside `skills/`, because Antigravity reads only one level.

## 6. Reconciliation with the plan (proposed; plan not edited without your approval)

| # | Plan item | S0 finding | Status | Stages affected | Proposed change |
|---|---|---|---|---|---|
| 1 | Gemini CLI is a supported agent | Replaced by Antigravity CLI **for unpaid-tier and Google One users** (2026-06-18) | **Resolved by your decision** | §15, S11, README matrix | **Applied:** supported agents are now Claude Code, OpenAI Codex, Cursor, **Antigravity CLI**, and **Gemini CLI (legacy)**. Antigravity profile in §5.5. |
| 1a | Skill folders may be nested | Antigravity reads skill folders **one level deep only** | New constraint | S11 | Activation always places a skill directly in `skills/` (REALITY OS skills already are) |
| 1b | Standard supporting folders `references/`, `assets/` | Antigravity's docs name `scripts/`, `examples/`, `resources/` only | Unknown | S11 (L1 profile) | Antigravity L1 shows "references/assets support not stated" until checked manually; skills still work if the agent reads linked files, but this is not verified |
| 2 | §0.2: 60/hour unauth, 5,000/hour with token, search 10/minute | Confirmed (search with auth: 30/minute) | Confirmed | — | Remove the [UNVERIFIED] marks |
| 3 | ETags save the rate limit | A 304 is free **only for authenticated requests**; unauthenticated 304 behavior is not stated | **Corrected** | S3, S8 | Unauthenticated: ETags save bandwidth only, and are counted as using quota. The SHA cache stays the main saving. The optional free token makes 304s free. |
| 4 | Raw downloads are outside the API limit | Not stated for `raw.githubusercontent.com` | Unknown | S3, S8 | Treat raw downloads as rate-limited too: budget them per run and back off on 429 |
| 5 | Actions free for public repos | Confirmed; private repos are blocked (not billed) after the included amount if no payment method is on file | Confirmed + detail | §0.2 | Add the "blocked, not billed, without a payment method" detail |
| 6 | Pages free for public repos | Not stated on the pages read | **Still unknown** | §0.2 | Keep [UNVERIFIED]; Pages stays optional and off |
| 7 | OSV free, no key | No limits currently; key, cost, terms and data license **not stated** | Partly unknown | §0.2, S2 | Keep optional and off; before enabling it, find the OSV data license and terms (a short S2 task) |
| 8 | HF downloads free | Not explicitly stated; anonymous limits documented | Partly unknown | §0.2, S4 | Prefer **user-provided** tokenizer files; keep `huggingface.co` optional and off |
| 9 | Tokenizer licenses | `tokenizers` Apache-2.0, `tiktoken` MIT | Confirmed | S4 | Remove [UNVERIFIED] |
| 10 | Tokenizer offline use | `tiktoken.get_encoding()` downloads via `requests` (bypassing `net.py`) | **Corrected** | S4 | Never call `get_encoding()`; local-file construction only; socket-guard test required |
| 11 | §15 L3 "model-free listing" | Claude Code `/skills`, Codex `/skills`, Gemini `/skills list` and `gemini skills list`, Cursor Customize → Skills | Found | §15 | Record these as the user's manual L3 methods. Whether the in-session commands call a model is not stated, so the docs will say "in-session command" and REALITY OS will not claim it is model-free. |
| 12 | §15 L2 per agent | Paths are read by several agents (§5.6) | **Corrected** | §15, S11 | L2 per path, with a "reaches agents" list; activation warns about cross-agent reach |
| 13 | Frontmatter support | Claude Code: all optional; Codex and Cursor: `name` + `description` required; Gemini: both named. Description limits differ (Claude listing truncates at 1,536 chars combined). | Confirmed | S11 (L1 profiles) | Encode in per-agent format profiles. REALITY OS's own skills keep the strict spec-only rule (FD001). |
| 14 | Python 3.9 in the plan | Minimum is now 3.10 (option b) | Resolved | §1, §14 | Update the text |
| 15 | Script execution by agents | Cursor runs scripts with no consent step stated; Gemini asks consent per activation; Claude Code can disable skill shell execution | New detail | §0.3 activation notice | Make the activation notice agent-specific (e.g. "Cursor may run this skill's scripts without asking") |

## 7. S0 acceptance criteria — status

| # | Criterion | Status |
|---|---|---|
| 1 | 65 tests pass; Python decision recorded | ✅ 65 pass on 3.14.7. Option (b) applied. 3.10 checked by grammar only; a runtime check waits for CI. |
| 2 | Every fact has a URL and date | ✅ |
| 3 | Every [UNVERIFIED] item resolved, corrected or still unknown | ✅ §6 (3 remain unknown: Pages free terms, OSV terms/license, HF free-download statement) |
| 4 | Format + installation profile per agent | ✅ §5 (unknown fields marked) |
| 5 | L3 feasibility per agent | ✅ §5, §6 item 11 |
| 6 | Tokenizer offline method + network behavior | ✅ §4 |
| 7 | Contradictions listed with affected stages; plan not changed without approval | ✅ §6. Plan not edited. |
| 8 | Zero-cost respected | ✅ No paid API, no vendor agent run, no data about you sent |
| 9 | No implementation code changed; nothing committed | ✅ Only docs and the CI matrix changed (option b) |
