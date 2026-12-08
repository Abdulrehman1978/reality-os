"""REALITY OS Skills Intelligence Network — command line.

    python3 -m intel discover --query "topic:agent-skills" --max-repos 5
    python3 -m intel graph
    python3 -m intel compose "I want to start a small bakery business"
    python3 -m intel directory
    python3 -m intel approve "<skill id>" --reviewer "Name" --note "why it is safe"
    python3 -m intel run --query "topic:agent-skills" --max-repos 5   # discover+graph+directory
    python3 -m intel inspect https://github.com/OWNER/REPO/tree/main/skills/NAME [--json]
    python3 -m intel export  https://github.com/OWNER/REPO/tree/main/skills/NAME [--out DIR]
    python3 -m intel install https://github.com/OWNER/REPO/tree/main/skills/NAME --scope user
    python3 -m intel update NAME        # newer upstream version, shown as a diff, after confirmation
    python3 -m intel rollback NAME      # previous version, only if the files are unchanged
    python3 -m intel uninstall NAME     # only skills REALITY OS installed, only if unchanged
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import analyze as analysis
from . import compose as composer
from . import directory, graph, store
from . import export as exporter
from . import install as installer
from . import manage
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


def cmd_export(args, client=None) -> int:
    """ZIP for manual upload. Exit: 0 exported, 1 needs --accept-review, 2 blocked, 3 refused/error."""
    try:
        result = exporter.export(args.target, args.out, client=client, accept_review=args.accept_review)
    except exporter.ExportRefused as exc:
        print(f"not exported: {exc}", file=sys.stderr)
        return exc.code
    except (inspector.InspectError, DiscoveryError, RateLimited) as exc:
        print(f"export failed: {exc}", file=sys.stderr)
        return 3
    print(f"exported {result['name']} ({result['files']} files, verdict {result['verdict']})")
    print(f"  zip:    {result['zip']}")
    print(f"  report: {result['report']}")
    print("Upload it yourself (see docs/EXPORT.md). Static inspection only. Not proof of safety.")
    return 0


def _print_install_summary(s: dict) -> None:
    caps = s["capabilities"]
    origin = f"commit {s['commit'][:12]}" if s["commit"] else "local folder"
    print(f"About to install {s['name']} ({origin}, verdict {s['verdict']})")
    print(f"  into:   {s['destination']}")
    print(f"  {s['files']} files, copied (not linked). Nothing will be executed by REALITY OS.")
    print(f"  This folder is also read by: {', '.join(s['reach'])}")
    if caps["scripts"]:
        print(f"  It contains {len(caps['scripts'])} script(s); an agent may run them with its own permissions.")
    if caps["load_time_commands"]:
        print(f"  It runs {len(caps['load_time_commands'])} shell command(s) when it loads.")
    if caps["hooks"]:
        print("  It declares hooks (commands that run on agent events).")
    if caps["allowed_tools"]:
        print(f"  It asks for tool permissions: {caps['allowed_tools']}")
    print(f"  {s['note']}")


def cmd_install(args, client=None, ask=input) -> int:
    """Install one inspected skill. Exit: 0 installed, 1 needs --accept-review, 2 blocked, 3 refused/error."""
    def confirm(summary):
        _print_install_summary(summary)
        if args.confirm is not None:
            return args.confirm
        if not sys.stdin.isatty():
            print("no terminal to confirm in; pass --confirm NAME", file=sys.stderr)
            return ""
        return ask(f"Type the skill name ({summary['name']}) to install it: ")

    try:
        result = installer.install(args.target, scope=args.scope, client=client,
                                   project_dir=args.project_dir, accept_review=args.accept_review,
                                   confirm=confirm, approve_tools=args.approve_tools,
                                   agent=args.agent)
    except exporter.ExportRefused as exc:
        print(f"not installed: {exc}", file=sys.stderr)
        return exc.code
    except (inspector.InspectError, DiscoveryError, RateLimited, OSError) as exc:
        print(f"install failed: {exc}", file=sys.stderr)
        return 3
    print(f"installed {result['name']} at {result['installed']}")
    print(f"  recorded in {result['record']}; backup at {result['backup']}")
    return 0


def _ask(args, ask, prompt_name, verb):
    if args.confirm is not None:
        return args.confirm
    if not sys.stdin.isatty():
        print("no terminal to confirm in; pass --confirm NAME", file=sys.stderr)
        return ""
    return ask(f"Type the skill name ({prompt_name}) to {verb} it: ")


def cmd_uninstall(args, ask=input) -> int:
    """Remove a skill REALITY OS installed. Exit: 0 removed, 3 refused/error."""
    def confirm(s):
        if s["exists"]:
            print(f"About to remove {s['name']} (version {s['version']}, {s['files']} files)")
            print(f"  from:   {s['path']}")
        else:
            print(f"{s['path']} is already gone; this removes {s['name']} from the install record")
        print("  Its backup is kept in the REALITY OS state folder.")
        return _ask(args, ask, s["name"], "remove")

    try:
        result = manage.uninstall(args.name, path=args.path, confirm=confirm)
    except exporter.ExportRefused as exc:
        print(f"not removed: {exc}", file=sys.stderr)
        return exc.code
    except OSError as exc:
        print(f"uninstall failed: {exc}", file=sys.stderr)
        return 3
    print(f"removed {result['name']}" + (f" from {result['path']}" if result["removed"] else " from the record"))
    return 0


def cmd_rollback(args, ask=input) -> int:
    """Restore the previous version. Exit: 0 restored, 1 needs --accept-review, 2 blocked, 3 refused/error."""
    def confirm(s):
        print(f"About to roll back {s['name']} from version {s['from']} to {s['to']} "
              f"(verdict {s['verdict']}, {s['files']} files)")
        print(f"  in:     {s['path']}")
        caps = s["capabilities"]
        if caps["scripts"]:
            print(f"  It contains {len(caps['scripts'])} script(s); an agent may run them with its own permissions.")
        if caps["allowed_tools"]:
            print(f"  It asks for tool permissions: {caps['allowed_tools']}")
        return _ask(args, ask, s["name"], "roll back")

    try:
        result = manage.rollback(args.name, path=args.path, confirm=confirm, accept_review=args.accept_review)
    except exporter.ExportRefused as exc:
        print(f"not rolled back: {exc}", file=sys.stderr)
        return exc.code
    except OSError as exc:
        print(f"rollback failed: {exc}", file=sys.stderr)
        return 3
    print(f"rolled back {result['name']} to version {result['to']} at {result['restored']}")
    return 0


def _print_update(s: dict) -> None:
    d = s.get("diff")
    if not d:
        return
    print(f"Update for {s['name']} ({s['agent']}), following {s['tracking']}")
    print(f"  in:       {s['path']}")
    print(f"  version:  {s['from']} -> {s['to']}")
    v = d["verdict"]
    worse = "   << WORSE" if v["worse"] else ""
    print(f"  verdict:  {v['before']} -> {v['after']}{worse}")
    for kind in ("added", "removed", "modified"):
        if d["files"][kind]:
            print(f"  files {kind}: {', '.join(d['files'][kind])}")
    if d["scripts"]["added"]:
        print(f"  NEW SCRIPTS (an agent may run them): {', '.join(d['scripts']['added'])}")
    if d["scripts"]["removed"]:
        print(f"  scripts removed: {', '.join(d['scripts']['removed'])}")
    for c in d["load_time_commands"]["added"]:
        print(f"  NEW LOAD-TIME COMMAND in {c['file']}: {c['command']}")
    for c in d["load_time_commands"]["removed"]:
        print(f"  load-time command removed from {c['file']}: {c['command']}")
    if d["hooks"]["before"] != d["hooks"]["after"]:
        print(f"  hooks: {'declared' if d['hooks']['before'] else 'none'} -> "
              f"{'DECLARED' if d['hooks']['after'] else 'none'}")
    if d["allowed_tools"]["before"] != d["allowed_tools"]["after"]:
        print(f"  tool permissions: {d['allowed_tools']['before'] or 'none'} -> "
              f"{d['allowed_tools']['after'] or 'none'}")
    if d["new_capabilities"]:
        print("  WARNING: this update gives the skill new capabilities. Read the changed files first.")
    print(f"  This folder is also read by: {', '.join(s['reach'])}")


def cmd_update(args, client=None, ask=input) -> int:
    """Update one installed skill. Exit: 0 updated or up to date, 1 needs --accept-review, 2 blocked,
    3 refused/error."""
    def confirm(s):
        _print_update(s)
        return _ask(args, ask, s["name"], "update")

    try:
        result = manage.update(args.name, path=args.path, confirm=confirm, accept_review=args.accept_review,
                               approve_tools=args.approve_tools, ref=args.ref, client=client)
    except exporter.ExportRefused as exc:
        details = getattr(exc, "details", None)
        if details:
            _print_update(details)
        print(f"not updated: {exc}", file=sys.stderr)
        return exc.code
    except OSError as exc:
        print(f"update failed: {exc}", file=sys.stderr)
        return 3
    if not result["updated"]:
        print(f"{result['name']}: {result['reason']} (following {result['tracking']}); nothing was changed")
        return 0
    print(f"updated {result['name']} to version {result['to']} at {result['path']}")
    print(f"  the previous version {result['from']} is kept: python3 -m intel rollback {result['name']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    from . import __version__
    ap = argparse.ArgumentParser(prog="python3 -m intel", description=__doc__.splitlines()[0])
    ap.add_argument("--version", action="version", version=f"REALITY OS {__version__}")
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
    p = sub.add_parser("export", help="ZIP of one inspected skill, for manual upload")
    p.add_argument("target", help="GitHub link to a skill folder or SKILL.md, or OWNER/REPO")
    p.add_argument("--out", type=Path, default=Path.cwd(), help="output folder (default: current folder)")
    p.add_argument("--accept-review", action="store_true",
                   help="export a NEEDS_REVIEW skill after you have read its Trust Report")
    p = sub.add_parser("install", help="install one inspected skill after confirmation")
    p.add_argument("target", help="GitHub link to a skill folder or SKILL.md, or OWNER/REPO")
    p.add_argument("--agent", choices=["claude-code", "agents"], default="claude-code",
                   help="claude-code: .claude/skills/  agents: .agents/skills/ (Codex, Gemini CLI, Copilot CLI, Grok Build)")
    p.add_argument("--scope", choices=["user", "project"], default="user",
                   help="user: ~/.<agent>/skills/  project: <project-dir>/.<agent>/skills/")
    p.add_argument("--project-dir", type=Path, default=None, help="project folder (default: current folder)")
    p.add_argument("--accept-review", action="store_true",
                   help="install a NEEDS_REVIEW skill after you have read its Trust Report")
    p.add_argument("--approve-tools", default=None,
                   help="repeat the skill's allowed-tools exactly to approve those permissions")
    p.add_argument("--confirm", default=None, help="the skill name, to confirm without a prompt")
    p = sub.add_parser("update", help="install the newer upstream version of a skill, after a diff and confirmation")
    p.add_argument("name", help="the skill name")
    p.add_argument("--path", default=None, help="the skill folder, when the name is installed in several places")
    p.add_argument("--ref", default=None, help="branch or tag to follow instead of the recorded one")
    p.add_argument("--accept-review", action="store_true",
                   help="install a NEEDS_REVIEW version after you have read its Trust Report")
    p.add_argument("--approve-tools", default=None,
                   help="repeat the new version's allowed-tools exactly to approve those permissions")
    p.add_argument("--confirm", default=None, help="the skill name, to confirm without a prompt")
    p = sub.add_parser("uninstall", help="remove a skill REALITY OS installed, only if it is unchanged")
    p.add_argument("name", help="the skill name")
    p.add_argument("--path", default=None, help="the skill folder, when the name is installed in several places")
    p.add_argument("--confirm", default=None, help="the skill name, to confirm without a prompt")
    p = sub.add_parser("rollback", help="restore the previous version of a skill REALITY OS installed")
    p.add_argument("name", help="the skill name")
    p.add_argument("--path", default=None, help="the skill folder, when the name is installed in several places")
    p.add_argument("--accept-review", action="store_true",
                   help="restore a NEEDS_REVIEW version after you have read its Trust Report")
    p.add_argument("--confirm", default=None, help="the skill name, to confirm without a prompt")
    return ap


def main(argv=None, client=None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd == "discover":
        return cmd_discover(args, client)
    if args.cmd == "inspect":
        return cmd_inspect(args, client)
    if args.cmd == "export":
        return cmd_export(args, client)
    if args.cmd == "install":
        return cmd_install(args, client)
    if args.cmd == "update":
        return cmd_update(args, client)
    if args.cmd == "uninstall":
        return cmd_uninstall(args)
    if args.cmd == "rollback":
        return cmd_rollback(args)
    if args.cmd == "run":
        rc = cmd_discover(args, client)
        return rc or cmd_graph(args) or cmd_directory(args)
    return {"graph": cmd_graph, "compose": cmd_compose, "directory": cmd_directory,
            "approve": cmd_approve}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
