# Original Requirements — Index

This folder holds the **original requirement texts** that the project owner gave during the development session of 2026-11-22/23. They are stored **verbatim**: no rewording, no summarizing, no reconstruction.

## Files

| # | File | Title in the original text | Complete? | Characters | Lines | SHA-256 |
|---|---|---|---|---|---|---|
| 1 | [01-project-reality-os.txt](01-project-reality-os.txt) | PROJECT: REALITY OS (sections 1–12) | **Complete** | 7,407 | 221 | `3ebc52678fb7d3bd86e54bd644bbc8a57723f01a635647ea2ae0c8cf4b5bdcae` |
| 2 | [02-global-skills-intelligence-network.txt](02-global-skills-intelligence-network.txt) | CRITICAL FEATURE: GLOBAL SKILLS INTELLIGENCE NETWORK (A–H) | **Complete** | 2,911 | 77 | `e9783fda989e3f6b471bf595fb3cb84de0d571e1864f2d81d982b3f8590cca19` |
| 3 | [03-master-prompt-v2.txt](03-master-prompt-v2.txt) | REALITY OS — THE GLOBAL INTELLIGENCE & SELF-EVOLVING SKILLS ECOSYSTEM — MASTER ARCHITECTURE AND DEVELOPMENT DIRECTIVE (PART 1–18) | **Complete** | 19,418 | 612 | `b83906b36ad55c592c05788c25402e0cac1861685d11f439f3ea0caa0841042c` |
| 4 | [04-zero-cost-requirement.txt](04-zero-cost-requirement.txt) | IMPORTANT: ZERO-COST PROJECT REQUIREMENT | **Complete** | 1,775 | 50 | `49d1273e3b84acf08ac94a24c66be510548b11a8b71e96c678975a4063681d1e` |
| 5 | [05-autonomous-personal-evolution-engine.txt](05-autonomous-personal-evolution-engine.txt) | MAJOR ARCHITECTURAL REQUIREMENT — AUTONOMOUS PERSONAL EVOLUTION ENGINE (APE 1–12) | **Complete** | 6,869 | 188 | `89c31aeff4449e80f312d6403431cf110b91ca6fac63f316eb22bd29d79748f6` |
| 6 | [06-personal-cognitive-intelligence-engine.txt](06-personal-cognitive-intelligence-engine.txt) | CRITICAL EXTENSION — PERSONAL COGNITIVE INTELLIGENCE ENGINE (PCI 1–8) | **Complete** | 5,539 | 134 | `9efe413c4a4d6ef3134b8f99359d7b6965cbc89ca9a8d73be12b28c154871f27` |

**Missing or partial texts: none.** All six were found in full and extracted.

## Source and method

- **Source:** the local transcript file of the development session (Claude Code session `18810b10-0877-4a6e-8380-a74d541a3116`, stored as a JSONL file under `~/.claude/projects/` on the owner's Mac). Each text is the full content of one owner message.

  | # | Transcript line (0-based) | JSON field |
  |---|---|---|
  | 1 | 4 | `message.content[1].text` |
  | 2 | 632 | `attachment.prompt` (sent while work was in progress) |
  | 3 | 1428 | `message.content` |
  | 4 | 1754 | `message.content` |
  | 5 | 2493 | `message.content` |
  | 6 | 2508 | `message.content` |

- **Method:** extracted byte-for-byte by a script. It did not retype anything. The only bytes removed are the wrapper the app added around pasted text:
  - the opening `<pasted_content id="…">` line;
  - the closing `</pasted_content id="…">` line;
  - the surrounding whitespace outside the wrapper (2 leading newlines and 1 trailing newline in every message).

  The script checked that each message contained exactly one wrapper and nothing else outside it, wrote each file in exclusive-create mode (no overwrite), and re-read it to confirm the bytes match.
- **Completeness checks:** each file contains its final section and closing sentence:
  - text 1 ends with section "12. Your First Assignment";
  - text 2 has all 8 sections A–H;
  - text 3 has all 18 "PART" headings;
  - text 5 includes "12. REQUIRED TESTS";
  - text 6 includes "8. FINAL REQUIREMENT".
- **Encoding:** UTF-8, as stored in the transcript.
- **Format:** plain text (`.txt`), so that no Markdown rendering changes how the original reads.

## Scope notes

- These files record **what was required**. They are not the architecture plan, and they do not record decisions.
  - Decisions: [../architecture/FINAL-ARCHITECTURAL-DECISIONS.md](../architecture/FINAL-ARCHITECTURAL-DECISIONS.md).
  - Plan: [../architecture/v2-review-and-plan.md](../architecture/v2-review-and-plan.md).
- Later owner instructions that refined these requirements (e.g. clarifications C1–C4, the K1–K7 decisions, the Python 3.10 choice, the Antigravity decision) are recorded in the architecture documents, not here.
- Not part of this folder: the owner's shorter conversational instructions (approvals, stage requests, migration instructions).
