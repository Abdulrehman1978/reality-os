"""Central network policy: the only module in REALITY OS allowed to open connections.

Every request must be HTTPS to a host on the allowlist. Redirects are checked
against the same allowlist, responses are size-capped, and every request has a
timeout. Adding a host is an architecture decision (see docs/DESIGN-*.md),
never a configuration option. A test fails if any other module imports a
networking API.
"""

from __future__ import annotations

import urllib.error
import urllib.parse
import urllib.request

# Hosts REALITY OS may contact. Keep this list short and reviewed (CODEOWNERS).
ALLOWED_HOSTS = frozenset({
    "api.github.com",             # GitHub REST API (discovery, commits, trees)
    "raw.githubusercontent.com",  # file contents at a pinned commit
})
DEFAULT_TIMEOUT = 30
DEFAULT_MAX_BYTES = 10_000_000


class NetworkPolicyError(RuntimeError):
    """A request or redirect that the network policy does not allow."""


def check_url(url: str, allowed=ALLOWED_HOSTS) -> str:
    """Return the host if the URL is allowed, or raise NetworkPolicyError."""
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != "https":
        raise NetworkPolicyError(f"only https is allowed: {url!r}")
    if parts.username or parts.password or "@" in parts.netloc:
        raise NetworkPolicyError(f"credentials in URLs are not allowed: {url!r}")
    if parts.port not in (None, 443):
        raise NetworkPolicyError(f"non-standard port is not allowed: {url!r}")
    host = (parts.hostname or "").lower().rstrip(".")
    if host not in allowed:
        raise NetworkPolicyError(f"host not on the allowlist: {host!r}")
    return host


class _CheckedRedirects(urllib.request.HTTPRedirectHandler):
    def __init__(self, allowed):
        super().__init__()
        self.allowed = allowed

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl, self.allowed)
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None and urllib.parse.urlsplit(newurl).hostname != urllib.parse.urlsplit(req.full_url).hostname:
            new.remove_header("Authorization")  # never forward credentials to another host
        return new


def fetch(url: str, headers: dict | None = None, *, max_bytes: int = DEFAULT_MAX_BYTES,
          timeout: float = DEFAULT_TIMEOUT, allowed=ALLOWED_HOSTS) -> "tuple[int, dict, bytes]":
    """GET a URL under the policy. Returns (status, lower-case headers, body)."""
    check_url(url, allowed)
    opener = urllib.request.build_opener(_CheckedRedirects(allowed))
    req = urllib.request.Request(url, headers=headers or {})
    try:
        with opener.open(req, timeout=timeout) as resp:
            body = resp.read(max_bytes + 1)
            if len(body) > max_bytes:
                raise NetworkPolicyError(f"response larger than {max_bytes} bytes: {url!r}")
            return resp.status, {k.lower(): v for k, v in resp.headers.items()}, body
    except urllib.error.HTTPError as err:
        return err.code, {k.lower(): v for k, v in err.headers.items()}, err.read(max_bytes)
