"""Install one inspected skill for Claude Code or shared .agents/skills/, after explicit confirmation.

    python3 -m intel install https://github.com/OWNER/REPO/tree/main/skills/NAME --scope user
    python3 -m intel install ... --agent agents --scope project --project-dir PATH

Copies (never links) the exact inspected files into
~/.claude/skills/<name>/ or ~/.agents/skills/<name>/ (user), or
<project>/.claude/skills/<name>/ or <project>/.agents/skills/<name>/ (project).
Nothing is executed. Other agents that read the same folder are listed first.

Rules (fail closed), on top of the export rules (no BLOCKED; NEEDS_REVIEW only
with --accept-review; no unscanned files; valid Agent Skills format):
- you must type the skill name to confirm (or pass --confirm NAME);
- declared allowed-tools must be approved by repeating them exactly
  (--approve-tools "...") — no automatic privilege grants;
- refuses if the skill folder already exists, if any folder on the path is a
  symlink or not a directory, or if the name is "synced" for Claude Code;
- files are written to a staging folder, verified (types, hashes, no extras,
  no executable bits), then moved into place and verified again.

Exit codes: 0 installed, 1 needs --accept-review, 2 blocked, 3 refused, error or cancelled.
"""

from __future__ import annotations

import hashlib
import os
import secrets
import shutil
import stat
from datetime import datetime, timezone
from pathlib import Path

from . import export as exporter
from . import inspect as inspector
from . import registry

STAGING_PREFIX = ".reality-os-staging-"
RESERVED_NAMES = {"synced"}  # ~/.claude/skills/synced/ is managed by Claude.ai sync
_TARGET_FOLDERS = {
    ("claude-code", "user"): "~/.claude/skills/",
    ("claude-code", "project"): ".claude/skills/",
    ("agents", "user"): "~/.agents/skills/",
    ("agents", "project"): ".agents/skills/",
}
REACH = {
    key: next(r for r in inspector.REACH if r["folder"].startswith(prefix))
    for key, prefix in _TARGET_FOLDERS.items()
}


class InstallRefused(exporter.ExportRefused):
    pass


def skills_dir(
    scope: str, home: Path, project_dir: Path | None, agent: str = "claude-code"
) -> tuple[Path, list[str]]:
    """(anchor, components) of the target agent's skills folder for a scope."""
    if agent == "claude-code":
        folder = [".claude", "skills"]
    elif agent == "agents":
        folder = [".agents", "skills"]
    else:
        raise InstallRefused(f"unknown agent: {agent!r}")
    if scope == "user":
        return home, folder
    if scope == "project":
        return (project_dir or Path.cwd()), folder
    raise InstallRefused(f"unknown scope: {scope!r}")


def safe_dir(anchor: Path, parts: list[str]) -> Path:
    """Create or check anchor/parts..., refusing symlinks and non-directories at every step."""
    anchor = Path(os.path.abspath(anchor))
    if not anchor.is_dir():
        raise InstallRefused(f"{anchor} is not a directory")
    current = anchor
    for part in parts:
        current = current / part
        try:
            st = os.lstat(current)
        except FileNotFoundError:
            os.mkdir(current, 0o755)
            st = os.lstat(current)
        if stat.S_ISLNK(st.st_mode):
            raise InstallRefused(f"{current} is a symlink; refusing to install through it")
        if not stat.S_ISDIR(st.st_mode):
            raise InstallRefused(f"{current} is not a directory")
    return current


def _write_tree(root: Path, files: dict) -> None:
    for rel in sorted(files):
        target = root
        for part in rel.split("/")[:-1]:
            target = target / part
            if not os.path.lexists(target):
                os.mkdir(target, 0o755)
        fd = os.open(root / rel, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o644)
        with os.fdopen(fd, "wb") as fh:
            fh.write(files[rel])


