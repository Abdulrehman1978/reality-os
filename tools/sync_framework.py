#!/usr/bin/env python3
"""Copy framework/reality-protocol.md into every skill's references/ folder.

Each skill carries its own copy so it works when installed alone (ADR-0002).
    python3 tools/sync_framework.py          # write copies
    python3 tools/sync_framework.py --check  # exit 1 if any copy is missing or stale
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--check", action="store_true", help="only report; do not write")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    source = root / "framework" / "reality-protocol.md"
    if not source.is_file():
        print(f"error: {source} not found", file=sys.stderr)
        return 1
    content = source.read_bytes()
    skills = root / "skills"
    stale = []
    for skill in sorted(p for p in skills.iterdir() if p.is_dir()) if skills.is_dir() else []:
        target = skill / "references" / "reality-protocol.md"
        if target.is_file() and target.read_bytes() == content:
            continue
        stale.append(skill.name)
        if not args.check:
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(content)
    if args.check:
        for name in stale:
            print(f"stale or missing: skills/{name}/references/reality-protocol.md")
        return 1 if stale else 0
    print(f"updated {len(stale)} skill(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
