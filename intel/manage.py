"""Update, rollback and uninstall for skills REALITY OS installed (issues #20, #21).

    python3 -m intel update NAME [--path FOLDER] [--ref BRANCH]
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
- update fetches the skill again from where it was installed (the recorded branch, or the
  repository's default branch for records made before branches were recorded; a local folder
  is read again), inspects it with the install rules, shows what changed (files, scripts,
  load-time commands, hooks, tool permissions, verdict before and after) and installs it only
  after confirmation. The current version keeps its backup, so rollback restores it. Updates
  never run on their own;
- a leftover staging or set-aside folder from an interrupted operation stops every command
  until it is resolved;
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
from . import install as installer
from . import local, registry
from .github import SHA_RE, DiscoveryError, GitHubClient, RateLimited
from .install import STAGING_PREFIX, InstallRefused, _write_tree, verify_tree

ASIDE_PREFIX = ".reality-os-old-"


class ManageRefused(InstallRefused):
    """Nothing was changed. `details` may carry the update diff, so it can be shown anyway."""

    details: dict | None = None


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
    final = checked_path(entry)
    _refuse_leftovers(final)
    return state, data, entry, final


def _refuse_leftovers(final: Path) -> None:
    """An interrupted update or rollback leaves a staging or set-aside folder; stop until resolved."""
    try:
        names = os.listdir(final.parent)
    except FileNotFoundError:
        return
    left = sorted(n for n in names if n.startswith((STAGING_PREFIX, ASIDE_PREFIX)))
    if left:
        shown = ", ".join(left)
        raise ManageRefused(f"{final.parent} holds folders left by an interrupted REALITY OS operation "
                            f"({shown}). If {final.name} is missing, the folder named "
                            f"{ASIDE_PREFIX}... is its last good version: rename it back to {final.name}. "
                            "Then delete the leftovers. Nothing was changed.")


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


def _swap_in(final: Path, files: dict, entry: dict, write_record) -> None:
    """Replace an unchanged skill folder with `files`, then write the record.

    Staged and verified first; the old folder is set aside, never deleted, until the new one is
    in place, verified and recorded. Any failure puts the old folder back as it was.
    """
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
        write_record()
    except BaseException:
        if _lstat(final) is not None and _lstat(aside) is not None:
            shutil.rmtree(final)
        if _lstat(aside) is not None:
            os.rename(aside, final)
        shutil.rmtree(staging, ignore_errors=True)
        raise
    shutil.rmtree(aside)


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

    def write_record():
        new = dict(entry)
        new.update(version=prev.get("version"), backup=prev.get("backup"),
                   installed_at=now.strftime("%Y-%m-%dT%H:%M:%SZ"), verdict=report["verdict"],
                   source=prev.get("source", {"type": "backup", "backup": prev.get("backup")}),
                   files={r: hashlib.sha256(b).hexdigest() for r, b in sorted(files.items())},
                   history=history[:-1], rolled_back_from=registry.past(entry))
        data["installs"][data["installs"].index(entry)] = new
        registry.save(state, data)

    _swap_in(final, files, entry, write_record)
    summary["restored"] = str(final)
    return summary


VERDICT_RANK = {"NO_KNOWN_ISSUES": 0, "NEEDS_REVIEW": 1, "BLOCKED": 2}


def _hashes(files: dict) -> dict:
    return {r: hashlib.sha256(b).hexdigest() for r, b in sorted(files.items())}


def _raw_files(raw) -> dict:
    """{relative path: bytes} of a skill read from disk (all its files are text: install refuses others)."""
    return {"SKILL.md": raw.skill_md.encode("utf-8"), **{r: t.encode("utf-8") for r, t in raw.texts.items()}}


def diff_versions(old: dict, new: dict, old_report: dict, new_report: dict) -> dict:
    """What an update changes: files (by SHA-256), capabilities and the verdict."""
    oc, nc = old_report["capabilities"], new_report["capabilities"]
    cmd = lambda caps: {(c["file"], c["command"]) for c in caps["load_time_commands"]}  # noqa: E731
    ov, nv = old_report["verdict"], new_report["verdict"]
    return {
        "files": {"added": sorted(set(new) - set(old)), "removed": sorted(set(old) - set(new)),
                  "modified": sorted(r for r in set(old) & set(new) if old[r] != new[r])},
        "scripts": {"added": sorted(set(nc["scripts"]) - set(oc["scripts"])),
                    "removed": sorted(set(oc["scripts"]) - set(nc["scripts"]))},
        "load_time_commands": {"added": [{"file": f, "command": c} for f, c in sorted(cmd(nc) - cmd(oc))],
                               "removed": [{"file": f, "command": c} for f, c in sorted(cmd(oc) - cmd(nc))]},
        "hooks": {"before": oc["hooks"], "after": nc["hooks"]},
        "allowed_tools": {"before": oc["allowed_tools"], "after": nc["allowed_tools"]},
        "verdict": {"before": ov, "after": nv,
                    "worse": VERDICT_RANK.get(nv, 2) > VERDICT_RANK.get(ov, 2)},
        "new_capabilities": bool(set(nc["scripts"]) - set(oc["scripts"]) or cmd(nc) - cmd(oc)
                                 or (nc["hooks"] and not oc["hooks"])
                                 or (nc["allowed_tools"] or "") != (oc["allowed_tools"] or "")),
    }


def _fetch_upstream(entry: dict, ref: str | None, client):
    """(raw, tracking note) for the source the skill was installed from. Reads only; runs nothing."""
    source = entry.get("source") or {}
    if source.get("type") == "local":
        folder = source.get("local_path") or ""
        try:
            return local.read_skill(folder), f"local folder {folder}"
        except local.LocalSkillError as exc:
            raise ManageRefused(f"cannot read the folder it was installed from: {exc}; nothing was changed") from None
    if source.get("type") != "github" or not source.get("repo"):
        raise ManageRefused(f"{entry['name']!r} has no source to update from; nothing was changed")
    recorded = source.get("ref")
    if ref:
        branch, note = ref, f"{ref} (chosen with --ref)"
    elif recorded and not SHA_RE.match(recorded):
        branch, note = recorded, f"branch {recorded}"
    elif recorded:
        raise ManageRefused(f"{entry['name']!r} was installed from a fixed commit ({recorded[:12]}); "
                            "pass --ref BRANCH to follow a branch. Nothing was changed.")
    else:
        branch, note = None, "the repository's default branch (this install predates recorded branches)"
    client = client or GitHubClient()
    try:
        repo = client.repo(source["repo"])
        raws = client.skills_in_repo(repo, max_skills=1, ref=branch, skill_path=source.get("path") or "")
    except (DiscoveryError, RateLimited) as exc:
        raise ManageRefused(f"could not check the source: {exc}; nothing was changed") from None
    if not raws or raws[0].path != (source.get("path") or ""):
        raise ManageRefused(f"the skill is no longer at {source['repo']}/{source.get('path')} on "
                            f"{branch or 'the default branch'}; nothing was changed")
    return raws[0], note


def update(name: str, path: str | None = None, confirm=None, accept_review: bool = False,
           approve_tools: str | None = None, ref: str | None = None, client=None,
           state: Path | None = None, home: Path | None = None, now: datetime | None = None) -> dict:
    """Install the newer upstream version of a skill REALITY OS installed, after confirmation.

    Returns a summary; summary["updated"] is False when there was nothing to update.
    """
    now = now or datetime.now(timezone.utc)
    state, data, entry, final = _setup(name, path, state, home)
    if _lstat(final) is None:
        raise ManageRefused(f"{final} does not exist; install the skill again instead")
    _refuse_on_drift(final, entry)
    try:
        old_raw = local.read_skill(final)
    except local.LocalSkillError as exc:
        raise ManageRefused(f"cannot read the installed skill: {exc}; nothing was changed") from None
    old_files = _raw_files(old_raw)
    if _hashes(old_files) != entry.get("files"):
        raise ManageRefused(f"{final} does not match its install record; nothing was changed")
    old_report = inspector.build_report(old_raw, now)

    raw, tracking = _fetch_upstream(entry, ref, client)
    source = entry.get("source") or {}
    summary = {"name": name, "path": str(final), "agent": entry.get("agent", "claude-code"),
               "tracking": tracking, "from": entry.get("version"), "updated": False}
    if source.get("type") == "github" and raw.commit and raw.commit == source.get("commit"):
        return summary | {"to": entry.get("version"), "reason": "already up to date"}
    report = inspector.build_report(raw, now)
    new_hashes = {"SKILL.md": hashlib.sha256(raw.skill_md.encode("utf-8")).hexdigest(),
                  **{r: hashlib.sha256(t.encode("utf-8")).hexdigest() for r, t in raw.texts.items()}}
    diff = diff_versions(entry.get("files", {}), new_hashes, old_report, report)
    key = registry.version_key(raw.commit or None, _raw_files(raw))
    summary.update(to=key, commit=raw.commit or None, verdict=report["verdict"], diff=diff,
                   capabilities=report["capabilities"],
                   reach=installer.REACH[(summary["agent"], entry.get("scope", "user"))]["agents"])
    if new_hashes == entry.get("files") and not raw.unscanned:
        return summary | {"to": entry.get("version"), "reason": "the skill's files are unchanged"}

    def refuse(message, code=3):
        exc = ManageRefused(message, code)
        exc.details = summary
        return exc

    try:
        new_name, files = exporter.plan(raw, report, accept_review)
    except exporter.ExportRefused as exc:
        raise refuse(f"the new version cannot be installed: {exc}", exc.code) from None
    if new_name != name:
        raise refuse(f"the new version is named {new_name!r}, not {name!r}; nothing was changed")
    tools = report["capabilities"]["allowed_tools"]
    if tools and (approve_tools or "").strip() != tools.strip():
        raise refuse(f"the new version asks for tool permissions: {tools!r}. Approve them by passing "
                     f'--approve-tools "{tools}" exactly; nothing is granted automatically.')
    summary["files"] = len(files)
    _confirm(confirm, summary, "updated")

    try:  # the current version must have a good backup before it is replaced (rollback uses it)
        registry.backup(state, name, entry["version"], old_files, _write_tree, verify_tree)
        backup_path = registry.backup(state, name, key, files, _write_tree, verify_tree)
    except (OSError, InstallRefused) as exc:
        raise ManageRefused(f"could not back up, so nothing was updated: {exc}") from None

    def write_record():
        registry.record(state, registry.entry(
            name=name, agent=summary["agent"], scope=entry.get("scope", "user"), path=final, raw=raw,
            report=report, files=files, backup_path=backup_path, key=key, now=now))

    _swap_in(final, files, entry, write_record)
    summary.update(updated=True, backup=str(backup_path))
    return summary
