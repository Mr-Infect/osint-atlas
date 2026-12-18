"""Local-only structured AI observability & secret-redacting trace logging.

External telemetry exports are strictly disabled by default (`external_telemetry=False`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SECRET_REDACT_RE = re.compile(r"(Bearer\s+[A-Za-z0-9._-]+|sk-[A-Za-z0-9]{12,})", re.I)


@dataclass(frozen=True)
class AITraceSpan:
    """Single audited AI workflow execution span."""

    timestamp_utc: str
    trace_id: str
    component: str
    case_id: str
    model_id: str
    execution_mode: str
    prompt_version: str
    latency_ms: float
    total_tokens: int
    citations: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()
    external_telemetry: bool = False
    metadata: dict[str, Any] = field(default_factory=dict)


class LocalAITraceLogger:
    """Stores redacted local trace spans in memory and optional JSONL file."""

    def __init__(self, log_path: Path | None = None) -> None:
        self.external_telemetry = False  # Enforced off by default
        self.log_path = log_path
        self.spans: list[AITraceSpan] = []

    def record(
        self,
        *,
        trace_id: str,
        component: str,
        case_id: str,
        model_id: str,
        execution_mode: str,
        prompt_version: str,
        latency_ms: float,
        total_tokens: int,
        citations: tuple[str, ...] = (),
        warnings: tuple[str, ...] = (),
        metadata: dict[str, Any] | None = None,
    ) -> AITraceSpan:
        clean_meta = {
            k: SECRET_REDACT_RE.sub("[REDACTED]", str(v))
            for k, v in (metadata or {}).items()
        }
        span = AITraceSpan(
            timestamp_utc=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            trace_id=trace_id,
            component=component,
            case_id=case_id,
            model_id=model_id,
            execution_mode=execution_mode,
            prompt_version=prompt_version,
            latency_ms=round(latency_ms, 2),
            total_tokens=total_tokens,
            citations=citations,
            warnings=warnings,
            external_telemetry=False,
            metadata=clean_meta,
        )
        self.spans.append(span)
        if self.log_path is not None:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            with self.log_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(asdict(span)) + "\n")
        return span
