"""Inspect one Agent Skill before you install it: the Trust Report.

    python3 -m intel inspect https://github.com/OWNER/REPO/tree/main/skills/NAME
    python3 -m intel inspect OWNER/REPO --json

The report shows where the skill comes from (the exact commit), its license,
every file with its hash, what it can make an agent do, security findings,
quality checks and which agents would load it from each install folder.
It reads files as text only and never runs anything.

Exit codes: 0 NO_KNOWN_ISSUES, 1 NEEDS_REVIEW, 2 BLOCKED, 3 error.
"""

from __future__ import annotations

import hashlib
import posixpath
import re
import urllib.parse
from datetime import datetime, timezone

from . import analyze, local
from .github import GitHubClient

SCHEMA = "reality-os/trust-report/v0"
EXIT_CODES = {"NO_KNOWN_ISSUES": 0, "NEEDS_REVIEW": 1, "BLOCKED": 2}

# Which agents read each install folder, from vendor documentation.
# Documentation checks, not installation tests by REALITY OS.
REACH = [
    {"folder": ".claude/skills/ (project)",
     "agents": ["Claude Code", "GitHub Copilot CLI", "Grok Build desktop (former Cursor docs)"],
     "checked": "2026-12-07"},
    {"folder": "~/.claude/skills/ (user)",
     "agents": ["Claude Code", "Grok Build desktop (former Cursor docs)"],
     "checked": "2026-12-07"},
    {"folder": ".agents/skills/ (project)",
     "agents": ["OpenAI Codex", "Gemini CLI", "Antigravity", "GitHub Copilot CLI",
                "Grok Build desktop (former Cursor docs)"],
     "checked": "2026-12-07"},
    {"folder": "~/.agents/skills/ (user)",
     "agents": ["OpenAI Codex", "Gemini CLI", "GitHub Copilot CLI",
                "Grok Build desktop (former Cursor docs)"],
     "checked": "2026-12-07"},
]
REACH_NOTE = ("From vendor documentation (see README). Not tested by REALITY OS. "
              "Installing into a shared folder exposes the skill to every agent listed.")


class InspectError(RuntimeError):
    pass


