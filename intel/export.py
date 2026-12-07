"""Export one inspected skill as a ZIP for manual upload (Claude.ai, ChatGPT).

    python3 -m intel export https://github.com/OWNER/REPO/tree/main/skills/NAME [--out DIR]

The ZIP holds one top folder named exactly like the skill's `name`, with the
exact bytes that were inspected, and nothing else. The Trust Report is saved
next to it. Uploading is always manual: see docs/EXPORT.md.

Rules (fail closed):
- BLOCKED skills are never exported.
- NEEDS_REVIEW skills are exported only with --accept-review, after you read the report.
- Skills with files that could not be scanned are never exported: those files
  were not inspected, and leaving them out would change the skill.
- An existing file is never overwritten.

Exit codes: 0 exported, 1 needs --accept-review, 2 blocked, 3 refused or error.
"""

from __future__ import annotations

import json
import posixpath
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from . import analyze
from . import inspect as inspector

FIXED_TIME = (1980, 1, 1, 0, 0, 0)  # same input → byte-identical ZIP


class ExportRefused(RuntimeError):
    def __init__(self, message: str, code: int = 3):
        super().__init__(message)
        self.code = code


def _safe_member(rel: str) -> str:
    parts = rel.split("/")
    if (not rel or rel.startswith("/") or "\\" in rel or any(p in ("", ".", "..") for p in parts)):
        raise ExportRefused(f"unsafe file path in skill: {rel!r}")
    return rel


def plan(raw, report: dict, accept_review: bool = False) -> tuple[str, dict]:
    """Check the rules. Returns (folder name, {relative path: bytes}) or raises ExportRefused."""
    verdict = report["verdict"]
    if verdict == "BLOCKED":
        raise ExportRefused("BLOCKED: this skill has blocking security findings and cannot be exported.", 2)
    if not report["coverage"]["complete"]:
        missing = ", ".join(sorted(report["coverage"]["unscanned"]))
        raise ExportRefused(f"not every file could be scanned ({missing}); exporting it would include "
                            "uninspected files or change the skill, so it is refused.", 3)
    if verdict == "NEEDS_REVIEW" and not accept_review:
        raise ExportRefused("NEEDS_REVIEW: read the Trust Report, then run again with --accept-review "
                            "if you still want to export it.", 1)
    if not report["quality"]["spec"]["compliant"]:
        raise ExportRefused("the skill does not follow the Agent Skills format: "
                            + "; ".join(report["quality"]["spec"]["issues"]), 3)
    name = report["skill"]["name"]
    if not analyze._gates.NAME_RE.match(name or ""):
        raise ExportRefused(f"invalid skill name: {name!r}", 3)
    files = {"SKILL.md": raw.skill_md.encode("utf-8")}
    for rel, text in raw.texts.items():
        files[_safe_member(rel)] = text.encode("utf-8")
    listed = set(raw.listing)
    if set(files) != listed:
        raise ExportRefused("the files to export do not match the inspected file list", 3)
    return name, files


def write_zip(path: Path, name: str, files: dict) -> None:
    with open(path, "xb") as fh:  # never overwrite
        with zipfile.ZipFile(fh, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for rel in sorted(files):
                info = zipfile.ZipInfo(posixpath.join(name, rel), date_time=FIXED_TIME)
                info.external_attr = (0o100644 & 0xFFFF) << 16  # regular file, never executable
                info.compress_type = zipfile.ZIP_DEFLATED
                zf.writestr(info, files[rel])


def export(target: str, out_dir: Path, client=None, accept_review: bool = False,
           now: datetime | None = None) -> dict:
    """Inspect, check the rules, write <name>-<commit>.zip and its Trust Report. Returns paths."""
    now = now or datetime.now(timezone.utc)
    raw = inspector.fetch_skill(target, client)
    report = inspector.build_report(raw, now)
    name, files = plan(raw, report, accept_review)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = f"{name}-{raw.commit[:12] if raw.commit else 'local'}"
    zip_path, report_path = out_dir / f"{stem}.zip", out_dir / f"{stem}.trust-report.json"
    for p in (zip_path, report_path):
        if p.exists():
            raise ExportRefused(f"{p} already exists; not overwriting it.", 3)
    write_zip(zip_path, name, files)
    with open(report_path, "x", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    return {"zip": zip_path, "report": report_path, "name": name, "verdict": report["verdict"],
            "files": len(files)}
