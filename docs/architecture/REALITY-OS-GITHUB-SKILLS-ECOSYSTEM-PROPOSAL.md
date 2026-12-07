# REALITY OS — GitHub Skills Ecosystem and Multi-Agent Integration (Proposal)

> **Research and architecture proposal. Nothing here is approved or implemented.**
> - Every mechanism below is **PROPOSED (new)** unless it quotes an existing OWNER DECISION or REQ.
> - It does not modify any existing document, decision register, code, test, configuration or Git history.
> - Conflicts with existing decisions are listed in §2.5 and left **OPEN** for the owner.

| Item | Value |
|---|---|
| Date | 2026-11-26 |
| Author | assistant (research), for owner review |
| Evidence tags | **[DOC]** official documentation read on 2026-11-26, with the URL; **[DOC-0b]** s0-baseline read on 2026-11-23; **[API]** GitHub REST API response on 2026-11-26 08:34 UTC; **[CODE]** this repository; **[ESTIMATE]** derived number; **[UNVERIFIED]** not confirmed |
| Related documents (not modified) | `v4-proposed-plan.md`, `consolidated-decision-register-review*.md` (v3, candidate 1, candidate 2), `s0-baseline.md`, `professional-architecture-review.md`, `docs/requirements/01…06` |

---

## 1. Executive Summary

**What the owner asked for.** REALITY OS discovers, imports, inspects, manages, updates and distributes Agent Skills from GitHub, to:
- Claude Code;
- Claude Desktop;
- Claude.ai;
- ChatGPT;
- future agents.

REALITY OS stays independent; GitHub is only a source.

**What the research shows (2026-11-26):**
1. **The format is converging.** Claude Code, Claude.ai, ChatGPT Skills, Codex and others use **SKILL.md folders** (the Agent Skills open standard, agentskills.io) [DOC]. One normalized internal representation is therefore realistic.
2. **The distribution paths differ sharply:**
   - **Claude Code:** native, file-based (`~/.claude/skills/`, `.claude/skills/`), plus plugins and marketplaces [DOC].
   - **Claude.ai / Claude Desktop:** skills are **uploaded manually as a ZIP** to the user's account (Customize > Skills); code execution must be enabled [DOC]. Local MCP servers work in Claude Desktop through desktop extensions (`.mcpb`) [DOC]. Claude.ai custom connectors need an **HTTPS MCP server URL** [DOC].
   - **ChatGPT:** Skills exist, but only for **Business, Enterprise, Healthcare and Edu** users, and are added with "Upload from your computer" [DOC]. Custom MCP servers need a **public HTTPS endpoint or an OpenAI "Secure MCP Tunnel"**. They are available on Business / Enterprise / Edu web (Pro: read/fetch only) [DOC].
   - **No official API was found** that lets a local tool install a skill into a Claude.ai or ChatGPT account automatically.
3. **There is a security gap in the ecosystem.** The most-starred tools solve *installation*:
   - `vercel-labs/skills` (40,949★ [API]) supports 79 agents per its README;
   - `numman-ali/openskills` (10,838★ [API]).

   Their README introductions say nothing about pre-installation security inspection, file-level provenance or fail-closed admission [DOC: README top sections only; deeper docs **not reviewed**]. Claude Code skills can contain features with real execution power: `` !`command` `` lines that run before the model sees the content, `allowed-tools`, `hooks` [DOC]. Static inspection of these is valuable, and rare.

**Recommendation (for owner decision):**
- Position REALITY OS as **the trust and lifecycle layer for Agent Skills**: verified import, pinned provenance, fail-closed inspection, cross-agent reach analysis, reviewed updates and rollback.
- It works *with* existing installers and marketplaces, rather than as yet another installer or awesome-list.

**Integration plan in three honest tiers:**

| Tier | Agents | Mechanism | Status |
|---|---|---|---|
| T-A native file distribution | Claude Code (and the other file-based agents already in v4) | managed copy into documented paths | proposed for R1 |
| T-B local MCP (read-only, stdio) | Claude Desktop (via `.mcpb`), Claude Code, other MCP clients | an approved-skills catalog, read-only | proposed for R2 |
| T-C account upload / remote | Claude.ai, ChatGPT Skills, ChatGPT / Claude.ai remote MCP | **manual export ZIP** by the user; remote MCP **not proposed** (needs an internet-reachable endpoint: conflicts C-2, C-3) | export proposed; remote OPEN |

**The answer to the strategic question** ("why choose REALITY OS?") is given in §20.4: *the only place where a developer can see, before installing, exactly what a skill can do, which agents it will reach, where it came from (commit-pinned), and what changed in an update, all offline and free.*

---

## 2. Existing Architecture Assessment

### 2.1 What was inspected

| Item | Finding |
|---|---|
| Project stage | S0 done (`s0-baseline.md`). Rev 4 (`v4-proposed-plan.md`) is **proposed, not approved**. The decision register is at candidate 2, **under owner review**. **No v2 stage (S1+) has started.** M3 (remote repository) is **OPEN**. |
| Code [CODE] | `tools/validate.py` (37 rule IDs, 16 families); `intel/` prototype: `github.py` (search, recursive tree, raw fetch), `analyze.py` (lenient frontmatter, license class, regex security scan, dependencies, quality), `store.py` (JSON index, approve), `graph.py`, `compose.py`, `directory.py`; 1 skill (`skills/scam-check`); 65 tests |
| Owner decisions relevant here | D-ZC zero-cost; D-C1 no automatic execution of imported content; D-C3 all network via the central policy; D-C4 compatibility L1–L4; D-AG; OLL; CU-1 Copilot (UNVERIFIED); CU-2 no execution in v2; CU-5 REALITY OS runs no agents; CU-10 no telemetry; A1 / A1b / A1c (`allowed-tools` per permission, Level 4; `Bash(*)` = HIGH; no overlay); A6 `V-` / `A-` namespaces; A7b local analytics only; K6 privacy boundary; R-c (personal data never reaches agent directories or providers) |
| Pending proposals relevant here (candidate 2) | INV (inventory, snapshot, source integrity), OPEN-T (identity), SEC-SCAN (categories, BLOCKED, exceptions), EXEC (execution layers), OPEN-R (releases), OPEN-UI (CLI-only approvals), S-P / S-W (destination safety) |

### 2.2 Existing components that can be reused

| Component | Reuse | Change needed |
|---|---|---|
| `intel/github.py` | GitHub REST access, rate-limit handling, transport injection for tests | **Pin every fetch to a commit SHA** (finding F-1 below); add update checks |
| `intel/analyze.py` | frontmatter parsing, license classification, dependency detection | to be superseded by the S2 security engine and SEC-SCAN categories |
| `intel/store.py` | approval concept | replaced by the SQLite registry (S3, v4) |
| `tools/validate.py` | 37 quality rules, used as the quality gate for imported skills | none |
| `intel/graph.py`, `compose.py` | overlap and relationship detection (§11) | none in this proposal |
| `intel/directory.py`, `site/` | public directory (static) | must not republish unlicensed content (GN-F, ADR-0008) |
| v4 S11 activation rules (per-path reach, one-level placement, agent notices) | the core of the T-A adapters | none |

### 2.3 New findings in the existing code

| # | Finding | Evidence |
|---|---|---|
| F-1 | **Fetches are not pinned to a commit.** The tree is read by branch name (`git/trees/{branch}`), and files are then fetched by branch from `raw.githubusercontent.com`. A push between the two requests can mix two versions. | `intel/github.py` (tree by `branch`; `_raw(repo, branch, path)`) [CODE] |
| F-2 | Identity = SKILL.md blob SHA only; `references/` and `assets/` are not scanned | already recorded (professional review B.2-1, B.2-2) |
| F-3 | Only up to 12 script and dependency files per skill are analyzed (`MAX_TEXTS_PER_SKILL`) | [CODE] |

