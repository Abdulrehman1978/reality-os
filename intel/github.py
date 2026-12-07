"""GitHub discovery service: find public repositories that contain SKILL.md files.

Uses only the official REST API (api.github.com) and raw file hosting
(raw.githubusercontent.com). Read-only. Respects rate limits. Never executes
anything it downloads: files are returned as text for static analysis.

Set GITHUB_TOKEN in the environment for higher rate limits (optional). The
token is sent only to api.github.com and is never logged or stored.
"""

from __future__ import annotations

import hashlib
import json
import os
import posixpath
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import Callable

API = "https://api.github.com"
RAW = "https://raw.githubusercontent.com"
USER_AGENT = "reality-os-intel/0.1"
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
SCRIPT_EXT = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".rb", ".ps1", ".pl"}
DEP_FILES = {"requirements.txt", "package.json", "pyproject.toml", "Gemfile", "go.mod"}
MAX_SKILL_MD_BYTES = 200_000
MAX_TEXT_BYTES = 100_000
MAX_TEXTS_PER_SKILL = 12

# transport(url, headers) -> (status, headers, body). Injected in tests.
Transport = Callable[[str, dict], "tuple[int, dict, bytes]"]


class RateLimited(RuntimeError):
    """The API rate limit is exhausted and the reset is too far away to wait for."""


class DiscoveryError(RuntimeError):
    pass


@dataclass
class RawSkill:
    source: str
    repo: str
    owner: str
    branch: str
    path: str  # skill directory inside the repo ("" for repo root)
    skill_md: str
    blob_sha: str
    files: list = field(default_factory=list)  # paths relative to the skill directory
    texts: dict = field(default_factory=dict)  # scripts and dependency files (rel path -> text)
    repo_meta: dict = field(default_factory=dict)
    warnings: list = field(default_factory=list)
    commit: str = ""  # the one commit SHA every file of this skill was read from

    @property
    def id(self) -> str:
        return f"{self.source}:{self.repo}:{self.path}"

    @property
    def url(self) -> str:
        suffix = f"/tree/{self.branch}/{self.path}" if self.path else ""
        return f"https://github.com/{self.repo}{suffix}"

    @property
    def pinned_url(self) -> str:
        """Link to exactly the version that was analyzed."""
        if not self.commit:
            return self.url
        suffix = f"/{self.path}" if self.path else ""
        return f"https://github.com/{self.repo}/tree/{self.commit}{suffix}"


def git_blob_sha(data: bytes) -> str:
    """The SHA-1 Git uses to name a file's content (a "blob")."""
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def urllib_transport(url: str, headers: dict) -> "tuple[int, dict, bytes]":
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, {k.lower(): v for k, v in resp.headers.items()}, resp.read()
    except urllib.error.HTTPError as err:
        return err.code, {k.lower(): v for k, v in err.headers.items()}, err.read()


