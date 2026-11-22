"""Knowledge graph service: relationships between indexed skills.

Edge kinds (heuristic, labeled with the reason they were created):
  duplicate      identical SKILL.md content, or very similar terms in the same category
  complementary  related terms, same stage — they cover different parts of one job
  workflow       related terms, different stages — directed from earlier to later stage
  depends        skill A's instructions name skill B
  conflict       related skills with opposite directives ("always X" vs "never X")
"""

from __future__ import annotations

from collections import defaultdict
from itertools import combinations

from .analyze import STAGES

DUPLICATE_AT = 0.6
RELATED_AT = 0.12


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0


def _candidate_pairs(records: list[dict]) -> set[tuple[int, int]]:
    """Only compare skills that share at least two terms (keeps this near-linear)."""
    postings = defaultdict(list)
    for i, r in enumerate(records):
        for t in set(r.get("terms", [])):
            postings[t].append(i)
    shared = defaultdict(int)
    for ids in postings.values():
        if len(ids) > 200:  # very common term: not informative
            continue
        for a, b in combinations(ids, 2):
            shared[(a, b)] += 1
    pairs = {p for p, n in shared.items() if n >= 2}
    by_sha = defaultdict(list)
    for i, r in enumerate(records):
        by_sha[r["version"]["blob_sha"]].append(i)
    for ids in by_sha.values():
        pairs.update(combinations(ids, 2))
    return pairs


def build_edges(index: dict) -> list[dict]:
    records = sorted(index["skills"].values(), key=lambda r: r["id"])
    by_name = defaultdict(list)
    for r in records:
        by_name[r["name"]].append(r)
    edges: list[dict] = []

    def add(a, b, kind, score, reason):
        edges.append({"a": a["id"], "b": b["id"], "kind": kind,
                      "score": round(score, 3), "reason": reason})

    for i, j in sorted(_candidate_pairs(records)):
        a, b = records[i], records[j]
        sa, sb = set(a["terms"]), set(b["terms"])
        sim = jaccard(sa, sb)
        if a["version"]["blob_sha"] and a["version"]["blob_sha"] == b["version"]["blob_sha"]:
            add(a, b, "duplicate", 1.0, "identical SKILL.md content")
            continue
        if sim >= DUPLICATE_AT and a["category"] == b["category"]:
            add(a, b, "duplicate", sim, f"{sim:.0%} shared terms, same category '{a['category']}'")
            continue
        if sim >= RELATED_AT:
            common = ", ".join(sorted(sa & sb)[:5])
            if a["stage"] == b["stage"]:
                add(a, b, "complementary", sim, f"related ({common}); both '{a['stage']}' stage")
            else:
                first, second = sorted((a, b), key=lambda r: STAGES.index(r["stage"]))
                add(first, second, "workflow", sim,
                    f"related ({common}); '{first['stage']}' feeds '{second['stage']}'")

    # Conflicts: opposite directives ("always X" / "never X") between skills that
    # could be used together (same category or at least one shared term).
    polarity = defaultdict(lambda: {"+": set(), "-": set()})
    for i, r in enumerate(records):
        for sign, phrase in r.get("directives", []):
            if phrase:
                polarity[phrase][sign].add(i)
    clashes = defaultdict(set)
    for phrase, sides in polarity.items():
        for i in sides["+"]:
            for j in sides["-"]:
                if i != j:
                    clashes[(min(i, j), max(i, j))].add(phrase)
    for (i, j), phrases in sorted(clashes.items()):
        a, b = records[i], records[j]
        ta, tb = set(a["terms"]), set(b["terms"])
        sim = jaccard(ta, tb)
        if a["category"] == b["category"] or ta & tb:
            add(a, b, "conflict", sim, f"opposite directives on: {', '.join(sorted(phrases)[:3])}")

    for r in records:
        for mention in r.get("dependencies", {}).get("skills", []):
            for target in by_name.get(mention, []):
                if target["id"] != r["id"]:
                    add(r, target, "depends", 1.0, f"instructions name the '{mention}' skill")
    return edges