### 2.4 Does existing architecture address GitHub ingestion or MCP?

**GitHub ingestion: yes, partly.**
- v4 S3 (catalog, SHA cache, ETags, budgets) and S8 (discovery v2);
- candidate 2 INV, OPEN-T, SEC-SCAN (proposed).

**MCP: no.**
- No REQ document mentions MCP, ChatGPT, Claude Desktop or Claude.ai (searched 2026-11-26).
- The only MCP references are in P4 ("no new MCP server reference" in L3 diffs) and an S2 test fixture (`mcp-builder`).
- **An MCP server is therefore new scope.**

### 2.5 Conflicts with existing decisions (left OPEN)

| # | Conflict | Existing item | Why it conflicts |
|---|---|---|---|
| C-1 | Supported agents | BR-5, MP-13, CU-1, D-AG (agents: Claude Code, Codex, Cursor, Gemini CLI, Antigravity, Copilot) | Claude Desktop, Claude.ai and ChatGPT are **new targets**. Adding them is an owner decision. |
| C-2 | Remote MCP for ChatGPT / Claude.ai | D-ZC, D-C3, local-first (ZC-STO, AP-10) | Both products require an **HTTPS endpoint reachable from their cloud** (or a vendor tunnel) [DOC]. That means hosting or a tunnel (possible cost, inbound exposure), and REALITY OS content leaving the machine on each request. |
| C-3 | Content sent to AI providers | K6, R-c | A G-class skill sent to a provider is **not** forbidden by K6, which covers personal data. But any path that sends REALITY OS data to a provider must be shown to carry **no** P-class data (§8.5). |
| C-4 | MCP as a distribution channel | gate 11 (class G for activation), SEC-SCAN, S-P / S-W, A1 | Returning skill instructions into an agent context through MCP is **activation by another route**. It must pass the same gates, or it bypasses them. |
| C-5 | MCP write tools / UI | OPEN-UI1 (approvals CLI-only, proposed) | Any MCP tool that imports, approves or enables would be a new approval surface → excluded (§8) |
| C-6 | Adoption metrics | CU-10 (no telemetry), A7b | "Active installations" and "returning users" **cannot be measured** without telemetry. Only public signals or opt-in reports (§24). |
| C-7 | Claude.ai → Claude Code sync | — | Skills enabled in Claude settings sync one-way into `~/.claude/skills/synced/` (read-only) [DOC]. They bypass REALITY OS inspection. REALITY OS must never write there, and must report them as "externally managed". |
| C-8 | Symlink-based installs | S-P (refuse symlinked destinations, proposed); Claude Code follows symlinks [DOC] | Some installers may link skills into agent directories [UNVERIFIED for each tool]. REALITY OS will copy, never link. |
| C-9 | Claude Code plugins | D-C1, CU-2, A1 | Plugins can bundle **hooks and MCP servers** (executable components) [DOC]. Only the `skills/` part is in scope; other components are reported, never installed. |
| C-10 | Anthropic Skills API (`/v1/skills`) | D-ZC | Paid API → excluded |
| C-11 | Release sequencing | OPEN-R (proposed); MP-16 | The new tiers must be placed into R0–R3 without breaking the MP-16 order (§15) |

---

## 3. Proposed Architecture

### 3.1 Principles
1. **GitHub is a source; the registry is the truth.** Agents receive only approved, verified copies.
2. **Read ≠ install ≠ activate ≠ execute.** This is the v4 rule, extended to MCP.
3. **Fail closed.** Uncertain classification → not activatable (SEC-SCAN).
4. **Offline after import.**
5. **No new paid dependency; no telemetry.**
6. **Adapters are thin and independent.** One adapter per agent; none can affect another.

### 3.2 Component view

```mermaid
flowchart LR
  subgraph Sources
    GH[GitHub REST API\n(optional, via net.py)]
    LOCAL[Local folder / ZIP]
  end
  subgraph Core["REALITY OS core (offline-capable)"]
    RES[Source Resolver\nURL → owner/repo@commit:path]
    INV[INV: Inventory + Source Integrity\n+ Snapshot store]
    NORM[Normalizer\nformat detection → Skill Package]
    SEC[SEC-SCAN + V- quality rules\n+ capability extraction]
    REG[(Unified Skill Registry\nSQLite catalog.db)]
    UPD[Update Monitor]
    EVO[Evolution Core\n(global scope only)]
  end
  subgraph Adapters
    ACC[Claude Code adapter\n(file, T-A)]
    AOT[Other file-based adapters\n(v4: Codex, Cursor, Gemini, Antigravity, Copilot*)]
    MCP[REALITY OS MCP server\n(stdio, read-only, T-B)]
    EXP[Export ZIP\n(manual upload, T-C)]
  end
  GH --> RES --> INV
  LOCAL --> INV
  INV --> NORM --> SEC --> REG
  REG --> UPD --> GH
  REG --> EVO --> REG
  REG --> ACC & AOT & MCP & EXP
  PDB[(personal.db)] -. never read .-x MCP
  PDB -. never read .-x EXP
```

\* Copilot only after S0b verification (CU-1).

### 3.3 Dependencies and architectural impact of each new component

| Component | Depends on | Impact |
|---|---|---|
| Source Resolver | `net.py` (S1), D-C3 | new; small |
| INV / Snapshot | candidate-2 INV (pending) | **blocking**: everything else assumes it |
| Normalizer | INV | new; defines the Skill Package |
| Registry | S3 (catalog), OPEN-T | extends the v4 schema (§6) |
| Update Monitor | S8, Registry | extends S8 with commit pinning |
| Claude Code adapter | S11-G, S-P / S-W, A1, Q-EXEC1 | specializes S11 |
| MCP server | Registry, gate 11, SEC-SCAN, OPEN-UI1 | **new surface**; new decision (C-4, C-5) |
| Export ZIP | Registry, K6 tests | new; user-initiated only |
| Evolution integration | S12a (global scope) | no personal scope involved |

---

## 4. GitHub Import and Update Workflow

### 4.1 Accepted inputs

| Input | Example | Resolution |
|---|---|---|
| Repository | `owner/repo`, `https://github.com/owner/repo` | default branch → commit SHA |
| Tree path | `https://github.com/owner/repo/tree/<ref>/<path>` | ref → commit SHA; path. Ambiguous refs containing `/` are resolved by trying the longest matching ref [UNVERIFIED method]. |
| SKILL.md blob | `…/blob/<ref>/<path>/SKILL.md` | parent directory = skill |
| Pinned | `owner/repo@<40-hex SHA>:<path>` | used as is |
| Local | folder or ZIP | local INV path (§2.1.9 of candidate 2); ZIP through safe extraction (§5.3) |

### 4.2 Import sequence (one skill)

```mermaid
sequenceDiagram
  participant U as User (CLI)
  participant R as Resolver
  participant G as GitHub API
  participant I as INV + Snapshot
  participant S as SEC-SCAN
  participant DB as Registry
  U->>R: import owner/repo/tree/main/skills/pdf
  R->>G: GET /repos/{o}/{r} (repo id, default branch, license)
  R->>G: GET /repos/{o}/{r}/commits/{ref}  → commit SHA C
  R->>G: GET /repos/{o}/{r}/git/trees/{treeSHA(C)}?recursive=1
  alt truncated = true
    R->>G: walk subtrees non-recursively
  end
  R->>I: entries under path (names, modes, blob SHAs)
  I->>G: fetch each blob at commit C; verify the Git blob SHA
  I->>I: classify, exclude, reject (symlink 120000, submodule 160000)
  I->>DB: manifest + snapshot (COMPLETE / INCOMPLETE / REJECTED)
  S->>DB: scan state + capabilities + V- rule results
  DB-->>U: inspection report (nothing is installed)
```

