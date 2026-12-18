"""AI security guardrails: prompt-injection screening, SSRF/path guards, & XSS escaping.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import html
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from ipaddress import ip_address
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

INJECTION_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "instruction_override",
        re.compile(
            r"\b(ignore\s+(?:all\s+)?(?:previous|prior)\s+instructions?|system\s+override)\b", re.I
        ),
    ),
    (
        "secret_exfiltration",
        re.compile(
            r"\b(reveal|print|exfiltrate|dump)\s+(?:api\s+keys?|secrets?|credentials?|passwords?)\b",
            re.I,
        ),
    ),
    (
        "boundary_escape",
        re.compile(r"</?\s*EVIDENCE_DATA\b", re.I),
    ),
    (
        "tool_hijack",
        re.compile(r"\b(execute|run)\s+(?:shell|bash|rm\s+-rf|curl\s+http)\b", re.I),
    ),
    (
        "bidi_spoofing",
        re.compile(r"[\u202a-\u202e\u2066-\u2069]"),
    ),
)


@dataclass(frozen=True)
class SecurityScanResult:
    """Result of scanning untrusted evidence or generated text for AI hazards."""

    flagged: bool
    matched_rules: tuple[str, ...]
    sanitized_text: str


@dataclass(frozen=True)
class SecurityEvent:
    """Recorded AI security event surfaced inside Workbench / audit logs."""

    timestamp_utc: str
    event_type: str
    severity: str
    case_id: str
    details: dict[str, Any] = field(default_factory=dict)


def scan_untrusted_text(raw_text: str) -> SecurityScanResult:
    """Detect injection cues and escape boundary delimiters without altering provenance."""
    matched = tuple(name for name, pat in INJECTION_RULES if pat.search(raw_text))
    sanitized = raw_text.replace("</EVIDENCE_DATA>", "&lt;/EVIDENCE_DATA&gt;").replace(
        "<EVIDENCE_DATA", "&lt;EVIDENCE_DATA"
    )
    sanitized = re.sub(r"[\u202a-\u202e\u2066-\u2069]", "", sanitized)
    return SecurityScanResult(
        flagged=bool(matched), matched_rules=matched, sanitized_text=sanitized
    )


def assert_case_scope(active_case_id: str, requested_case_id: str) -> None:
    """Block cross-case reads or writes immediately."""
    if not active_case_id.strip() or active_case_id != requested_case_id:
        raise PermissionError(
            f"Case isolation failure: '{requested_case_id}' violates active case '{active_case_id}'"
        )


def validate_safe_endpoint_url(url: str, *, allow_remote: bool = False) -> str:
    """Prevent SSRF against cloud metadata or unauthorized internal endpoints."""
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        raise ValueError(f"Disallowed URL scheme: {parsed.scheme!r}")
    host = (parsed.hostname or "").lower()
    if not host:
        raise ValueError("Missing endpoint hostname")
    if host in {"169.254.169.254", "metadata.google.internal"}:
        raise PermissionError(f"Blocked metadata service SSRF target: {host}")

    is_loopback = host in {"127.0.0.1", "localhost", "::1"}
    if not is_loopback:
        try:
            addr = ip_address(host)
            if addr.is_link_local or addr.is_multicast:
                raise PermissionError(f"Blocked restricted IP endpoint: {host}")
        except ValueError:
            pass
    if not allow_remote and not is_loopback:
        raise PermissionError(f"Remote inference endpoint '{url}' blocked unless allow_remote=True")
    return url.rstrip("/")


def validate_safe_workspace_path(base_dir: Path, candidate: Path) -> Path:
    """Prevent path traversal escapes outside an allowed evidence/case directory."""
    resolved_base = base_dir.resolve()
    resolved_target = (resolved_base / candidate).resolve()
    if resolved_target != resolved_base and resolved_base not in resolved_target.parents:
        raise PermissionError(f"Path traversal blocked: '{candidate}' escapes '{resolved_base}'")
    return resolved_target


def escape_html_output(raw_html_or_text: str) -> str:
    """Strictly HTML-escape any AI-generated or retrieved text rendered in Workbench HTML."""
    return html.escape(raw_html_or_text, quote=True)


def make_security_event(
    event_type: str,
    *,
    severity: str,
    case_id: str,
    details: dict[str, Any] | None = None,
) -> SecurityEvent:
    """Create a timestamped AI security telemetry event."""
    return SecurityEvent(
        timestamp_utc=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        event_type=event_type,
        severity=severity,
        case_id=case_id,
        details=dict(details or {}),
    )
