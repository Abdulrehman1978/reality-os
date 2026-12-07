"""REALITY OS Skills Intelligence Network — command line.

    python3 -m intel discover --query "topic:agent-skills" --max-repos 5
    python3 -m intel graph
    python3 -m intel compose "I want to start a small bakery business"
    python3 -m intel directory
    python3 -m intel approve "<skill id>" --reviewer "Name" --note "why it is safe"
    python3 -m intel run --query "topic:agent-skills" --max-repos 5   # discover+graph+directory
    python3 -m intel inspect https://github.com/OWNER/REPO/tree/main/skills/NAME [--json]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import analyze as analysis
from . import compose as composer
from . import directory, graph, store
from . import inspect as inspector
from .github import DiscoveryError, GitHubClient, RateLimited

ROOT = Path(__file__).resolve().parent.parent


def cmd_discover(args, client=None) -> int:
    client = client or GitHubClient()
    index = store.load(args.index)
    counts = {"new": 0, "changed": 0, "unchanged": 0}
    try:
        raws = client.discover(args.query, max_repos=args.max_repos, max_skills=args.max_skills)
    except RateLimited as exc:
        print(f"stopped: {exc}", file=sys.stderr)
        return 2
    for raw in raws:
        counts[store.upsert(index, analysis.analyze(raw))] += 1
    store.save(index, args.index)
    risks = {}
    for r in index["skills"].values():
        risks[r["security"]["risk"]] = risks.get(r["security"]["risk"], 0) + 1
    print(f"discovered {len(raws)} skill(s) with {client.api_calls} API call(s): {counts}")
    print(f"index now holds {len(index['skills'])} skill(s); risk levels: {risks}")
    return 0


def cmd_graph(args) -> int:
    edges = graph.build_edges(store.load(args.index))
    args.graph.parent.mkdir(parents=True, exist_ok=True)
    args.graph.write_text(json.dumps({"edges": edges}, indent=1) + "\n", encoding="utf-8")
    kinds = {}
    for e in edges:
        kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
    print(f"{len(edges)} edge(s): {kinds}")
    return 0


def cmd_compose(args) -> int:
    index = store.load(args.index)
    edges = json.loads(args.graph.read_text())["edges"] if args.graph.is_file() else graph.build_edges(index)
    result = composer.compose(args.request, index, edges)
    path = composer.save_composite(result, args.composites)
    print(f"composite: {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}")
    for s in result["steps"]:
        print(f"  {s['order']}. {s['name']} ({s['repo'] if 'repo' in s else s['url']})\n     why: {s['why']}")
    if not result["steps"]:
        print("  no eligible skills matched this request")
    if result["gaps"]:
        print(f"  not covered: {', '.join(result['gaps'])}")
    return 0


def cmd_directory(args) -> int:
    args.site.parent.mkdir(parents=True, exist_ok=True)
    args.site.write_text(directory.render(store.load(args.index)), encoding="utf-8")
    print(f"directory: {args.site}")
    return 0


def cmd_approve(args) -> int:
    index = store.load(args.index)
    try:
        store.approve(index, args.skill_id, args.reviewer, args.note)
    except (KeyError, PermissionError, ValueError) as exc:
        print(f"not approved: {exc}", file=sys.stderr)
        return 1
    store.save(index, args.index)
    print(f"approved {args.skill_id} by {args.reviewer}")
    return 0


def cmd_inspect(args, client=None) -> int:
    """Trust Report for one skill. Exit: 0 no known issues, 1 needs review, 2 blocked, 3 error."""
    try:
        report = inspector.inspect(args.target, client=client)
    except (inspector.InspectError, DiscoveryError, RateLimited) as exc:
        print(f"inspect failed: {exc}", file=sys.stderr)
        return 3
    if args.json:
        print(json.dumps(report, indent=1, ensure_ascii=False))
    else:
        print(inspector.render_text(report), end="")
    return inspector.EXIT_CODES[report["verdict"]]


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="python3 -m intel", description=__doc__.splitlines()[0])
    ap.add_argument("--index", type=Path, default=ROOT / "index" / "skills.json")
    ap.add_argument("--graph", type=Path, default=ROOT / "index" / "graph.json")
    ap.add_argument("--composites", type=Path, default=ROOT / "composites")
    ap.add_argument("--site", type=Path, default=ROOT / "site" / "directory.html")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("discover", "run"):
        p = sub.add_parser(name)
        p.add_argument("--query", default="topic:agent-skills")
        p.add_argument("--max-repos", type=int, default=5)
        p.add_argument("--max-skills", type=int, default=50, help="per repository")
    sub.add_parser("graph")
    sub.add_parser("directory")
    p = sub.add_parser("compose")
    p.add_argument("request")
    p = sub.add_parser("approve")
    p.add_argument("skill_id")
    p.add_argument("--reviewer", required=True)
    p.add_argument("--note", default="")
    p = sub.add_parser("inspect", help="Trust Report for one skill, before you install it")
    p.add_argument("target", help="GitHub link to a skill folder or SKILL.md, or OWNER/REPO")
    p.add_argument("--json", action="store_true", help="print the report as JSON")
    return ap


def main(argv=None, client=None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd == "discover":
        return cmd_discover(args, client)
    if args.cmd == "inspect":
        return cmd_inspect(args, client)
    if args.cmd == "run":
        rc = cmd_discover(args, client)
        return rc or cmd_graph(args) or cmd_directory(args)
    return {"graph": cmd_graph, "compose": cmd_compose, "directory": cmd_directory,
            "approve": cmd_approve}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
