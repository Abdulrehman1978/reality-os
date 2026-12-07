# Security Policy

## Reporting a vulnerability

Please **do not** report security problems in public issues, discussions or pull requests.

Use GitHub's private reporting: open the repository's **Security** tab and choose **Report a vulnerability**. Please include:
- what is affected (file, command, version or commit);
- steps to reproduce;
- the impact you expect.

We aim to acknowledge reports as soon as we can. The project is maintained by a small team, so please allow reasonable time for a fix before any public disclosure.

## Scope

In scope:
- REALITY OS code (`tools/`, `intel/`, tests and CI);
- the skills published in this repository;
- any way the analysis of a third-party skill could **execute** its content, leak data, or reach the network outside the documented hosts.

Out of scope:
- third-party skills found by discovery (please report those to their authors);
- issues in AI agents themselves.

## Important limitation

REALITY OS inspects skills **statically**. A clean inspection is **not proof that a skill is safe**. Always review a skill before you install it.
