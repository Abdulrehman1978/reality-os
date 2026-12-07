# Export a skill for Claude.ai or ChatGPT

`export` packs one **inspected** skill into a ZIP that you upload yourself. REALITY OS never uploads anything and has no access to your Claude or ChatGPT account.

```bash
python3 -m intel export https://github.com/OWNER/REPO/tree/main/skills/NAME --out ~/Downloads
```

You get two files:
- `NAME-<commit>.zip`: one top folder named exactly like the skill's `name`, holding the exact files that were inspected, and nothing else.
- `NAME-<commit>.trust-report.json`: the Trust Report for that exact commit. Keep it as a record.

## Export rules

| Situation | Result |
|---|---|
| Verdict `BLOCKED` | never exported (exit 2) |
| Verdict `NEEDS_REVIEW` | exported only with `--accept-review`, after you read the report (exit 1 without it) |
| Any file could not be scanned (for example an image) | not exported (exit 3). Those files were not inspected, and leaving them out would change the skill. |
| Skill does not follow the Agent Skills format | not exported (exit 3) |
| The output file already exists | not overwritten (exit 3) |

The ZIP is byte-identical every time for the same commit, and no file in it is marked executable.

> **Static inspection only. Not proof of safety.** Read the skill before you upload it.

## Upload to Claude.ai (manual)

Steps from Anthropic's help article [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude), checked 2026-11-26:

1. Make sure code execution is on (Settings > Capabilities; on Team and Enterprise plans an owner controls it).
2. Open **Customize > Skills**, click **+**, then **Upload a skill**.
3. Choose the ZIP.

Notes from that article:
- Skills are listed for Free, Pro, Max, Ultra, Team and Enterprise plans. Another Anthropic page did not list Free, so check your plan.
- The folder name must match the skill name. `export` guarantees this.
- Uploaded skills are private to your account until you share them (Team and Enterprise).

## Upload to ChatGPT (manual)

From OpenAI's help article [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), checked 2026-11-26:

- Skills are available to eligible **Business, Enterprise, Healthcare and Edu** users. Free, Plus and Pro were not listed.
- Use **Upload from your computer** in Skills.
- ChatGPT scans uploaded skills. A skill can be marked "Needs Review" or "Blocked" by ChatGPT, independently of REALITY OS.

**Not verified:** the article does not state the accepted upload format. The ZIP layout follows the Agent Skills standard that OpenAI says it supports, but we have not confirmed that ChatGPT accepts this ZIP as is. Please report what you find in an issue.

## What export does not do

- It does not install anything on your computer. `install` is a separate command (planned, #6).
- It does not make a local skill appear in Claude.ai or ChatGPT automatically. No official way to do that was found.