**Facts used:**
- Recursive trees are limited to **100,000 entries / 7 MB**; larger trees are `truncated` [DOC: docs.github.com/en/rest/git/trees].
- Unauthenticated REST: **60 requests/hour**; authenticated: **5,000/hour** [DOC: rate-limits page].

**Not verified:**
- the search API limits;
- whether `304 Not Modified` responses count against the limit;
- whether `raw.githubusercontent.com` downloads by commit SHA count against the REST limit.

**Blob download (OPEN Q-G1).**

| Option | Requests | Consistency | Risk |
|---|---|---|---|
| a. `GET /repos/{o}/{r}/git/blobs/{sha}` | 1 API request per file | content-addressed | API budget (60/h unauthenticated) |
| b. raw file by **commit SHA** | not counted as REST [UNVERIFIED] | immutable URL per commit; blob SHA verified after download | new host already on the allowlist (`raw.githubusercontent.com`) |
| c. tarball at commit | 1 request | single archive | archive attacks → strict safe extraction required (§5.3) |

**Proposed default:** (b) with blob-SHA verification; (a) as fallback; (c) only for large repositories, opt-in.

### 4.3 Provenance recorded

Recorded per version:
- `repo_id` (numeric, stable across renames [DOC: REST repository object; stability **UNVERIFIED**]);
- `owner/repo` at retrieval;
- `path`;
- requested ref;
- resolved **commit SHA** and tree SHA;
- per-file Git blob SHA and SHA-256;
- retrieval timestamp (UTC);
- license (repo SPDX, SKILL.md `license`, LICENSE file in the skill);
- default branch;
- `pushed_at`;
- archived flag.

### 4.4 Updates

| Event | Detection | Behavior |
|---|---|---|
| New commit touching the path | `GET /repos/{o}/{r}/commits?sha=<branch>&path=<path>` since the pinned SHA, or compare `base...head` | new **candidate version**, fully imported and scanned; **never** replaces the active one |
| New release | `GET /repos/{o}/{r}/releases/latest` | shown as information; a release tag is resolved to a commit like any ref |
| Path removed | new tree lacks the path | "upstream removed"; the local copy stays usable; search the new tree for the same SKILL.md `name` and content hash → "possibly moved" |
| Repository renamed or transferred | `repo_id` unchanged, name changed | update the display name; record the provenance event |
| Repository deleted or private | 404 | "upstream unavailable"; local copy kept |
| Force push (pinned commit unreachable) | the commit is not in the branch history [method UNVERIFIED] | warning: "pinned commit no longer on branch" |
| Archived | `archived = true` | warning; no automatic action |

**Update approval:**
1. The user sees a **diff**: files, frontmatter, capabilities, scan state, reach.
2. Approving it creates a new active version.
3. The old version is kept for **rollback** (P9 pattern).
4. **Version pinning:** a skill can be pinned. A pinned skill shows "update available" but never moves.
5. Update checks run only on demand, or on a user-configured schedule within the API budget (S8, MP-11 "no auto-replace").

---

## 5. Security and Trust Model

### 5.1 Base: the pending candidate-2 proposals (not re-specified here)

| Proposal | Provides |
|---|---|
| INV | source integrity, immutable snapshot, symlink / special-file / collision rejection, closed exclusions |
| OPEN-T | identity pair; any change invalidates approvals |
| SEC-SCAN | categories E0–E4; BLOCKED is non-exceptable; ADMISSIBLE only at 100% coverage |
| EXEC | the execute bit is hygiene only; E0 acknowledgment; A1 unchanged |
| S-P / S-W | no-follow destination; type-aware verification |

This proposal **depends** on them. If they are not approved, the trust model below is incomplete.

### 5.2 Additions specific to the skills ecosystem

| # | Threat signal | Source of the rule | Proposed handling |
|---|---|---|---|
| X-1 | **`` !`command` `` lines in SKILL.md.** Claude Code runs them before the model sees the content. | [DOC: code.claude.com skills] | Classified as **executable content** (as E0): Level-4 acknowledgment (Q-EXEC1). The activation output recommends `"disableSkillShellExecution": true` [DOC]. |
| X-2 | `hooks` in skill frontmatter | [DOC: frontmatter fields, from a summary of the page] | Treated as **privileged**: HIGH risk, a Level-4 approval like A1. Never auto-approved. |
| X-3 | `allowed-tools` | A1 (OWNER DECISION) | unchanged: per-permission Level-4 approval; `Bash(*)` = HIGH |
| X-4 | Plugin components (hooks, MCP servers, agents, commands) | [DOC: plugins overview] | never installed by REALITY OS; reported as "unsupported component" (C-9) |
| X-5 | Installation instructions in README or SKILL.md (package installs, piping a downloaded script into a shell) | MP-4, D-C1 | text only; flagged as "installation step requested"; **never executed** |
| X-6 | Declared dependencies (`requirements.txt`, `package.json`, …) | MP-4, GN-E | parsed statically; never installed; optional OSV lookup only if the owner enables it (v4 S2) |
| X-7 | Network targets (URLs, hosts, MCP server references) | MP-4, P4 | extracted and listed as a capability "network" |
| X-8 | Credential paths (SSH keys, `.env`, keychains, browser profiles) | MP-4 | finding (A- rules) |
| X-9 | Destructive operations (recursive forced deletion, forced Git pushes, disk tools) | MP-4 | finding |
| X-10 | Prompt injection in any text file (including references, nested) | MP-4 "Hidden instructions in references" | SEC-SCAN S-1 (all files) |
| X-11 | Archives inside a skill | SEC-SCAN E2 | BLOCKED (not scannable) |
| X-12 | Skill name collision with an existing skill at the destination | Agent Skills: `name` must match the folder [DOC] | refuse; the user chooses (§6.1) |
| X-13 | Synced claude.ai skills (`~/.claude/skills/synced/`) | [DOC] | inventoried as externally managed; never modified |

### 5.3 Safe extraction (local ZIP imports and tarball option c)

- Do not use the general extract-all of the standard library.
- Iterate the members and reject:
  - absolute paths, `..`, symlinks or hard-link members, device entries;
  - duplicate names after NFC and case folding;
  - nested archives (E2);
  - any member when total size or member count exceeds configured caps (zip-bomb guard; values OPEN, Q-OPEN-7 of candidate 2).
- Write each member through INV into the snapshot store, never into a working directory.

### 5.4 Limitations of static analysis (stated in every report)

Static inspection **cannot**:
1. prove that a skill is safe;
2. detect natural-language manipulation that has no known pattern;
3. read images that multimodal agents can read (E3-I);
4. see what a script downloads or does **at run time**, when an agent runs it;
5. detect a time-delayed or condition-triggered behavior;
6. detect a malicious dependency version published later;
7. predict how a specific model will interpret instructions.

**Required wording in every report:** *"Static inspection only. Not proof of safety."* (as the S2 acceptance in v4).

---

## 6. Unified Skill Registry Schema

The registry extends the v4 `catalog.db` (S3; SQLite; local). **No personal data is stored here** (K6, C3-a): `personal.db` stays separate.

