# Architecture Decision Records

Each record: context, decision, consequences. New decisions are appended; superseded ones are marked, never deleted.

## ADR-0001 — Build on the open Agent Skills spec only (2026-11-23, accepted)

**Context.** Claude Code, Codex, Cursor, Copilot, Gemini CLI and others load `SKILL.md` skills. Some vendors add their own optional files or fields (e.g. Codex's `agents/openai.yaml`).
**Decision.** Skills use only the fields defined at agentskills.io (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`). REALITY OS data (`category`, `version`, `risk`, `framework`) lives inside `metadata`, which the spec allows as a free string map. The validator rejects any other top-level field.
**Consequences.** Every skill is portable. Vendor-specific extras, if ever needed, go in optional side files and never replace the spec fields.

## ADR-0002 — Copy the protocol into every skill (2026-11-23, accepted)

**Context.** Users often install one skill, not the whole repo. A link to `../../framework/` would break, and the spec advises keeping references inside the skill.
**Decision.** `framework/reality-protocol.md` is the single source. `tools/sync_framework.py` copies it to `skills/*/references/reality-protocol.md`. CI fails if any copy differs.
**Consequences.** There is a small amount of duplicated text, but every skill is self-contained, and drift is impossible to merge.

## ADR-0003 — Standard-library Python tooling (2026-11-23, accepted)

**Context.** The quality tools must be easy for anyone to run and cheap to trust.
**Decision.** All tools and skill scripts use the Python 3.10+ standard library only. The validator blocks non-stdlib imports in skill scripts (`SE005`). *(Amended 2026-11-23: the minimum was raised from 3.9 to 3.10, because `sys.stdlib_module_names`, which SE005 depends on, exists only from 3.10, and 3.9 could not be verified locally.)*
**Consequences.** There is nothing to install and no supply chain to audit. Some features, such as a full YAML parser, must be kept simple (see ADR-0004).

## ADR-0004 — Strict frontmatter subset (2026-11-23, accepted)

**Context.** The standard library has no YAML parser. Full YAML has surprising features (anchors, multi-line folding, type coercion).
**Decision.** Frontmatter is limited to single-line `key: value` scalars and a one-level `metadata` mapping, parsed by `tools/frontmatter.py`. Anything else is rejected with a line number.
**Consequences.** Contributors cannot use multi-line descriptions. In return, files are simple to review and parse identically in every agent.

## ADR-0005 — Gates are deterministic; judgment is reviewed by humans (2026-11-23, accepted)

**Context.** Usefulness and accuracy cannot be measured reliably by a regex.
**Decision.** CI enforces only what can be checked deterministically (structure, links, evals format, security patterns). The six-axis rubric is scored by reviewers in the PR template. Behavioral evals run by hand until the Phase 5 runner exists. No document may claim behavioral results that were not actually run.
**Consequences.** Passing CI is necessary but not sufficient. This is honest about what automation proves.

## ADR-0006 — Intelligence network as independent modules (2026-11-23, accepted)

**Context.** The network must discover, analyze, index, graph, compose and publish third-party skills. Each source and step will change at a different speed.
**Decision.** One Python package, `intel/`, with one module per service (`github`, `analyze`, `store`, `graph`, `compose`, `directory`). Modules exchange plain dicts and dataclasses, and none imports another service's internals. The HTTP layer is injected, so tests run offline. See [architecture](../intel/architecture.md).
**Consequences.** A new source (e.g. a registry) is a new discovery module that returns the same `RawSkill` shape. The modules can become separate processes later without changing their contracts.

## ADR-0007 — Third-party skills are untrusted and never executed (2026-11-23, accepted)

**Context.** Imported skills can contain prompt injection or malicious scripts. Agents load skill text straight into their context.
**Decision.** All analysis is static. No imported script is ever run, imported or evaluated, and a test enforces this. Skills with injection, hidden characters, secrets or pipe-to-shell are `blocked`. Risky skills need a recorded human approval before the composer may use them.
**Consequences.** Some behavior cannot be verified automatically. Sandboxed execution is planned, but until it exists the system runs nothing, which is the safe default.

## ADR-0008 — Store metadata, not content; license decides what is shown (2026-11-23, accepted)

**Context.** Redistributing third-party skills depends on their licenses. Many repositories have no license, which means all rights are reserved.
**Decision.** The index stores metadata, derived analysis and a content hash, never full skill text. The description is shown only for known open-source licenses. Unlicensed or unclear sources get metadata and a source link only.
**Consequences.** The directory is safe to publish. Users always go to the original source to get a skill, so authorship stays visible.

## ADR-0009 — JSON index file for the prototype (2026-11-23, accepted)

**Context.** The prototype will index hundreds to a few thousand skills.
**Decision.** Use a single sorted JSON file (`index/skills.json`), not a database. It is diffable in Git, needs no server, and the static directory reads it directly.
**Consequences.** Move to SQLite (stdlib) above ~10,000 skills or when concurrent writers appear. The store module hides this choice from the other modules.

## ADR-0010 — Composites reference skills, never merge them (2026-11-23, accepted)

**Context.** Users need multi-skill workflows, but merging third-party files would break attribution and licenses.
**Decision.** A composite is a separate versioned JSON document (`composites/<id>/<version>.json`). It lists the selected skills by source URL and version hash, the reason for each choice, the execution order, and the gaps it could not fill. A changed selection creates a new version; old versions are kept.
**Consequences.** Composites are reproducible and auditable. Running one means installing each original skill from its source.
