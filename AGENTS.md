# Repository entry map

REALITY OS is an open-source collection of Agent Skills for real-life tasks.
Its tools inspect skills without executing their code.

| Task | Read first |
| --- | --- |
| Inspect or install code | [intel/](intel/) |
| Validator | [tools/](tools/) |
| Skills | [skills/](skills/) and [templates/skill/](templates/skill/) |
| Current plan | [docs/DESIGN-v0.2.md](docs/DESIGN-v0.2.md) and [ROADMAP.md](ROADMAP.md) |
| Decisions | [docs/adr/decisions.md](docs/adr/decisions.md) |

Run the tests with `python3 -m unittest discover -s tests -v`.
Run the validator with `python3 tools/validate.py`.
