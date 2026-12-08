"""Rollback and uninstall for skills REALITY OS installed (issue #21).

    python3 -m intel rollback NAME [--path FOLDER]
    python3 -m intel uninstall NAME [--path FOLDER]

Rules (fail closed):
- only folders in the install record (~/.reality-os/installs.json);
- only with no drift: every file must still match the recorded SHA-256, with no
  file added, removed or changed. With drift: report and stop. User changes are
  never deleted. Operating-system files (.DS_Store, ._*, Thumbs.db) are not drift;
- the skill folder, its parent and grandparent must not be symlinks;
- you must type the skill name to confirm (or pass --confirm NAME);
- rollback restores the previous backed-up version, one step back each time. The
  backup is inspected again with the same rules as install (BLOCKED refused,
  NEEDS_REVIEW only with --accept-review), staged, verified, then swapped in;
- backups are kept, so an uninstalled or rolled-back version can be installed again.

Exit codes: 0 done, 1 needs --accept-review, 2 blocked, 3 refused, error or cancelled.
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
from . import local, registry
from .install import STAGING_PREFIX, InstallRefused, _write_tree, verify_tree

ASIDE_PREFIX = ".reality-os-old-"


class ManageRefused(InstallRefused):
    pass


def _lstat(path: Path):
    try:
        return os.lstat(path)
    except FileNotFoundError:
        return None


def checked_path(entry: dict) -> Path:
    """The recorded skill folder, refusing a tampered record or symlinks near it."""
    final = Path(os.path.abspath(entry.get("path", "")))
    if final.name != entry.get("name") or final.parent.name != "skills":
        raise ManageRefused(f"the recorded path {final} does not look like a skill folder; nothing was changed")
    for p in (final.parent.parent, final.parent, final):
        st = _lstat(p)
        if st is not None and stat.S_ISLNK(st.st_mode):
            raise ManageRefused(f"{p} is a symlink; refusing to change anything through it")
        if st is not None and not stat.S_ISDIR(st.st_mode):
            raise ManageRefused(f"{p} is not a folder; nothing was changed")
    return final


def drift(folder: Path, expected: dict) -> list[str]:
    """Differences between a folder and the recorded {relative path: sha256}. Empty = no drift."""
    problems, seen = [], set()
    for dirpath, dirnames, filenames in os.walk(folder, followlinks=False):
        base = Path(dirpath)
        rel_dir = base.relative_to(folder).as_posix()
        prefix = "" if rel_dir == "." else rel_dir + "/"
        for name in sorted(dirnames + filenames):
            full, rel = base / name, prefix + name
            st = os.lstat(full)
            if stat.S_ISDIR(st.st_mode):
                continue
            if stat.S_ISLNK(st.st_mode):
                problems.append(f"symlink added: {rel}")
            elif not stat.S_ISREG(st.st_mode):
                problems.append(f"special file added: {rel}")
            elif rel not in expected:
                if not (local.is_excluded(name) and name != ".git"):
                    problems.append(f"file added: {rel}")
            else:
                seen.add(rel)
                fd = os.open(full, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
                with os.fdopen(fd, "rb") as fh:
                    if hashlib.sha256(fh.read()).hexdigest() != expected[rel]:
                        problems.append(f"file changed: {rel}")
                if st.st_mode & 0o111:
                    problems.append(f"file made executable: {rel}")
    problems += [f"file removed: {rel}" for rel in sorted(set(expected) - seen)]
    return problems


def _refuse_on_drift(final: Path, entry: dict) -> None:
    problems = drift(final, entry.get("files", {}))
    if problems:
        shown = "\n".join(f"  {p}" for p in problems[:20])
        more = f"\n  ... and {len(problems) - 20} more" if len(problems) > 20 else ""
        raise ManageRefused(f"{final} was changed after REALITY OS installed it, so nothing was changed "
                            f"(your edits are never deleted):\n{shown}{more}")


def _confirm(confirm, summary: dict, action: str) -> None:
    typed = confirm(summary) if callable(confirm) else confirm
    if (typed or "").strip() != summary["name"]:
        raise ManageRefused(f"not confirmed; nothing was {action}")


def _setup(name, path, state, home):
    if os.name == "nt":
        raise ManageRefused("this is not supported on Windows yet (see ROADMAP)")
    state = state or registry.state_dir(home)
    try:
        data, entry = registry.find(state, name, path)
    except registry.RegistryError as exc:
        raise ManageRefused(str(exc)) from None
    return state, data, entry, checked_path(entry)


def uninstall(name: str, path: str | None = None, confirm=None, state: Path | None = None,
              home: Path | None = None, now: datetime | None = None) -> dict:
    """Remove a skill REALITY OS installed, if unchanged. Its backups are kept."""
    now = now or datetime.now(timezone.utc)
    state, data, entry, final = _setup(name, path, state, home)
    exists = _lstat(final) is not None
    if exists:
        _refuse_on_drift(final, entry)
    summary = {"name": name, "path": str(final), "version": entry.get("version"), "exists": exists,
               "files": len(entry.get("files", {}))}
    _confirm(confirm, summary, "removed")
    if exists:
        aside = final.parent / (ASIDE_PREFIX + secrets.token_hex(8))
        os.rename(final, aside)  # gone from the agents' view in one step
        try:
            _refuse_on_drift(aside, entry)  # changed between the check and the move?
        except ManageRefused:
            os.rename(aside, final)
            raise
        shutil.rmtree(aside)
    gone = registry.past(entry) | {"name": name, "path": entry["path"],
                                   "removed_at": now.strftime("%Y-%m-%dT%H:%M:%SZ")}
    data["installs"].remove(entry)
    data.setdefault("removed", []).append(gone)
    registry.save(state, data)
    summary["removed"] = exists
    return summary


def _backup_files(state: Path, entry: dict, prev: dict, final: Path, accept_review: bool, now: datetime):
    """Read and re-inspect the previous version's backup. Returns (report, files)."""
    versions = Path(os.path.abspath(state / "versions" / entry["name"]))
    backup = Path(os.path.abspath(prev.get("backup", "")))
    if backup.parent != versions:
        raise ManageRefused(f"the recorded backup {backup} is not in {versions}; nothing was changed")
    try:
        raw = local.read_skill(backup)
    except local.LocalSkillError as exc:
        raise ManageRefused(f"the backup of version {prev.get('version')} cannot be used: {exc}") from None
    raw.path = str(final)  # backups live in versions/<name>/<version>/; judge it as the skill folder it becomes
    report = inspector.build_report(raw, now)
    try:
        name, files = exporter.plan(raw, report, accept_review)
    except exporter.ExportRefused as exc:
        raise ManageRefused(f"the previous version cannot be restored: {exc}", exc.code) from None
    if name != entry["name"]:
        raise ManageRefused(f"the backup is named {name!r}, not {entry['name']!r}; nothing was changed")
    recorded = prev.get("files")
    if recorded is not None and recorded != {r: hashlib.sha256(b).hexdigest() for r, b in files.items()}:
        raise ManageRefused(f"the backup in {backup} no longer matches the record; nothing was changed")
    return report, files


