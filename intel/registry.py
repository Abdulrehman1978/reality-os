"""Install record and backups (issue #18).

State lives in ~/.reality-os/ (or $REALITY_OS_HOME):
- installs.json: one entry per installed skill folder (schema-versioned)
- versions/<name>/<version>/: a byte-exact backup of each installed version

Rules:
- writes are atomic: temporary file in the same folder, fsync, then rename;
- a record that cannot be read, or has an unknown schema, stops everything:
  it is reported and never overwritten;
- a backup folder that already exists must match byte for byte, or nothing is written.
"""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = 1
RECORD = "installs.json"


class RegistryError(RuntimeError):
    pass


def state_dir(home: Path | None = None) -> Path:
    env = os.environ.get("REALITY_OS_HOME")
    if env:
        return Path(env).expanduser()
    return (home or Path.home()) / ".reality-os"


def load(root: Path) -> dict:
    path = root / RECORD
    if not os.path.lexists(path):
        return {"schema": SCHEMA, "installs": []}
    if os.path.islink(path) or not path.is_file():
        raise RegistryError(f"{path} is not a regular file; refusing to use it")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RegistryError(f"{path} cannot be read ({exc}); fix or move it, nothing was changed") from None
    if not isinstance(data, dict) or data.get("schema") != SCHEMA or not isinstance(data.get("installs"), list):
        raise RegistryError(f"{path} has an unknown format (expected schema {SCHEMA}); nothing was changed")
    return data


def save(root: Path, data: dict) -> None:
    """Atomic write: a crash leaves either the old record or the new one, never half."""
    root.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".installs-", suffix=".json", dir=root)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=1, sort_keys=True, ensure_ascii=False)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, root / RECORD)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def content_id(files: dict) -> str:
    h = hashlib.sha256()
    for rel in sorted(files):
        h.update(rel.encode("utf-8") + b"\0" + hashlib.sha256(files[rel]).digest())
    return h.hexdigest()


def version_key(commit: str | None, files: dict) -> str:
    return commit[:12] if commit else "local-" + content_id(files)[:12]


def backup(root: Path, name: str, key: str, files: dict, write_tree, verify_tree) -> Path:
    """Byte-exact copy of the installed files under versions/<name>/<key>/ (reused if identical)."""
    dest = root / "versions" / name / key
    if os.path.lexists(dest):
        verify_tree(dest, files)  # raises if it differs
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix=".backup-", dir=dest.parent))
    try:
        write_tree(tmp, files)
        verify_tree(tmp, files)
        os.rename(tmp, dest)
    finally:
        if tmp.exists():
            import shutil
            shutil.rmtree(tmp)
    return dest


def entry(*, name: str, agent: str, scope: str, path: Path, raw, report: dict, files: dict,
          backup_path: Path, key: str, now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    if raw.source == "local":
        source = {"type": "local", "local_path": raw.path}
    else:
        source = {"type": "github", "repo": raw.repo, "path": raw.path, "ref": raw.branch or None,
                  "commit": raw.commit, "url": raw.pinned_url}
    return {"name": name, "agent": agent, "scope": scope, "path": str(path), "source": source,
            "version": key, "installed_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "verdict": report["verdict"], "backup": str(backup_path),
            "files": {rel: hashlib.sha256(files[rel]).hexdigest() for rel in sorted(files)}}


HISTORY_KEYS = ("version", "installed_at", "backup", "source", "verdict", "files")


def past(e: dict) -> dict:
    """The part of an entry kept in history (enough to roll back to it)."""
    return {k: e[k] for k in HISTORY_KEYS if k in e}


def find(root: Path, name: str, path: str | None = None) -> tuple[dict, dict]:
    """(record, entry) for one skill REALITY OS installed; refuses unknown or ambiguous names."""
    data = load(root)
    hits = [e for e in data["installs"] if e.get("name") == name
            and (path is None or os.path.abspath(e.get("path", "")) == os.path.abspath(path))]
    if not hits:
        where = f" at {path}" if path else ""
        raise RegistryError(f"{name!r}{where} was not installed by REALITY OS (no record in {root / RECORD}); "
                            "nothing was changed")
    if len(hits) > 1:
        options = "\n".join(f"  --path {e['path']}" for e in hits)
        raise RegistryError(f"{name!r} is installed in {len(hits)} places; choose one:\n{options}")
    return data, hits[0]


def record(root: Path, new: dict) -> dict:
    """Add an install; an older entry for the same path moves into its history."""
    data = load(root)
    old = next((e for e in data["installs"] if e["path"] == new["path"]), None)
    if old:
        data["installs"].remove(old)
        new["history"] = old.get("history", []) + [past(old)]
    data["installs"].append(new)
    save(root, data)
    return data