def verify_tree(root: Path, files: dict) -> None:
    """Exactly the expected files and folders: right types, right bytes, nothing executable."""
    expected_dirs = {"/".join(rel.split("/")[:i]) for rel in files for i in range(1, rel.count("/") + 1)}
    seen_files, seen_dirs = set(), set()
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        base = Path(dirpath).relative_to(root).as_posix()
        prefix = "" if base == "." else base + "/"
        for name in dirnames + filenames:
            rel = prefix + name
            st = os.lstat(Path(dirpath) / name)
            if stat.S_ISDIR(st.st_mode):
                if rel not in expected_dirs:
                    raise InstallRefused(f"unexpected folder after writing: {rel}")
                seen_dirs.add(rel)
            elif stat.S_ISREG(st.st_mode):
                if rel not in files:
                    raise InstallRefused(f"unexpected file after writing: {rel}")
                if st.st_mode & 0o111:
                    raise InstallRefused(f"file became executable: {rel}")
                data = (Path(dirpath) / name).read_bytes()
                if hashlib.sha256(data).digest() != hashlib.sha256(files[rel]).digest():
                    raise InstallRefused(f"file content changed after writing: {rel}")
                seen_files.add(rel)
            else:
                raise InstallRefused(f"not a regular file or folder: {rel}")
    if seen_files != set(files) or seen_dirs != expected_dirs:
        raise InstallRefused("installed files do not match the inspected files")


def install(target: str, scope: str = "user", client=None, home: Path | None = None,
            project_dir: Path | None = None, accept_review: bool = False, confirm=None,
            approve_tools: str | None = None, now: datetime | None = None,
            state: Path | None = None, agent: str = "claude-code") -> dict:
    """Inspect, check every rule, ask for confirmation, then install. Returns a summary.

    confirm: a callable(summary: dict) -> str returning what the user typed, or a string.
    state: the REALITY OS state folder (default ~/.reality-os); the install is recorded
    there with a byte-exact backup (issue #18).
    """
    if os.name == "nt":
        raise InstallRefused("install is not supported on Windows yet (see ROADMAP)")
    anchor, parts = skills_dir(scope, home or Path.home(), project_dir, agent=agent)
    now = now or datetime.now(timezone.utc)
    state = state or registry.state_dir(home)
    try:
        registry.load(state)  # an unreadable record stops everything before anything is written
    except registry.RegistryError as exc:
        raise InstallRefused(str(exc)) from None
    raw = inspector.fetch_skill(target, client)
    report = inspector.build_report(raw, now)
    name, files = exporter.plan(raw, report, accept_review)
    if agent == "claude-code" and name in RESERVED_NAMES:
        raise InstallRefused(f"the name {name!r} is reserved by Claude Code; refusing to install")
    tools = report["capabilities"]["allowed_tools"]
    if tools and (approve_tools or "").strip() != tools.strip():
        raise InstallRefused(f"this skill asks for tool permissions: {tools!r}. Approve them by passing "
                             f'--approve-tools "{tools}" exactly; nothing is granted automatically.')
    summary = {"name": name, "commit": raw.commit, "verdict": report["verdict"],
               "agent": agent,
               "destination": str(Path(os.path.abspath(anchor)).joinpath(*parts, name)),
               "reach": REACH[(agent, scope)]["agents"], "capabilities": report["capabilities"],
               "files": len(files), "note": report["note"]}
    typed = confirm(summary) if callable(confirm) else confirm
    if (typed or "").strip() != name:
        raise InstallRefused("not confirmed; nothing was installed")
    parent = safe_dir(anchor, parts)
    final = parent / name
    if os.path.lexists(final):
        raise InstallRefused(f"{final} already exists; remove it yourself or choose another scope")
    key = registry.version_key(raw.commit, files)
    try:
        backup_path = registry.backup(state, name, key, files, _write_tree, verify_tree)
    except (OSError, InstallRefused) as exc:
        raise InstallRefused(f"could not back up this version, so nothing was installed: {exc}") from None
    staging = parent / (STAGING_PREFIX + secrets.token_hex(8))
    os.mkdir(staging, 0o755)
    try:
        _write_tree(staging, files)
        verify_tree(staging, files)
        if os.path.lexists(final):
            raise InstallRefused(f"{final} appeared during installation; stopped")
        os.rename(staging, final)
    except BaseException:
        if os.path.lexists(staging) and not os.path.islink(staging):
            shutil.rmtree(staging)
        raise
    try:
        verify_tree(final, files)
        registry.record(state, registry.entry(
            name=name, agent=agent, scope=scope, path=final, raw=raw, report=report,
            files=files, backup_path=backup_path, key=key, now=now))
    except (InstallRefused, registry.RegistryError, OSError) as exc:
        shutil.rmtree(final)
        raise InstallRefused(f"install undone: {exc}") from None
    summary["installed"] = str(final)
    summary["record"] = str(state / registry.RECORD)
    summary["backup"] = str(backup_path)
    return summary