def rollback(name: str, path: str | None = None, confirm=None, accept_review: bool = False,
             state: Path | None = None, home: Path | None = None, now: datetime | None = None) -> dict:
    """Restore the previous backed-up version of a skill REALITY OS installed, if unchanged."""
    now = now or datetime.now(timezone.utc)
    state, data, entry, final = _setup(name, path, state, home)
    history = entry.get("history") or []
    if not history:
        raise ManageRefused(f"{name!r} has no earlier version recorded; nothing to roll back to")
    if _lstat(final) is None:
        raise ManageRefused(f"{final} does not exist; install the version you want instead")
    _refuse_on_drift(final, entry)
    prev = history[-1]
    report, files = _backup_files(state, entry, prev, final, accept_review, now)
    summary = {"name": name, "path": str(final), "from": entry.get("version"), "to": prev.get("version"),
               "verdict": report["verdict"], "capabilities": report["capabilities"], "files": len(files)}
    _confirm(confirm, summary, "rolled back")

    parent = final.parent
    staging = parent / (STAGING_PREFIX + secrets.token_hex(8))
    aside = parent / (ASIDE_PREFIX + secrets.token_hex(8))
    os.mkdir(staging, 0o755)
    try:
        _write_tree(staging, files)
        verify_tree(staging, files)
        _refuse_on_drift(final, entry)
        os.rename(final, aside)
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    try:
        _refuse_on_drift(aside, entry)  # changed between the check and the move?
        os.rename(staging, final)
        verify_tree(final, files)
        new = dict(entry)
        new.update(version=prev.get("version"), backup=prev.get("backup"),
                   installed_at=now.strftime("%Y-%m-%dT%H:%M:%SZ"), verdict=report["verdict"],
                   source=prev.get("source", {"type": "backup", "backup": prev.get("backup")}),
                   files={r: hashlib.sha256(b).hexdigest() for r, b in sorted(files.items())},
                   history=history[:-1], rolled_back_from=registry.past(entry))
        data["installs"][data["installs"].index(entry)] = new
        registry.save(state, data)
    except BaseException:
        if _lstat(final) is not None and _lstat(aside) is not None:
            shutil.rmtree(final)
        if _lstat(aside) is not None:
            os.rename(aside, final)
        shutil.rmtree(staging, ignore_errors=True)
        raise
    shutil.rmtree(aside)
    summary["restored"] = str(final)
    return summary