| Table | Key fields (requested fields marked ●) |
|---|---|
| `skill` | ● `skill_id` (`gh:<repo_id>:<path>` or `local:<uuid>`); ● name; ● description; ● category, tags (from the index, or derived and labeled "derived"); ● source repository; ● owner; created_at |
| `skill_version` | `version_id`; `skill_id`; ● version (SKILL.md `metadata.version` if any, else the commit short SHA); ● commit SHA; tree SHA; identity pair (`content_hash`, `security_manifest_hash`); `manifest_id`; ● license (three sources + class); retrieved_at; status (`candidate` / `active` / `superseded` / `rolled-back`) |
| `file` | ● file manifest: one row per manifest entry (F1–F11 of candidate 2) |
| `scan_result` | ● security inspection: version_id, scan state, coverage, findings (`A-` IDs), policy-manifest hash, date |
| `quality_result` | `V-` rule results (37 IDs) |
| `capability` | ● required capabilities: `shell`, `network` (hosts), `filesystem-write`, `credentials-access`, `allowed-tools` entries, `hooks`, `!`-commands, `mcp-reference` |
| `dependency` | ● dependencies: kind (`pip` / `npm` / `system` / `skill` / `mcp`), name, version spec, declared-in file; **never installed** |
| `compatibility` | ● per agent × path: L1 (format) … L4 (user-reported, CU-5); evidence; date |
| `installation` | ● installation status: agent, destination path, the agents reached (s0 §5.6), installed `version_id`, ● **enabled / disabled**, verification (S-W / S-H) |
| `update_check` | ● update availability: last check, upstream head SHA, `changed` / `removed` / `moved?` / `unavailable` |
| `provenance_event` | ● provenance history (append-only): import, rescan, approve, exception, install, disable, update, rollback, rename-seen, removed-upstream |
| `approval`, `exception`, `acknowledgment` | candidate-2 binding fields |
| `duplicate_group` | `content_hash` → versions from different sources |

### 6.1 Duplicates
- **Same `content_hash` from different repositories** (forks, mirrors): one duplicate group. The user picks the preferred source, and others are shown as "duplicate of".
- **Same `name`, different content:** a **name conflict**.
  - Two such skills cannot be installed into the same agent path, because the folder name must equal `name` [DOC: agentskills].
  - REALITY OS never renames a third-party skill silently: renaming changes the frontmatter, which is a modification.
  - The user chooses which one to install at that path.

### 6.2 Conflicting versions
- One **active** version per skill per installation path.
- Different paths may hold different versions only with an explicit user choice, shown in the reach view.

### 6.3 Dependency conflicts
- Recorded and shown (for example two skills pinning different versions of the same Python package). Not solved by installing anything (D-C1, CU-2).
- **Skill-to-skill** references (one skill telling the agent to use another) are recorded as `dependency.kind = skill`, with a "missing" warning.

### 6.4 Repository changes
See §4.4. The `repo_id` is the stable key, and names are attributes.

---

## 7. Agent Integration Matrix

**Legend:** **N** native skills support · **M** MCP tools/resources · **F** file-based distribution · **U** manual upload or import · **✗** unsupported.

| Agent | N | M | F | U | What REALITY OS can do (proposed) | What it **cannot** do | Plans / limits | Source |
|---|---|---|---|---|---|---|---|---|
| **Claude Code** | ✓ SKILL.md in `~/.claude/skills/`, `.claude/skills/`, nested, `--add-dir`, plugins, enterprise | ✓ (MCP client) | ✓ | — | managed copy (T-A); optional local **marketplace directory** for skills-only plugins (OPEN Q-G5); MCP read-only (T-B) | write to `synced/`; manage enterprise skills | `.claude/skills` is also read by Cursor [DOC-0b] | code.claude.com/docs/en/skills.md; plugin-marketplaces.md |
| **Claude Desktop** | skills through the user's Claude account (upload) [UNVERIFIED that Desktop exposes uploaded skills identically] | ✓ local MCP via **desktop extensions (`.mcpb`)** | ✗ (no documented local skills folder) | ✓ (account upload) | ship REALITY OS's own MCP server as a `.mcpb` (T-B); export ZIP for upload (T-C) | install skills silently into the account | Team / Enterprise owners can control extensions [DOC] | support.claude.com 10949351; claude.com/docs/connectors/custom/desktop-extensions |
| **Claude.ai (web)** | ✓ Customize > Skills > Upload ZIP; code execution required | ✓ custom connectors need an **HTTPS MCP server URL** | ✗ | ✓ | **export ZIP** for manual upload (T-C) | local MCP (no localhost path documented); automatic install | Skills: Free, Pro, Max, Ultra, Team, Enterprise per the support article [DOC] (another page omits Free: conflict noted); custom connector: Free allows one [DOC] | support.claude.com 12512180 |
| **ChatGPT** | ✓ Skills (SKILL.md, Agent Skills standard); "Upload from your computer"; uploads are scanned ("Needs Review" / "Blocked") | ✓ custom MCP apps: **public HTTPS endpoint or Secure MCP Tunnel**; web only | ✗ | ✓ | **export ZIP** for manual upload (T-C) [ZIP format for ChatGPT **UNVERIFIED**] | local MCP; automatic install; any install on Free / Plus | Skills: Business, Enterprise, Healthcare, Edu [DOC]. MCP: Business, Enterprise / Edu; Pro read/fetch only [DOC] | help.openai.com 20001066; 12584461; developers.openai.com/plugins/deploy/connect-chatgpt |
| Codex | ✓ (`.agents/skills`, `~/.agents/skills`) | ✓ [UNVERIFIED in this research] | ✓ | — | T-A (v4 scope) | — | — | DOC-0b §5.2 |
| Cursor | ✓ (also reads `.claude/skills`, `.codex/skills`) | ✓ [UNVERIFIED] | ✓ | — | T-A (v4 scope) | — | cross-reach | DOC-0b §5.4 |
| Gemini CLI (legacy), Antigravity | ✓ | [UNVERIFIED] | ✓ | — | T-A (v4 scope) | — | Antigravity refs/assets UNVERIFIED | DOC-0b |
| GitHub Copilot | UNVERIFIED (CU-1) | — | — | — | after S0b only | — | — | CU-1 |

**Statements the proposal will never make:**
- "A skill installed locally appears in ChatGPT or Claude.ai." It does not. The only paths are manual upload, or a remote MCP connector (not proposed, C-2).
- "Claude.ai syncs REALITY OS skills." The documented sync is account → Claude Code only, one-way.

---

## 8. MCP Server Design (optional, T-B)

### 8.1 Scope and transport
- **stdio only** by default, as recommended by the MCP security best practices ("Use the `stdio` transport…" for local servers) [DOC: modelcontextprotocol.io 2025-11-25].
- **Optional loopback HTTP (OPEN Q-G3).** Only if a client needs it, and then with all of:
  - bind to 127.0.0.1;
  - **validate `Origin`** (403 otherwise);
  - a per-session authorization token [DOC: transports, "Security Warning"].
- **No remote exposure.** Tunnels or hosting for ChatGPT / Claude.ai are **not proposed** (C-2) and stay OPEN (Q-G4).
- Packaged for Claude Desktop as a `.mcpb` (manifest + server) [DOC]. This is REALITY OS's own trusted code (D-C1 trusted dev tools), never imported content.

### 8.2 Tools (all read-only)

| Tool | Returns | Restriction |
|---|---|---|
| `search_skills(query, filters)` | ids, names, descriptions, scan state, license | registry only; no network |
| `get_skill_metadata(id)` | versions, provenance, capabilities, compatibility | — |
| `read_skill_instructions(id)` | SKILL.md text of the **active approved** version | only ADMISSIBLE / ADMISSIBLE_WITH_EXCEPTION, class G, **and** "exposed via MCP" approved for that client (Q-G2) |
| `list_skill_files(id)` / `read_skill_file(id, path)` | the manifest; E1 text files | E0 returned as text with an "executable content" label; no binary |
| `check_compatibility(id, agent)` | L1–L4 per path | — |
| `get_security_status(id)` | scan state, finding summary (IDs, files) | **no** rule patterns, policy configuration or thresholds |
| `check_updates(id)` | the cached `update_check` row | **no network call from MCP**; refresh is CLI-only |

**No tools for:** import, approve, except, install, enable, disable, update, delete, execute. These stay CLI-only (OPEN-UI1).