class GitHubClient:
    def __init__(self, transport: Transport | None = None, token: str | None = None,
                 min_interval: float = 1.0, max_wait: float = 90.0,
                 sleep: Callable[[float], None] = time.sleep,
                 clock: Callable[[], float] = time.time):
        self.transport = transport or urllib_transport
        self.token = token if token is not None else os.environ.get("GITHUB_TOKEN")
        self.min_interval = min_interval
        self.max_wait = max_wait
        self.sleep = sleep
        self.clock = clock
        self._last_api_call = float("-inf")  # first call never waits
        self.api_calls = 0

    # -- HTTP ---------------------------------------------------------------
    def _api(self, path: str, params: dict | None = None) -> dict:
        url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
        headers = {"Accept": "application/vnd.github+json",
                   "X-GitHub-Api-Version": "2022-11-28", "User-Agent": USER_AGENT}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        for attempt in range(3):
            wait = self._last_api_call + self.min_interval - self.clock()
            if wait > 0:
                self.sleep(wait)
            self._last_api_call = self.clock()
            self.api_calls += 1
            status, hdrs, body = self.transport(url, headers)
            if status in (403, 429) and self._rate_limited(hdrs):
                self._wait_for_reset(hdrs)
                continue
            if status == 200:
                remaining = hdrs.get("x-ratelimit-remaining")
                if remaining is not None and remaining.isdigit() and int(remaining) == 0:
                    self._wait_for_reset(hdrs)  # pause before the *next* call
                return json.loads(body.decode("utf-8"))
            raise DiscoveryError(f"GitHub API {status} for {path}")
        raise RateLimited(f"rate limited repeatedly for {path}")

    @staticmethod
    def _rate_limited(hdrs: dict) -> bool:
        return hdrs.get("x-ratelimit-remaining") == "0" or "retry-after" in hdrs

    def _wait_for_reset(self, hdrs: dict) -> None:
        if "retry-after" in hdrs and hdrs["retry-after"].isdigit():
            wait = float(hdrs["retry-after"])
        else:
            reset = hdrs.get("x-ratelimit-reset", "")
            wait = (float(reset) - self.clock() + 1) if reset.isdigit() else self.max_wait + 1
        if wait > self.max_wait:
            raise RateLimited(f"GitHub rate limit reached; resets in {int(wait)}s. "
                              "Try later or set GITHUB_TOKEN.")
        self.sleep(max(wait, 0))

    def _raw(self, repo: str, commit: str, path: str, limit: int,
             expected_sha: str | None = None) -> str | None:
        """Download one file at an exact commit.

        Returns None if the download fails, is too large, is not UTF-8, or does
        not match the blob SHA listed in that commit's tree.
        """
        if not SHA_RE.match(commit):
            raise DiscoveryError(f"refusing to fetch {path!r}: not a commit SHA: {commit!r}")
        url = f"{RAW}/{repo}/{commit}/{urllib.parse.quote(path)}"
        status, _, body = self.transport(url, {"User-Agent": USER_AGENT})
        if status != 200 or len(body) > limit:
            return None
        if expected_sha and git_blob_sha(body) != expected_sha:
            return None
        try:
            return body.decode("utf-8")
        except UnicodeDecodeError:
            return None

    def resolve_commit(self, full_name: str, ref: str) -> tuple[str, str]:
        """Turn a branch, tag or SHA into (commit SHA, tree SHA), once per scan."""
        data = self._api(f"/repos/{full_name}/commits/{urllib.parse.quote(ref, safe='')}")
        commit = data.get("sha", "")
        tree = ((data.get("commit") or {}).get("tree") or {}).get("sha", "")
        if not SHA_RE.match(commit) or not SHA_RE.match(tree):
            raise DiscoveryError(f"could not resolve {ref!r} in {full_name} to a commit")
        return commit, tree

    # -- discovery ----------------------------------------------------------
    def search_repos(self, query: str, max_repos: int) -> list[dict]:
        data = self._api("/search/repositories",
                         {"q": query, "sort": "stars", "order": "desc",
                          "per_page": max(1, min(max_repos, 100))})
        return data.get("items", [])[:max_repos]

    def repo(self, full_name: str) -> dict:
        _check_repo(full_name)
        return self._api(f"/repos/{full_name}")

    def skills_in_repo(self, repo: dict, max_skills: int = 50) -> list[RawSkill]:
        full = repo["full_name"]
        _check_repo(full)
        branch = repo.get("default_branch") or "main"
        # Pin everything to one commit: a push during the scan cannot mix versions.
        commit, tree_sha = self.resolve_commit(full, branch)
        tree = self._api(f"/repos/{full}/git/trees/{tree_sha}", {"recursive": "1"})
        blobs = {e["path"]: e for e in tree.get("tree", []) if e.get("type") == "blob"}
        meta = {
            "license": ((repo.get("license") or {}).get("spdx_id")) or None,
            "stars": repo.get("stargazers_count", 0),
            "pushed_at": repo.get("pushed_at"),
            "archived": bool(repo.get("archived")),
            "html_url": repo.get("html_url"),
        }
        repo_warnings = ["tree truncated by GitHub; some skills may be missing"] if tree.get("truncated") else []
        out = []
        skill_paths = sorted(p for p in blobs if posixpath.basename(p) == "SKILL.md")
        for md_path in skill_paths[:max_skills]:
            entry = blobs[md_path]
            if entry.get("size", 0) > MAX_SKILL_MD_BYTES:
                continue
            text = self._raw(full, commit, md_path, MAX_SKILL_MD_BYTES, entry.get("sha"))
            if text is None:
                continue
            skill_dir = posixpath.dirname(md_path)
            prefix = skill_dir + "/" if skill_dir else ""
            files = sorted(p[len(prefix):] for p in blobs
                           if p.startswith(prefix) and p != md_path)[:500]
            raw = RawSkill(source="github", repo=full, owner=full.split("/")[0], branch=branch,
                           path=skill_dir, skill_md=text, blob_sha=entry.get("sha", ""),
                           files=files, repo_meta=meta, warnings=list(repo_warnings),
                           commit=commit)
            for rel in files:
                if len(raw.texts) >= MAX_TEXTS_PER_SKILL:
                    raw.warnings.append("more script files than analyzed")
                    break
                is_script = rel.startswith("scripts/") and posixpath.splitext(rel)[1] in SCRIPT_EXT
                if not (is_script or posixpath.basename(rel) in DEP_FILES):
                    continue
                if blobs[prefix + rel].get("size", 0) > MAX_TEXT_BYTES:
                    raw.warnings.append(f"{rel} too large to analyze")
                    continue
                body = self._raw(full, commit, prefix + rel, MAX_TEXT_BYTES,
                                 blobs[prefix + rel].get("sha"))
                if body is not None:
                    raw.texts[rel] = body
                else:
                    raw.warnings.append(f"{rel} could not be fetched or did not match the commit")
            out.append(raw)
        return out

    def discover(self, query: str, max_repos: int = 5, max_skills: int = 50) -> list[RawSkill]:
        skills: list[RawSkill] = []
        for repo in self.search_repos(query, max_repos):
            try:
                skills.extend(self.skills_in_repo(repo, max_skills))
            except DiscoveryError:
                continue  # one broken repo must not stop the run
        return skills


def _check_repo(full_name: str) -> None:
    if not REPO_RE.match(full_name or "") or ".." in full_name:
        raise DiscoveryError(f"invalid repository name: {full_name!r}")
