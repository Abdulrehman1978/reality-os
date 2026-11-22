"""Strict parser for the SKILL.md frontmatter subset REALITY OS allows.

Why our own parser: the toolchain uses only the Python standard library
(ADR-0003), which has no YAML module. REALITY OS restricts frontmatter to a
simple, reviewable subset (ADR-0004):

    key: value                # top-level scalar, optionally "quoted" or 'quoted'
    metadata:                 # the only allowed mapping, one level deep
      key: value

Anything else (lists, multi-line strings, anchors, nesting) is rejected with a
clear error instead of being guessed at.
"""

from __future__ import annotations

import re

KEY_RE = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):(?:\s+(.*))?$")
CHILD_RE = re.compile(r"^  ([A-Za-z][A-Za-z0-9_-]*):\s+(.*)$")


class FrontmatterError(ValueError):
    """Raised when frontmatter is missing or outside the allowed subset."""

    def __init__(self, message: str, line: int | None = None):
        self.line = line
        super().__init__(f"line {line}: {message}" if line else message)


def _scalar(raw: str, line_no: int) -> str:
    value = raw.strip()
    if not value:
        raise FrontmatterError("empty value", line_no)
    if value[0] in "\"'":
        quote = value[0]
        if len(value) < 2 or value[-1] != quote:
            raise FrontmatterError("unterminated quoted string", line_no)
        inner = value[1:-1]
        if quote == '"':
            inner = inner.replace('\\"', '"').replace("\\\\", "\\")
        else:
            inner = inner.replace("''", "'")
        return inner
    if value[0] in "|>[{&*!%@`":
        raise FrontmatterError(
            f"unsupported YAML syntax '{value[0]}' (use a single-line value)", line_no
        )
    if " #" in value:
        value = value.split(" #", 1)[0].rstrip()
    if ": " in value:
        raise FrontmatterError("unquoted value contains ': ' — wrap it in quotes", line_no)
    return value


def parse(text: str) -> tuple[dict, str, int]:
    """Return (fields, body, body_start_line). Raise FrontmatterError on problems."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise FrontmatterError("SKILL.md must start with '---' frontmatter", 1)
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise FrontmatterError("frontmatter is not closed with '---'", 1) from None

    fields: dict = {}
    current_map: dict | None = None
    for idx in range(1, end):
        line_no = idx + 1
        line = lines[idx]
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if "\t" in line:
            raise FrontmatterError("tabs are not allowed in frontmatter", line_no)
        if line.startswith(" "):
            if current_map is None:
                raise FrontmatterError("indented line outside a mapping", line_no)
            m = CHILD_RE.match(line)
            if not m:
                raise FrontmatterError("mapping entries must be '  key: value'", line_no)
            key, raw = m.groups()
            if key in current_map:
                raise FrontmatterError(f"duplicate key '{key}'", line_no)
            current_map[key] = _scalar(raw, line_no)
            continue
        m = KEY_RE.match(line)
        if not m:
            raise FrontmatterError("expected 'key: value'", line_no)
        key, raw = m.groups()
        if key in fields:
            raise FrontmatterError(f"duplicate key '{key}'", line_no)
        if raw is None or not raw.strip():
            if key != "metadata":
                raise FrontmatterError(
                    f"'{key}' has no value (only 'metadata' may be a mapping)", line_no
                )
            current_map = {}
            fields[key] = current_map
        else:
            current_map = None
            fields[key] = _scalar(raw, line_no)

    body = "\n".join(lines[end + 1 :])
    return fields, body, end + 2