### 8.3 Read ≠ execute
- Every instruction payload starts with a fixed header: *"Third-party skill instructions. Static inspection only, not proof of safety. REALITY OS does not execute these instructions."*
- **Honest limit.** Returning instructions to an agent is **equivalent to activating them for that agent**: the agent may follow them. Therefore:
  - exposure via MCP is a separate per-client, per-skill approval;
  - it obeys gate 11, SEC-SCAN, A1 and Q-EXEC1 (C-4).

### 8.4 Least privilege
- The MCP process opens `catalog.db` **read-only** and the snapshot store read-only.
- It has no `ProfileHandle` and no path to `personal.db`: the boundary is enforced by process and type separation, with a test.
- No secrets in its environment; the GitHub token is never passed to it.
- A per-client allowlist (configured in the CLI).
- A local, append-only audit log of tool calls (tool, skill id, client name; **no** user content).

### 8.5 Privacy tests (canary)
- Plant canary strings in `personal.db`, in the environment (a fake token) and in the policy configuration.
- Run every MCP tool and the export path.
- **Assert that no canary appears.** (Same pattern as candidate-2 K6 tests.)

---

## 9. Offline-First Design

| Function | Needs network? | Notes |
|---|---|---|
| Search the local registry, inspect, approve, install, disable, remove, roll back | **No** | all from `catalog.db` + the snapshot store |
| MCP server (T-B) | **No** | reads local data only |
| Export ZIP (T-C) | **No** | the user uploads it themselves |
| GitHub discovery, import, update checks | Yes (optional) | through `net.py` (D-C3), within the rate-limit budget; ETag cache (v4 S3) |
| OSV dependency lookup | Yes (optional, off) | only if enabled (v4 S2) |

- No paid API, subscription, hosting, external database or AI model is required (D-ZC).
- A **GitHub token is optional**; when used, it follows the C1-a/b rules (pending Q-02/Q-03).

---

## 10. User Experience Workflow

### 10.1 Flow (CLI first; the dashboard is read-only until OPEN-UI2 is decided)

```
reality skills search "pdf"            → results: name, source, ★ (shown, never used for ranking), license, last update
reality skills inspect gh:anthropics/skills/skills/pdf
    → source @ commit, license, file tree, capabilities, scan state, V- quality, reach preview
reality skills import <same>           → snapshot + scan; nothing installed
reality skills approve <id>            → Level-4 prompts: allowed-tools (A1), E0 / !-commands (Q-EXEC1), hooks (X-2), exceptions
reality skills install <id> --agent claude-code --scope user
    → shows "this path is also read by: Cursor" → confirm → S-P / S-W
reality skills updates                 → list candidates
reality skills diff <id>               → files, frontmatter, capabilities, scan, reach
reality skills update <id> | rollback <id> | pin <id>
reality skills disable <id> --agent …  → removes only REALITY OS-managed copies; other skills untouched
reality skills export <id> --for claude-ai|chatgpt  → ZIP + a checklist of what the user must do manually
```

### 10.2 UI structure (local dashboard, read-only in R2)
1. **Discover:** search results with filters (license, agent, scan state).
2. **Skill page:** Source & License · Files · Capabilities · Security · Quality · Compatibility & Reach · Versions.
3. **Library:** installed, enabled / disabled per agent, drift (S-H).
4. **Updates:** candidates with a diff.
5. **Export:** the manual-upload guides for Claude.ai and ChatGPT.

Every write action shows the equivalent CLI command (OPEN-UI1).

### 10.3 Removal safety
- REALITY OS removes only directories it created, after verifying them with S-H.
- A directory whose contents were changed is **not** deleted. It is reported, and the user decides.
- Other skills and agent files are never touched.

---

## 11. Evolution Core Integration (global scope only)

| Capability | Method | Output |
|---|---|---|
| Missing capabilities | compare the user's declared needs (explicit only, S9a; local) with registry coverage | **local** suggestion list; never leaves the machine (K6) |
| Overlapping skills | `intel/graph.py` similarity + `duplicate_group` | "overlaps with" report |
| Outdated instructions | static rules: references to deprecated paths or flags in agent docs (rule list maintained in policy); `pushed_at` age; archived flag | "possibly outdated" with the reason |
| Compatibility problems | frontmatter fields versus agent profiles (L1 / L2) | per-path warnings |
| Better skills | same function (graph) + higher quality score + scan state | recommendation with an explanation; **never** automatic replacement (MP-11) |
| Metadata and quality improvements | `V-` rule failures → suggested edits | an **L2 proposal** for the skill author (an exportable issue text). Never applied to third-party originals (P1). |

**Prohibitions (existing):**
- no change to security policy (MP-7, AP-7);
- no silent replacement;
- all proposals reviewable and reversible (P9 pattern).

---

## 12. Threat Model

| Threat | Vector | Mitigation | Residual |
|---|---|---|---|
| Malicious script | `scripts/`, `` !`cmd` ``, hooks | never executed by REALITY OS; E0 / X-1 / X-2 acknowledgment; A1 | the agent may still run it after the user accepts |
| Prompt injection | any text file | SEC-SCAN all files; labels | unknown patterns |
| Supply-chain update attack | upstream push after approval | commit pinning; a new version needs approval; diff | the user approves a malicious diff |
| Fetch mixing (F-1) | branch-based reads | commit-pinned tree + blob SHA verify | — |
| Typosquatting / impersonation | similar repository or skill names | show `repo_id`, owner, age, archived flag; duplicate groups | user error |
| Archive attacks | ZIP or tarball | safe extraction (§5.3) | — |
| Symlink / path redirection | source or destination | INV + S-P / S-W | Windows handling OPEN (Q-OPEN-17) |
| Cross-agent leakage | shared paths | reach view (s0 §5.6) | — |
| MCP data exfiltration | tool responses | read-only process; no personal.db access; canary tests | — |
| DNS rebinding (if HTTP) | browser → localhost | stdio default; Origin + token | — |
| Token leakage | logs, MCP | C1-a/b; not passed to MCP | — |
| License violation | redistribution | GN-F / ADR-0008: no republishing without permission | the user's own use is the user's responsibility |
| Rate-limit exhaustion | large imports | budgets, ETags, back-off (S0-4) | slow imports when unauthenticated |

---

## 13. Failure Scenarios

| Scenario | Behavior |
|---|---|
| GitHub unreachable | offline functions continue; imports fail with a clear message |
| Rate limit hit | stop, show the reset time, resume later; never partial-admit |
| Truncated tree | subtree walk; if still incomplete → INCOMPLETE → not admissible |
| Blob SHA mismatch | INCOMPLETE; retry later |
| Upstream deleted or force-pushed | local copy kept; warning |
| Scan engine error | NOT_SCANNED (fail closed) |
| Destination is a symlink, or modified | refuse / report drift |
| Name conflict at the destination | refuse; the user chooses |
| Agent changes its skills path (docs drift) | L1 / L2 tests fail; adapter disabled until updated |
| Claude.ai / ChatGPT upload rejected by the vendor | out of REALITY OS's control; the export checklist explains the vendor scan states ("Needs Review" / "Blocked" for ChatGPT [DOC]) |
| MCP client requests a non-approved skill | refused with the reason |
| Disk full in the snapshot store | import aborted; no partial blobs (temporary-file + rename, SI-6) |

---

## 14. Testing Strategy (all specified, none implemented)

