"""Composer service: choose and order indexed skills for a user's request.

Composites only *reference* skills (source URL + content hash). Third-party
files are never copied or merged (ADR-0010). Blocked skills are never used;
risky skills are used only after a recorded human approval.
"""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from .analyze import STAGES, tokens

# Known multi-part jobs. Expansion terms describe the parts of the job, so the
# composer can look for one skill per part. Heuristic; extend with care.
INTENTS = {
    r"\b(start|form|launch|open|incorporate|register)\w*\b.*\b(business|company|startup|llc)\b": (
        "business formation",
        ["market", "research", "competitor", "financial", "forecast", "budget", "legal",
         "registration", "compliance", "risk", "assessment", "business", "plan", "strategy"]),
    r"\b(write|publish|submit)\w*\b.*\b(paper|thesis|article)\b": (
        "research publication",
        ["literature", "research", "citation", "analysis", "data", "writing", "review", "proofread"]),
    r"\b(build|ship|launch)\w*\b.*\b(app|website|web site|product)\b": (
        "software delivery",
        ["requirements", "design", "code", "test", "review", "deploy", "security"]),
}
MAX_STEPS = 8


def _expand(request: str) -> tuple[set, str | None]:
    terms = set(tokens(request))
    for pattern, (label, extra) in INTENTS.items():
        if re.search(pattern, request, re.I):
            return terms | set(extra), label
    return terms, None


def _eligibility(rec: dict) -> str | None:
    if rec["security"]["risk"] == "blocked":
        return "blocked by security analysis"
    if rec.get("requires_approval") and rec.get("trust") != "approved":
        return "needs human approval (high security risk or files not scanned)"
    if rec.get("maintenance") == "archived":
        return "repository archived"
    return None


def compose(request: str, index: dict, edges: list[dict], max_steps: int = MAX_STEPS) -> dict:
    wanted, intent = _expand(request)
    duplicates = {(e["a"], e["b"]) for e in edges if e["kind"] == "duplicate"}
    duplicates |= {(b, a) for a, b in duplicates}
    candidates, excluded = [], []
    for rec in index["skills"].values():
        match = wanted & set(rec["terms"])
        if len(match) < 2:
            continue
        reason = _eligibility(rec)
        if reason:
            excluded.append({"skill_id": rec["id"], "name": rec["name"], "reason": reason,
                             "matched": sorted(match)})
            continue
        candidates.append((rec, match))

    chosen: list[tuple[dict, set, set]] = []
    covered: set = set()
    while len(chosen) < max_steps:
        best, best_key = None, None
        for rec, match in candidates:
            if any(rec["id"] == c[0]["id"] or (rec["id"], c[0]["id"]) in duplicates
                   or rec["name"] == c[0]["name"] for c in chosen):
                continue
            gain = match - covered
            if not gain:
                continue
            key = (len(gain), rec["quality"]["score"], rec.get("stars", 0), rec["id"])
            if best_key is None or key > best_key:
                best, best_key = (rec, match, gain), key
        if best is None:
            break
        chosen.append(best)
        covered |= best[2]

    order = sorted(chosen, key=lambda c: (STAGES.index(c[0]["stage"]), -len(c[1]), c[0]["id"]))
    ids = [c[0]["id"] for c in order]
    for e in edges:  # a depends on b -> b runs first
        if e["kind"] == "depends" and e["a"] in ids and e["b"] in ids:
            ia, ib = ids.index(e["a"]), ids.index(e["b"])
            if ib > ia:
                order.insert(ia, order.pop(ib))
                ids.insert(ia, ids.pop(ib))

    steps = []
    for n, (rec, match, gain) in enumerate(order, 1):
        steps.append({
            "order": n, "skill_id": rec["id"], "name": rec["name"], "url": rec["url"],
            "author": rec["author"], "license": rec["license"], "blob_sha": rec["version"]["blob_sha"],
            "stage": rec["stage"], "category": rec["category"],
            "why": (f"matches {', '.join(sorted(match))}; adds {', '.join(sorted(gain))}; "
                    f"'{rec['stage']}' stage; quality {rec['quality']['score']}/100 (heuristic)"),
            "risk": rec["security"]["risk"], "trust": rec.get("trust", "untrusted"),
        })
    return {
        "request": request, "intent": intent, "steps": steps,
        "gaps": sorted(wanted - covered),
        "excluded": sorted(excluded, key=lambda x: x["skill_id"])[:20],
        "notes": ["Install each skill from its source URL; this composite does not contain their files.",
                  "All third-party skills are untrusted unless trust is 'approved'.",
                  "Selection and order are heuristic; review before use."],
    }


def _slug(text: str) -> str:
    words = re.findall(r"[a-z0-9]+", text.lower())[:6]
    digest = hashlib.sha256(text.strip().lower().encode()).hexdigest()[:8]
    return "-".join(words + [digest])


def save_composite(composite: dict, root: Path, now: datetime | None = None) -> Path:
    """Write a new version only when the selection changed. Returns the file path."""
    cid = _slug(composite["request"])
    folder = root / cid
    folder.mkdir(parents=True, exist_ok=True)
    signature = [(s["skill_id"], s["blob_sha"]) for s in composite["steps"]]
    versions = sorted((tuple(int(x) for x in p.stem.split(".")), p) for p in folder.glob("*.json"))
    if versions:
        last_v, last_p = versions[-1]
        last = json.loads(last_p.read_text(encoding="utf-8"))
        if [(s["skill_id"], s["blob_sha"]) for s in last["steps"]] == signature:
            return last_p
        new_v = (last_v[0], last_v[1] + 1, 0)
    else:
        new_v = (1, 0, 0)
    version = ".".join(map(str, new_v))
    doc = {"id": cid, "version": version,
           "created_at": (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ"),
           **composite}
    path = folder / f"{version}.json"
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path
