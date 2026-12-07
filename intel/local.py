"""Read a skill from a local folder, with no network (issue #17).

Walks the folder without following symlinks. Symlinks, FIFOs, sockets and
devices are never read: they are listed as findings and as unscanned files.
Operating-system files (.DS_Store, ._*, Thumbs.db, .git/) are listed as
excluded, never hidden.
"""

from __future__ import annotations

import os
import stat
from pathlib import Path

from .github import MAX_FILES_PER_SKILL, MAX_TEXT_BYTES, RawSkill, git_blob_sha

EXCLUDED_NAMES = {".DS_Store", "Thumbs.db"}


class LocalSkillError(RuntimeError):
    pass


def is_excluded(name: str) -> bool:
    return name in EXCLUDED_NAMES or name.startswith("._") or name == ".git"


def looks_local(target: str) -> bool:
    """A local path if it exists as a folder or is written as a path (./, ../, /, ~)."""
    t = target.strip()
    if t.startswith(("./", "../", "/", "~", ".\\")) or t in (".", ".."):
        return True
    return Path(t).expanduser().is_dir()


def read_skill(folder: str | os.PathLike) -> RawSkill:
    root = Path(os.path.abspath(Path(folder).expanduser()))
    try:
        st = os.lstat(root)
    except FileNotFoundError:
        raise LocalSkillError(f"{root} does not exist") from None
    if stat.S_ISLNK(st.st_mode):
        raise LocalSkillError(f"{root} is a symlink (to {os.readlink(root)}); inspect the target folder itself")
    if not stat.S_ISDIR(st.st_mode):
        raise LocalSkillError(f"{root} is not a folder")
    md = root / "SKILL.md"
    try:
        md_st = os.lstat(md)
    except FileNotFoundError:
        raise LocalSkillError(f"no SKILL.md in {root}") from None
    if not stat.S_ISREG(md_st.st_mode):
        raise LocalSkillError(f"{md} is not a regular file (symlink or special file); refusing to read it")
    md_bytes = md.read_bytes()
    try:
        skill_md = md_bytes.decode("utf-8")
    except UnicodeDecodeError:
        raise LocalSkillError(f"{md} is not UTF-8 text") from None

    raw = RawSkill(source="local", repo="local", owner="", branch="", path=str(root),
                   skill_md=skill_md, blob_sha=git_blob_sha(md_bytes))
    raw.listing = {"SKILL.md": {"git_blob_sha": raw.blob_sha, "size": len(md_bytes)}}
    raw.excluded = []
    raw.extra_findings = []
    entries = []
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        base = Path(dirpath)
        rel_dir = base.relative_to(root).as_posix()
        prefix = "" if rel_dir == "." else rel_dir + "/"
        for name in sorted(dirnames):
            if is_excluded(name):
                raw.excluded.append(prefix + name + "/")
        dirnames[:] = sorted(d for d in dirnames if not is_excluded(d)
                             and not stat.S_ISLNK(os.lstat(base / d).st_mode))
        for name in sorted(os.listdir(base)):
            full = base / name
            rel = prefix + name
            st = os.lstat(full)
            if stat.S_ISDIR(st.st_mode) or rel == "SKILL.md":
                continue
            if is_excluded(name):
                raw.excluded.append(rel)
                continue
            entries.append((rel, full, st))
    for rel, full, st in sorted(entries)[:MAX_FILES_PER_SKILL]:
        raw.files.append(rel)
        if stat.S_ISLNK(st.st_mode):
            target = os.readlink(full)
            raw.listing[rel] = {"git_blob_sha": "", "size": 0}
            raw.unscanned[rel] = f"symlink to {target}; not followed"
            raw.extra_findings.append({"code": "SE017", "risk": "high", "file": rel,
                                       "message": f"symlink in skill (points to {target!r}); not followed"})
            continue
        if not stat.S_ISREG(st.st_mode):
            raw.listing[rel] = {"git_blob_sha": "", "size": 0}
            raw.unscanned[rel] = "special file (FIFO, socket or device); not read"
            raw.extra_findings.append({"code": "SE018", "risk": "high", "file": rel,
                                       "message": "special file in skill (FIFO, socket or device)"})
            continue
        if st.st_size > MAX_TEXT_BYTES:
            raw.listing[rel] = {"git_blob_sha": "", "size": st.st_size}
            raw.unscanned[rel] = f"too large to scan (over {MAX_TEXT_BYTES} bytes)"
            continue
        fd = os.open(full, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
        with os.fdopen(fd, "rb") as fh:
            data = fh.read(MAX_TEXT_BYTES + 1)
        raw.listing[rel] = {"git_blob_sha": git_blob_sha(data), "size": len(data)}
        try:
            raw.texts[rel] = data.decode("utf-8")
        except UnicodeDecodeError:
            raw.unscanned[rel] = "not UTF-8 text (binary or unknown format)"
    for rel, _, _ in sorted(entries)[MAX_FILES_PER_SKILL:]:
        raw.unscanned[rel] = f"over the {MAX_FILES_PER_SKILL}-file limit"
    return raw
