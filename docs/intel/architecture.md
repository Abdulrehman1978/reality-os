# Global Skills Intelligence Network — Architecture

Status: **prototype (stage I-1)**. GitHub is the only discovery source. Everything below that is marked *planned* does not exist yet.

## Goal

REALITY OS discovers third-party Agent Skills, analyzes them without trusting them, maps how they relate, and composes them into workflows. It **never copies or merges third-party files** and **never executes third-party scripts**.

## Services

Each service is a separate module with plain-data inputs and outputs, so each can be tested and replaced on its own.

```
 ┌───────────┐  RawSkill   ┌───────────┐  SkillRecord  ┌─────────┐
 │ discovery │────────────►│ analysis  │──────────────►│  index  │ index/skills.json
 │ (github)  │             │ +security │               │ (store) │ (+ version history)
 └───────────┘             │ +license  │               └────┬────┘
   official API,           └───────────┘                    │
   rate-limited,           static only, never runs     ┌────┴─────┐
   read-only               code                        ▼          ▼
                                                  ┌───────┐  ┌───────────┐
                                                  │ graph │  │ directory │ site/directory.html
                                                  └───┬───┘  └───────────┘
                                                      ▼
                                                 ┌──────────┐
                                                 │ composer │ composites/<id>/<version>.json
                                                 └──────────┘
```

| Module | Responsibility | Input → Output |
|---|---|---|
| `intel/github.py` | Find repos, list `SKILL.md` files, fetch text | query → `RawSkill` list |
| `intel/analyze.py` | Capabilities, category, spec compatibility, quality, dependencies, maintenance, security, license policy | `RawSkill` → `SkillRecord` |
| `intel/store.py` | Persist records, keep version history, apply redistribution policy | records ↔ `index/skills.json` |
| `intel/graph.py` | Edges: duplicate, complementary, depends, workflow, conflict | records → edges |
| `intel/compose.py` | Choose and order skills for a request; versioned composites | request + records + edges → composite |
| `intel/directory.py` | Static, searchable HTML directory | index → `site/directory.html` |
| `intel/__main__.py` | CLI wiring | `python3 -m intel …` |

## Trust model

1. Every imported skill starts as `trust: untrusted`.
2. Analysis is **static**: text and code are read as data. No imported file is run, imported, sourced or evaluated. Tests enforce this by failing if any subprocess or `exec` is attempted during a pipeline run.
3. Security findings set `risk` to `low | medium | high | blocked`.
   - `blocked`: prompt injection, hidden unicode, secrets, or pipe-to-shell. The composer never selects it.
   - `high`: risky script patterns, network calls in scripts, broad tool permissions. The composer selects it only after a human records approval (`trust: approved` with reviewer name and date).
4. Isolated execution is **planned**. Until a sandbox exists, REALITY OS runs no third-party script at all, which is stricter than isolation.

## License policy (attribution and redistribution)

| Class | Licenses (SPDX) | What the index stores |
|---|---|---|
| permissive | MIT, Apache-2.0, BSD-2/3-Clause, ISC, CC0-1.0, Unlicense, 0BSD, Zlib | metadata + description + capability terms |
| copyleft | GPL-*, AGPL-*, LGPL-*, MPL-2.0, EPL-*, CC-BY-SA-* | metadata + description + capability terms; flagged "conditions apply" |
| unknown | no license, `NOASSERTION`, other | **metadata and source link only**: no description, no content |

- The index never stores full skill text from any source. It keeps a content hash for change detection.
- The skill's own `license` field is compared with the repository license. A mismatch is flagged for human review.
- Every record keeps: repository, author (owner), source URL, license, version (blob SHA + `metadata.version` if present), repository last push date, and when it was indexed.

## Index schema (`index/skills.json`)

```json
{
  "schema": 1,
  "generated_at": "2026-11-23T12:00:00Z",
  "skills": {
    "github:owner/repo:path/to/skill": {
      "name": "skill-name", "source": "github", "repo": "owner/repo", "author": "owner",
      "path": "path/to/skill", "url": "https://github.com/owner/repo/tree/main/path/to/skill",
      "license": "MIT", "license_class": "permissive", "license_note": "",
      "description": "… or null when license_class is unknown",
      "version": {"blob_sha": "…", "declared": "1.0.0"},
      "repo_pushed_at": "2026-10-01T00:00:00Z", "archived": false, "stars": 10,
      "category": "research", "stage": "investigate", "terms": ["…"],
      "spec": {"compliant": true, "issues": []},
      "quality": {"score": 72, "signals": {"…": true}},
      "maintenance": "active | stale | abandoned | archived",
      "dependencies": {"python": ["requests"], "files": ["requirements.txt"], "skills": []},
      "security": {"risk": "low", "findings": [{"code": "SE002", "file": "SKILL.md", "message": "…"}]},
      "trust": "untrusted", "requires_approval": false,
      "history": [{"blob_sha": "…", "seen_at": "…"}]
    }
  }
}
```

## Honest limits of the prototype

- Categories, stages, quality scores and conflict detection are **keyword heuristics**. They are labeled as indicators, not reviews.
- Discovery uses GitHub repository search by topic. Skills in repos without those topics are missed. Code search needs a token and is *planned*.
- Other registries (skills.sh, ClawHub, …) are *planned*. They will be added only through official APIs and their terms.
