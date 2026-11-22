---
name: your-skill-name
description: One or two sentences on what the skill does. Use when <the concrete situations and keywords that should trigger it>.
license: MIT
metadata:
  category: everyday
  version: 0.1.0
  risk: low
  framework: "1.0"
---

<!--
How to use this template:
1. Copy templates/skill/ to skills/<your-skill-name>/ (name: lowercase, digits, single hyphens).
2. Run: python3 tools/sync_framework.py   (adds references/reality-protocol.md)
3. Write evals/evals.json (at least 5 cases, at least one adversarial or safety case).
4. Run: python3 tools/validate.py skills/<your-skill-name>
category: learning | career | personal-finance | business | software | everyday | consumer |
          research | travel | sustainability | productivity | communication |
          digital-literacy | accessibility | community
risk: high for money, health, safety, law, immigration or livelihoods.
Delete this comment before submitting.
-->

# Skill Title

One paragraph: the problem this solves and for whom. Follow the [Reality Verification Protocol](references/reality-protocol.md).

## When to use

- Concrete trigger situations.
- When NOT to use it, and what to do instead.

## 1. Understand

The minimum questions needed, and why each one changes the answer.

## 2. Investigate

Which sources to check, in priority order (primary sources first). What to do with and without tools.

## 3. Reason

How to weigh the evidence. The decision rules. What would change the conclusion.

## 4. Plan

The ordered steps the user will take.

## 5. Execute

What the agent may do itself with tools, and what always needs the user's explicit confirmation.

## 6. Verify

How the user and agent confirm the outcome actually happened.

## Output format

A fixed shape for the answer, with evidence labels.

## Edge cases

The situations that commonly go wrong, and how to handle each.

## Failure handling

Missing tools, missing data, conflicting sources, uncooperative inputs.

## Safety boundaries

What the skill refuses or escalates to a qualified human.

## Examples

At least one realistic input and an abridged output.