def parse_target(target: str) -> tuple[str, str | None, str | None]:
    """Return (owner/repo, ref or None, skill folder or None) from a GitHub link or OWNER/REPO.

    Accepted: OWNER/REPO, https://github.com/OWNER/REPO, .../tree/REF/PATH,
    .../blob/REF/PATH/SKILL.md. A ref that contains "/" is not supported in links;
    use a commit SHA or tag instead.
    """
    text = target.strip()
    if re.match(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$", text):
        return text, None, None
    url = urllib.parse.urlparse(text)
    if url.scheme not in ("http", "https") or url.netloc.lower() not in ("github.com", "www.github.com"):
        raise InspectError(f"not a GitHub link or OWNER/REPO: {target!r}")
    parts = [urllib.parse.unquote(p) for p in url.path.split("/") if p]
    if len(parts) < 2:
        raise InspectError(f"link has no repository: {target!r}")
    full = f"{parts[0]}/{parts[1].removesuffix('.git')}"
    if len(parts) == 2:
        return full, None, None
    if parts[2] not in ("tree", "blob") or len(parts) < 4:
        raise InspectError(f"unsupported GitHub link (use a /tree/ or /blob/ link): {target!r}")
    ref, rest = parts[3], parts[4:]
    if parts[2] == "blob":
        if not rest or rest[-1] != "SKILL.md":
            raise InspectError("a /blob/ link must point to a SKILL.md file")
        rest = rest[:-1]
    path = "/".join(rest)
    if ".." in rest:
        raise InspectError("path must not contain '..'")
    return full, ref, path


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def inspect(target: str, client: GitHubClient | None = None, now: datetime | None = None) -> dict:
    """Fetch one skill at one commit, analyze it and return the Trust Report."""
    return build_report(fetch_skill(target, client), now)


def fetch_skill(target: str, client: GitHubClient | None = None):
    """Exactly one skill (a RawSkill): from a local folder (no network), or from a GitHub
    link or OWNER/REPO at one commit. A local folder wins when both could match;
    use a full https://github.com/ link to force GitHub."""
    if local.looks_local(target):
        try:
            return local.read_skill(target)
        except local.LocalSkillError as exc:
            raise InspectError(str(exc)) from None
    client = client or GitHubClient()
    full, ref, path = parse_target(target)
    repo = client.repo(full)
    if path is None:
        # List first (no downloads); fetch only when the choice is clear.
        commit, folders = client.list_skill_folders(repo, ref)
        if len(folders) > 1:
            options = "\n".join(f"  https://github.com/{full}/tree/{commit}/{f}" for f in folders[:20])
            more = f"\n  ... and {len(folders) - 20} more" if len(folders) > 20 else ""
            raise InspectError(f"{full} contains {len(folders)} skills. Inspect one of them:\n{options}{more}")
        if folders:
            path = folders[0]
    raws = client.skills_in_repo(repo, max_skills=1, ref=ref, skill_path=path or "")
    if not raws:
        where = f"folder {path!r}" if path else "the repository"
        raise InspectError(f"no readable SKILL.md found in {where} of {full}")
    return raws[0]


def build_report(raw, now: datetime | None = None) -> dict:
    """The Trust Report for a fetched skill."""
    now = now or datetime.now(timezone.utc)
    rec = analyze.analyze(raw, now=now)
    sec = rec["security"]
    fields, _, _ = analyze.lenient_frontmatter(raw.skill_md)
    texts = {"SKILL.md": raw.skill_md, **raw.texts}
    files = []
    for rel in sorted(raw.listing):
        item = {"path": rel, "size": raw.listing[rel]["size"],
                "git_blob_sha": raw.listing[rel]["git_blob_sha"]}
        if rel in texts:
            item.update(sha256=_sha256(texts[rel]), scanned=True)
        else:
            item.update(sha256=None, scanned=False,
                        reason=raw.unscanned.get(rel, "not scanned"))
        files.append(item)
    license_files = [f["path"] for f in files
                     if posixpath.basename(f["path"]).upper().startswith(("LICENSE", "LICENCE", "COPYING"))]
    return {
        "schema": SCHEMA,
        "generated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": ({"local_path": raw.path, "repo": None, "path": raw.path, "ref": None, "commit": None,
                    "url": None} if raw.source == "local" else
                   {"repo": raw.repo, "path": raw.path, "ref": raw.branch, "commit": raw.commit,
                    "url": raw.pinned_url}),
        "excluded": list(getattr(raw, "excluded", []) or []),
        "skill": {"name": rec["name"], "description": rec["description"]},
        "license": {"repository": raw.repo_meta.get("license"),
                    "skill_field": fields.get("license") if isinstance(fields.get("license"), str) else None,
                    "license_files": license_files, "class": rec["license_class"],
                    "note": rec["license_note"]},
        "files": files,
        "coverage": sec["coverage"],
        "capabilities": sec["capabilities"],
        "findings": sec["findings"],
        "quality": {"spec": rec["spec"], "heuristic": rec["quality"]},
        "reach": {"folders": REACH, "note": REACH_NOTE},
        "warnings": raw.warnings,
        "verdict": sec["verdict"],
        "note": analyze.SAFETY_NOTE,
    }


def render_text(report: dict) -> str:
    src, lic, caps = report["source"], report["license"], report["capabilities"]
    out = [f"Trust Report: {report['skill']['name']}",
           f"  {report['note']}",
           "",
           "SOURCE"]
    if src.get("local_path"):
        out += [f"  local folder  {src['local_path']}  (read from disk, no network)"]
    else:
        out += [f"  repository  {src['repo']}",
                f"  folder      {src['path'] or '(root)'}",
                f"  commit      {src['commit']}  (requested: {src['ref']})",
                f"  link        {src['url']}"]
    out += ["",
           "LICENSE",
           f"  repository  {lic['repository'] or 'none found'}",
           f"  SKILL.md    {lic['skill_field'] or 'not declared'}",
           f"  files       {', '.join(lic['license_files']) or 'none in the skill folder'}",
           f"  class       {lic['class']}" + (f"  ({lic['note']})" if lic["note"] else ""),
           "",
           f"FILES ({len(report['files'])}, {report['coverage']['scanned']} scanned)"]
    for f in report["files"]:
        mark = "scanned " if f["scanned"] else "NOT SCANNED"
        extra = "" if f["scanned"] else f"  ({f['reason']})"
        out.append(f"  {mark:<11} {f['path']}  {f['size']} B  sha256:{(f['sha256'] or '-')[:12]}{extra}")
    for e in report.get("excluded", []):
        out.append(f"  excluded    {e}  (operating-system file, not part of the skill)")
    out += ["", "WHAT IT CAN MAKE AN AGENT DO"]
    scripts = caps["scripts"]
    out.append(f"  scripts                 {len(scripts) or 'none'}"
               + ("  (an agent may run these with its own permissions)" if scripts else ""))
    out += [f"      {s}" for s in scripts]
    out.append(f"  commands run on load    {len(caps['load_time_commands']) or 'none'}")
    for c in caps["load_time_commands"]:
        out.append(f"      {c['file']}: {c['command']}")
    out.append(f"  hooks                   {'yes' if caps['hooks'] else 'none'}")
    out.append(f"  allowed-tools           {caps['allowed_tools'] or 'not declared'}")
    out += ["", f"FINDINGS ({len(report['findings'])})"]
    for f in report["findings"]:
        out.append(f"  [{f['risk']}] {f['code']} {f['file']}: {f['message']}")
    if not report["findings"]:
        out.append("  none")
    spec, heur = report["quality"]["spec"], report["quality"]["heuristic"]
    out += ["", "QUALITY",
            f"  Agent Skills format  {'ok' if spec['compliant'] else 'issues: ' + '; '.join(spec['issues'])}",
            f"  heuristic score      {heur['score']}/100 ({heur['note']})",
            "", "REACH (which agents load a skill from each folder)"]
    for r in report["reach"]["folders"]:
        out.append(f"  {r['folder']:<28} {', '.join(r['agents'])}")
    out.append(f"  {report['reach']['note']}")
    for w in report["warnings"]:
        out.append(f"  warning: {w}")
    out += ["", f"VERDICT: {report['verdict']}", f"  {report['note']}"]
    return "\n".join(out) + "\n"
