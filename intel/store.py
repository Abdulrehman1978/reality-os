"""Index service: persist analyzed skills with version history and license policy.

The index stores metadata and derived analysis only, never full third-party
text (ADR-0008). Descriptions are dropped when the license class is unknown.
A content change resets any human approval: changed code must be re-reviewed.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = 1


def _now(now: datetime | None) -> str:
    return (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")


def load(path: Path) -> dict:
    if not path.is_file():
        return {"schema": SCHEMA, "generated_at": None, "skills": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != SCHEMA:
        raise ValueError(f"unsupported index schema {data.get('schema')!r}")
    return data


def save(index: dict, path: Path, now: datetime | None = None) -> None:
    index["generated_at"] = _now(now)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(index, indent=1, sort_keys=True, ensure_ascii=False) + "\n",
                    encoding="utf-8")


def apply_policy(record: dict) -> dict:
    rec = dict(record)
    if rec.get("license_class") == "unknown":
        rec["description"] = None
    if rec.get("description") and len(rec["description"]) > 600:
        rec["description"] = rec["description"][:597] + "..."
    return rec


def upsert(index: dict, record: dict, now: datetime | None = None) -> str:
    """Insert or update a record. Returns 'new', 'changed' or 'unchanged'."""
    rec = apply_policy(record)
    stamp = _now(now)
    sha = rec["version"]["blob_sha"]
    old = index["skills"].get(rec["id"])
    rec["indexed_at"] = stamp
    if old is None:
        rec["history"] = [{"blob_sha": sha, "seen_at": stamp}]
        index["skills"][rec["id"]] = rec
        return "new"
    history = old.get("history", [])
    if history and history[-1]["blob_sha"] == sha:
        rec["history"] = history
        for key in ("trust", "approval", "requires_approval"):  # keep human review
            if key in old:
                rec[key] = old[key]
        index["skills"][rec["id"]] = rec
        return "unchanged"
    rec["history"] = history + [{"blob_sha": sha, "seen_at": stamp}]
    index["skills"][rec["id"]] = rec  # new content: back to untrusted
    return "changed"


def approve(index: dict, skill_id: str, reviewer: str, note: str, now: datetime | None = None) -> dict:
    rec = index["skills"].get(skill_id)
    if rec is None:
        raise KeyError(f"unknown skill id: {skill_id}")
    if rec["security"]["risk"] == "blocked":
        raise PermissionError("blocked skills cannot be approved; the source must be fixed first")
    if not reviewer.strip():
        raise ValueError("reviewer name is required")
    rec["trust"] = "approved"
    rec["requires_approval"] = False
    rec["approval"] = {"reviewer": reviewer.strip(), "note": note,
                       "blob_sha": rec["version"]["blob_sha"], "at": _now(now)}
    return rec