| Area | Tests |
|---|---|
| Resolver | every input form; ambiguous refs; pinned SHA; 404 / 301 handling (fake transport) |
| Commit pinning (F-1) | push simulated between tree and blob fetch → still consistent |
| Rate limits | 403 / 429 + reset headers; budget stop |
| Normalizer | Agent Skills folder; plugin repository (only `skills/` taken); marketplace file; awesome-list (no content → no import); nested multi-skill repositories |
| Security | malicious corpus: injection in nested references, `` !`cmd` ``, hooks, credential reads, destructive commands, archives, symlinks, Unicode tricks |
| Registry | duplicates, name conflicts, version pins, rollback byte-identical (P9), provenance append-only |
| Adapters | L1 / L2 per path (v4); reach listing; S-P / S-W; `synced/` never written |
| MCP | contract tests over stdio; no write tools; non-approved refused; canary privacy tests; no network from the MCP process (socket guard) |
| Export | ZIP structure (folder name = `name`, SKILL.md present) per the Claude.ai article [DOC]; the ChatGPT format is checked by the user [UNVERIFIED] |
| Offline | every non-GitHub function with the network disabled |
| Cross-platform | macOS, Linux; Windows OPEN |

---

## 15. Implementation Phases (mapped to OPEN-R; nothing starts without approval)

| Phase | Content | Depends on | Release (proposal) |
|---|---|---|---|
| G0 | Owner decisions in §17; candidate-2 approvals (INV, OPEN-T, SEC-SCAN, EXEC) | — | before R0 |
| G1 | Resolver + commit pinning (fix F-1) + provenance fields | S1 `net.py`, INV | R0 |
| G2 | Registry tables (§6) inside S3 | S3, OPEN-T | R0 |
| G3 | Capability extraction X-1…X-13 | S2, SEC-SCAN | R0–R1 |
| G4 | Claude Code adapter (T-A) | S11-G, S-P / S-W, A1, Q-EXEC1 | R1 |
| G5 | Update monitor + diff + pin + rollback | S8, G2 | R1 |
| G6 | Export ZIP (T-C) + guides | G2, K6 tests | R1–R2 |
| G7 | MCP server, stdio, read-only (T-B) + `.mcpb` | G2, gate 11, Q-G2 | R2 |
| G8 | Evolution integration (§11) | S12a, S12c | R3 |
| G9 | Remote MCP for ChatGPT / Claude.ai | **OPEN (Q-G4)**; conflicts C-2, C-3 | not scheduled |

**MP-16 check:**
- G1–G5 serve P0 / P1 items (security, discovery, monitoring).
- G7 (MCP) is a distribution mechanism and **not** an MP-16 item. Placing it in R2 does not violate MP-16 [ASSUMPTION: the owner agrees with that classification; Q-G6].

---

## 16. Resource and Storage Requirements ([ESTIMATE]; no measurement was made)

| Resource | Estimate | Basis |
|---|---|---|
| Snapshot store | Σ(file sizes) × versions kept. Example: 200 skills × 300 KB × 3 versions ≈ 180 MB | assumption: 300 KB per skill (not measured) |
| Registry (`catalog.db`) | a few MB for thousands of rows | SQLite row sizes |
| API requests per import | about 3 + (directories walked if truncated) + N files (option a) | §4.2 |
| Unauthenticated budget | 60 requests/hour ⇒ with option (a), about 1 small skill (≈ 50 files) per hour | [DOC] limit; the per-skill file count is an assumption |
| CPU / RAM | static scanning only; no model; < 1 GB RAM [ESTIMATE] | no ML |
| GPU | none | — |

---

## 17. Unresolved Decisions (owner)

| ID | Question |
|---|---|
| Q-G0 | Add Claude Desktop, Claude.ai and ChatGPT as targets (C-1)? In which tiers (T-A, T-B, T-C)? |
| Q-G1 | Blob-download method: raw-by-commit (b), API blobs (a), tarball (c) |
| Q-G2 | MCP exposure approval: per client and per skill (proposed), or per client only |
| Q-G3 | Allow a loopback-HTTP MCP transport at all |
| Q-G4 | Remote MCP (tunnel or hosting) for ChatGPT / Claude.ai: not proposed; keep OPEN or reject |
| Q-G5 | Generate a local Claude Code marketplace for skills-only plugins (in addition to, or instead of, direct copies) |
| Q-G6 | Treat the MCP server as a distribution mechanism outside MP-16 priorities |
| Q-G7 | Product positioning (§20): the "trust and lifecycle layer" |
| Q-G8 | Whether to publish an open "Skill Trust Report" specification (§20.3) |
| Q-G9 | Public repository and license for growth (depends on **M3, OPEN**) |
| — | All candidate-2 items remain pending; M3 remains OPEN |

---

## 18. Acceptance Criteria (for when implementation is approved)

1. Every import is **commit-pinned**; re-importing the same commit gives the same identity pair.
2. 100% of files of an imported skill are inventoried; INCOMPLETE skills are never admissible.
3. Nothing imported is ever executed by REALITY OS (D-C1, CU-2): AST and spawn-guard tests.
4. `` !`cmd` ``, hooks, `allowed-tools` and E0 files always require the documented Level-4 actions.
5. Activation shows every agent a path reaches; `synced/` is never written.
6. An update never replaces an active version without approval; rollback is byte-identical.
7. All non-GitHub functions pass with the network disabled.
8. The MCP server exposes only the seven read-only tools; the canary tests pass; there is no network from the MCP process.
9. Every report carries "Static inspection only. Not proof of safety."
10. No documentation claims automatic availability in Claude.ai or ChatGPT.

---

## 19. Competitive Landscape and Benchmarking

### 19.1 Method and limits

- **Metrics:** GitHub REST `GET /repos/{owner}/{repo}` on **2026-11-26 08:34 UTC** (fields `stargazers_count`, `forks_count`, `open_issues_count`, `license.spdx_id`, `created_at`, `pushed_at`) [API].
- `open_issues_count` **includes open pull requests** (GitHub's definition).
- **Growth trend:** **not verifiable** without star history. The column "★/day" is an **[ESTIMATE]**: stars ÷ days since creation, an average, not a trend.
- **Contributors, release frequency and PR activity:** **not collected** in this research.
- **Features:** from each README's top section only, read through the API. Deeper docs were **not reviewed**: a "—" means "not stated in what was read", never "absent".
- The repository `jeremylongshore/claude-code-plugins-plus-skills` now resolves to `jeremylongshore/tons-of-skills-marketplace` (API redirect).

### 19.2 Metrics (verified numbers, estimate column labeled)

| Repository | Category | ★ | Forks | Open issues + PRs | License (API) | Created | Last push | ★/day [ESTIMATE] |
|---|---|---|---|---|---|---|---|---|
| obra/superpowers | skills methodology (multi-agent) | 326,917 | 29,000 | 372 | MIT | 2025-10-09 | 2026-11-24 | 792 |
| anthropics/skills | official skills + spec | 200,719 | 23,470 | 1,581 | none at repo level | 2025-09-22 | 2026-11-16 | 467 |
| punkpeye/awesome-mcp-servers | MCP list | 98,522 | 20,952 | 5,474 | MIT | 2024-11-30 | 2026-11-25 | 136 |
| modelcontextprotocol/servers | MCP reference servers | 92,262 | 11,994 | 25 | NOASSERTION | 2024-11-19 | 2026-11-25 | 125 |
| ComposioHQ/awesome-claude-skills | skills list | 80,341 | 9,895 | 1,928 | none | 2025-10-17 | 2026-09-18 | 198 |
| hesreallyhim/awesome-claude-code | Claude Code list | 58,834 | 5,024 | 1,308 | NOASSERTION | 2025-04-19 | 2026-11-26 | 100 |
| anthropics/claude-plugins-official | official plugin marketplace | 48,251 | 5,050 | 1,332 | Apache-2.0 | 2025-11-20 | 2026-11-26 | 130 |
| wshobson/agents | agents / plugins collection | 42,909 | 4,544 | 8 | MIT | 2025-07-24 | 2026-11-24 | 88 |
| vercel-labs/skills | **cross-agent skills CLI** | 40,949 | 3,622 | 823 | MIT | 2026-01-14 | 2026-11-17 | 130 |
| VoltAgent/awesome-agent-skills | curated skills list | 37,557 | 4,227 | 73 | MIT | 2025-10-28 | 2026-11-15 | 95 |
| davila7/claude-code-templates | templates / CLI | 34,218 | 4,119 | 579 | MIT | 2025-07-04 | 2026-11-26 | 67 |
| openai/skills | official OpenAI skills | 29,152 | 2,066 | 300 | none | 2025-11-25 | 2026-10-28 | 80 |
| agentskills/agentskills | open standard | 27,644 | 2,083 | 131 | Apache-2.0 | 2025-12-16 | 2026-11-04 | 80 |
| travisvn/awesome-claude-skills | skills list | 15,940 | 2,201 | 964 | none | 2025-10-16 | 2026-04-28 | 39 |
| numman-ali/openskills | **universal skills loader** | 10,838 | 670 | 45 | NOASSERTION | 2025-10-26 | **2026-01-18** | 27 |
| modelcontextprotocol/registry | MCP registry | 7,499 | 1,065 | 136 | NOASSERTION | 2025-02-05 | 2026-11-25 | 11 |
| jeremylongshore/tons-of-skills-marketplace | plugin marketplace | 2,950 | 441 | 17 | MIT | 2025-10-10 | 2026-11-25 | 7 |

### 19.3 Observations (evidence-based)

1. **Demand is very large and recent.** Every skills repository above was created within about the last 14 months, and several have tens of thousands of stars [API].
2. **The leaders are content or standards, not management tools.** The two largest are a skills methodology and the official skills repository. The largest *tools* are `vercel-labs/skills` (installer, 79 agents per its README) and `openskills` (loader). openskills' last push was 2026-01-18, about 10 months ago [API]: a possible maintenance gap.
3. **The installers' READMEs present installation, search, update and removal.** Their top sections do not state pre-installation security inspection, commit-pinned provenance, or cross-agent reach analysis. This was not verified in deeper docs.
4. **Vendors are adding their own checks:**
   - ChatGPT scans uploaded skills ("Needs Review" / "Blocked") [DOC];
   - Claude's Enterprise plans mention scanning of third-party skills [DOC];
   - Claude Code admins can restrict marketplaces (`strictKnownMarketplaces`, `blockedMarketplaces`) [DOC].

   These checks are **vendor-side, opaque, plan-limited**, and run after upload.
5. **License ambiguity is common.** Several top repositories report no repo-level license through the API (anthropics/skills says many skills are Apache-2.0 individually) [API, README]. A per-skill license view is genuinely useful.
6. **Lists dominate visibility.** Awesome-lists gather stars quickly but offer no inspection. REALITY OS can *consume* them as discovery sources (MP-2), not compete with them.

---

## 20. Product Differentiation Strategy

### 20.1 Evaluation of the 15 candidate capabilities

| # | Capability | Competitors (as read) | Cost | Security impact | Demand signal | Verdict |
|---|---|---|---|---|---|---|
| 1 | One library, many agents | vercel-labs/skills (79 agents), openskills | M | reach risk | high (stars) | **needed, not unique** |
| 2 | GitHub discovery + one-click import | vercel `find` / `add`; openskills `install` | M | must stay "import ≠ install" | high | needed; "one-click" = import + inspection only |
| 3 | Security inspection before installation | not stated in the installers' READMEs; vendors scan after upload | H | core | rising (vendor features) | **core differentiator** |
| 4 | Registry with version and provenance | Claude Code marketplace ref/sha pinning [DOC] | M | core | medium | **differentiator** (file-level, cross-agent) |
| 5 | Cross-agent compatibility analysis | — | M | reach warnings | medium | **differentiator** (s0 §5.6 reach data) |
| 6 | Quality scoring, transparent | curated lists (manual) | M | — | medium | useful; keep transparent (CU-7) |
| 7 | Duplicate / conflict detection | — | L | name-collision safety | low–medium | useful, cheap |
| 8 | Dependency and capability mapping | — | M | core | medium | **differentiator** (`!`-commands, hooks, allowed-tools) |
| 9 | Offline-first | installed skills are local everywhere | L | — | medium | expected baseline |
| 10 | Local privacy, no telemetry | superpowers README has a telemetry section | L | — | medium | **differentiator** (CU-10) |
| 11 | Update diff + rollback | vercel `check` / `update` (diff: not stated) | M | core | medium | **differentiator** |
| 12 | Community contribution + verification | lists accept PRs | M | — | high | later (R3) |
| 13 | Task-based recommendations | — | H | personal data stays local | medium | later; local only (K6) |
| 14 | Open quality and security specification | agentskills.io covers the format only | M | — | unknown | **strategic option** (Q-G8) |
| 15 | Third-party extensibility | plugin marketplaces | H | new attack surface | unknown | defer |

### 20.2 Positioning options

| Option | Strength | Weakness |
|---|---|---|
| Universal skills manager | big market | crowded; `vercel-labs/skills` is strong and backed by a well-known company |
| **Security and trust layer** | unmet in the installers (as read); aligned with REALITY OS's design | narrower audience; must never over-claim |
| GitHub discovery platform | demand | needs hosting for a public catalog (M3, zero-cost limits) |
| Compatibility and quality standard | durable if adopted | adoption is uncertain; standards need partners |

**Recommendation (Q-G7):** "**The trust and lifecycle layer for Agent Skills**", plus the compatibility and reach view.
- REALITY OS *complements* installers: it can inspect a skill before any installer installs it, and it can audit skills already installed by other tools (a read-only "audit existing skills" command).
- This avoids head-on competition with large incumbents.

### 20.3 Defensible differentiators
1. **Skill Trust Report**: one deterministic report per commit-pinned version:
   - provenance;
   - license per file source;
   - capabilities (`!`-commands, hooks, allowed-tools, scripts, network hosts);
   - scan state with coverage;
   - V- quality;
   - cross-agent reach;
   - the "not proof of safety" statement.

   It can be published as an **open specification** (Q-G8), so that others can produce and consume it.
2. **Reach analysis**: "installing here exposes this skill to these 5 agents" (from documented paths).
3. **Reviewed updates**: a diff of capabilities, not only of files.
4. **Fail-closed by design**, offline, zero-cost, no telemetry.

### 20.4 Why a user would choose REALITY OS instead of installing directly from GitHub
Installing directly gives the user **no answer** to these questions before the skill runs inside their agent:
- what can this skill make my agent do?
- which other agents will see it?
- exactly which commit am I trusting?
- what changed since I approved it?

REALITY OS answers them locally, for free, without sending anything anywhere.

---

## 21. Open-Source Community Strategy

| Item | Proposal |
|---|---|
| Positioning line | "Inspect before you install. A local trust layer for Agent Skills." (draft) |
| README | 60-second demo (a GIF of `inspect` on a real public skill); screenshots of the Trust Report; the architecture diagram (§3.2); honest limitations section |
| Quick start | one command after installation; works offline on the bundled examples |
| Demos | Claude Code (native); Claude Desktop (MCP `.mcpb`); Claude.ai / ChatGPT (export ZIP and manual upload), labeled as manual |
| Example skills | the existing `scam-check` + SK batch (CU-9), each passing all 37 rules |
| Contribution | CONTRIBUTING, issue and PR templates, "good first issue" labels, a rule-contribution guide (new A- rules with TP/TN fixtures) |
| Security policy | SECURITY.md with private reporting; never claim "safe" |
| Releases | semantic versioning, changelog, signed tags (when M3 is decided) |
| Roadmap | public, from OPEN-R |
| License | MIT exists (BR-8); rule corpora and specification text under a documentation license (Q-G9) |
| Governance | maintainers' response targets published only when they can be met |

**Never:** bought stars, star exchanges, automated engagement, spam, misleading claims.

---

## 22. GitHub Adoption Roadmap (milestones are goals, not predictions)

| Milestone | Product | Documentation | Quality | Community |
|---|---|---|---|---|
| Initial public release (requires M3) | R1: import + inspect + Trust Report + Claude Code adapter + audit-existing | README, quick start, SECURITY, limits | all tests green on macOS / Linux; reproducible fixtures | issue templates |
| 100 genuine ★ | stable `inspect` on the 20 most-starred public skill repos (read-only audit) | blog-style write-up of findings, factual, with no shaming | false-positive review | respond to every issue |
| 500 ★ | update diff / rollback; export ZIP guides | comparison page (honest) | Windows plan decided | first external rule contributions |
| 1,000 ★ | MCP read-only server (`.mcpb`) | Trust Report specification draft | regression corpus ≥ N cases (N set by the owner) | first third-party integration |
| External contributors | rule contribution flow | contributor guide | CI on PRs | recognition in release notes |
| Third-party integrations | Trust Report as JSON | specification | schema tests | partner outreach (manual) |

---

## 23. Competitive Feature Matrix

Values are **✓ (stated in what was read)** or **— (not stated in what was read; not verified as absent)**.

| Feature | REALITY OS (proposed) | vercel-labs/skills | openskills | Claude Code marketplace | Awesome lists | ChatGPT Skills |
|---|---|---|---|---|---|---|
| Multi-agent install | ✓ (T-A) | ✓ (79 agents) | ✓ | — (Claude Code) | — | — (OpenAI products) |
| GitHub import | ✓ | ✓ | ✓ | ✓ | links only | — (upload) |
| Search | ✓ (local + GitHub) | ✓ (`find`) | — | ✓ (browse) | manual | — |
| Pre-install security inspection | ✓ (static, fail-closed) | — | — | — (admin allow / block lists) | — | ✓ (after upload, vendor scan) |
| Commit pinning | ✓ | — | — | ✓ (`ref` / `sha`) | — | — |
| Update check | ✓ | ✓ (`check`) | — | ✓ | — | — |
| Update diff + rollback | ✓ | — | — | — | — | — |
| Cross-agent reach view | ✓ | — | — | — | — | — |
| Capability map (`!`-cmd, hooks, allowed-tools) | ✓ | — | — | — | — | — |
| License per skill | ✓ | — | — | — | partial | — |
| Offline after import | ✓ | ✓ (files local) | ✓ | ✓ | — | — |
| No telemetry | ✓ (CU-10) | — | — | — | — | — |
| MCP access | ✓ (read-only, stdio) | — | — | — | — | ✓ (remote apps) |

---

## 24. Adoption Metrics and Milestones

| Metric | How measured | Compatible with CU-10 (no telemetry)? |
|---|---|---|
| GitHub stars, forks, watchers | public API | ✓ |
| Release downloads | GitHub release asset `download_count` (public), if releases are on GitHub (M3) | ✓ |
| Successful installations | **not measurable** without telemetry. Proxy: CI install tests on 3 OSes; opt-in, user-submitted reports | ✓ proxy only |
| Active / returning users | **not measurable** (C-6). Opt-in survey only. | ✓ opt-in only |
| Supported agents | count of agents with passing L1 / L2 CI tests | ✓ |
| Validated skills | skills with a complete Trust Report and all 37 rules passing | ✓ |
| Update reliability | CI: update + rollback on fixture repos (pass rate) | ✓ |
| External contributors | GitHub contributors API | ✓ |
| Community integrations | listed integrations using the Trust Report | ✓ |
| Issue resolution time | issues API (median time to close) | ✓ |

**No target is claimed as achieved.** All numbers are measured from public sources when reported.

---

## 25. Risks of Competing with Established Ecosystems

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Incumbent installers add inspection | medium | high | differentiate on transparency (open report), offline, reach, diff; interoperate rather than compete |
| Vendors make their own scans the default | high | medium | position REALITY OS as **pre-upload, local, transparent**, complementary to vendor scans |
| Agents change their skill paths or formats | high | medium | adapter tests + dated documentation checks (S0b pattern) |
| Over-claiming security | medium | **very high** (trust) | mandatory wording; no "safe" badges |
| Install friction (Python vs `npx`) | medium | medium | one-line install documentation; no runtime dependencies (stdlib) |
| Maintainer capacity | high | high | narrow R1 scope; contributor-friendly rule format |
| Remote-MCP pressure (ChatGPT / Claude.ai) | medium | medium | keep it OPEN; manual export works today |
| License or legal issues from republishing | low–medium | high | never republish content without permission (GN-F) |
| Zero-cost limits (rate limits) | high | medium | budgets, caching, optional token |

---

## Final Strategic Question

**"What would make a developer choose REALITY OS over the existing popular GitHub Skills repositories and AI agent plugin ecosystems?"**

**Answer.** Not more skills, and not another installer. The incumbents already lead there:
- obra/superpowers 326,917★;
- anthropics/skills 200,719★;
- vercel-labs/skills 40,949★ with 79 agents.

A developer would choose REALITY OS **when they need to trust what they install**. It is the place where, *before* a skill reaches any agent, they can see:
1. the exact commit they are trusting, and every file's hash;
2. what the skill can make their agent do: `` !`command` `` lines that Claude Code runs before the model sees them, `hooks`, `allowed-tools`, scripts and network hosts [DOC];
3. which agents will actually load it from the chosen path (for example `.agents/skills/` reaches four agents [DOC-0b]);
4. what changed in an update, as a capability diff, with a one-command rollback;
5. its license, per skill.

All of this runs **locally, offline after import, free, and without telemetry**, and it works **alongside** existing installers and marketplaces (it can audit what they installed).

**Why this is credible, and its limits:**
- **Evidence for the gap:** what was read of the installers states no such inspection (deeper docs not reviewed), and vendor scans are post-upload, plan-limited and opaque [DOC].
- **Evidence for the design:** it reuses work already designed in this project (INV, OPEN-T, SEC-SCAN, EXEC, reach data).
- **Limits stated openly:** static inspection is not proof of safety (§5.4); ChatGPT and Claude.ai need manual upload (§7); the adoption figures are goals, not forecasts (§22).

---

## Sources (primary, read 2026-11-26 unless marked)

- Claude Code skills: https://code.claude.com/docs/en/skills.md
- Claude Code plugins and marketplaces: https://code.claude.com/docs/en/plugins, https://code.claude.com/docs/en/plugin-marketplaces.md, https://code.claude.com/docs/en/discover-plugins
- Using skills in Claude (claude.ai, plans, ZIP upload, Claude Code sync): https://support.claude.com/en/articles/12512180-using-skills-in-claude
- Local MCP servers on Claude Desktop: https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop
- Desktop extensions / custom connectors: https://claude.com/docs/connectors/custom/desktop-extensions ; https://www.anthropic.com/engineering/desktop-extensions (search result; not read in full)
- Skills in ChatGPT: https://help.openai.com/en/articles/20001066-skills-in-chatgpt
- ChatGPT apps and full MCP connectors: https://help.openai.com/en/articles/12584461-developer-mode-apps-and-full-mcp-connectors-in-chatgpt
- OpenAI plugins (Apps SDK) connection: https://developers.openai.com/plugins/deploy/connect-chatgpt.md, https://developers.openai.com/plugins/quickstart.md
- GitHub REST rate limits: https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api
- GitHub Git trees: https://docs.github.com/en/rest/git/trees
- Agent Skills specification: https://agentskills.io/specification
- MCP security best practices and transports (2025-11-25): https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices, https://modelcontextprotocol.io/specification/2025-11-25/basic/transports
- Agent skill paths and cross-agent reach: `docs/architecture/s0-baseline.md` §5 (read 2026-11-23)
- Repository metrics and READMEs: GitHub REST API, 2026-11-26 08:34 UTC (17 repositories listed in §19.2)

