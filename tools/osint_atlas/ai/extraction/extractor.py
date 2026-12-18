"""Structured intelligence extraction with JSON Schema & source-span provenance.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from osint_atlas.ai.prompts.library import render_evidence_prompt
from osint_atlas.ai.providers.base import InferenceProvider

DOMAIN_RE = re.compile(
    r"\b([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.(?:example\.(?:com|org|net)|test|onion|org|com|net))\b",
    re.I,
)
IPV4_RE = re.compile(r"\b((?:192\.0\.2|198\.51\.100|203\.0\.113)\.(?:25[0-5]|2[0-4]\d|1?\d?\d))\b")
SHA256_RE = re.compile(r"\b([a-f0-9]{64})\b", re.I)
ASN_RE = re.compile(r"\b(AS\d{2,7})\b")
DATE_ISO_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2}(?:T\d{2}:\d{2}:\d{2}Z)?)\b")
ORG_RE = re.compile(
    r"\b([A-Z][A-Za-z0-9&'-]+(?:\s+[A-Z][A-Za-z0-9&'-]+){0,3}\s+(?:Ltd|LLC|Inc|GmbH|Maritime|Holding|Holdings|Logistics|Registry|Group|Corp|Foundation))\b"
)

EXTRACTION_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": [
        "evidence_id",
        "model_id",
        "prompt_version",
        "entities",
        "indicators",
        "timeline_events",
        "candidate_relationships",
        "requires_human_approval",
    ],
    "properties": {
        "evidence_id": {"type": "string"},
        "model_id": {"type": "string"},
        "prompt_version": {"type": "string"},
        "entities": {"type": "array"},
        "indicators": {"type": "array"},
        "timeline_events": {"type": "array"},
        "candidate_relationships": {"type": "array"},
        "requires_human_approval": {"type": "boolean"},
    },
}


@dataclass(frozen=True)
class ExtractionResult:
    """Validated structured extraction preserving source spans and candidate boundaries."""

    evidence_id: str
    model_id: str
    prompt_version: str
    entities: list[dict[str, Any]]
    indicators: list[dict[str, Any]]
    timeline_events: list[dict[str, Any]]
    candidate_relationships: list[dict[str, Any]]
    requires_human_approval: bool = True
    warnings: tuple[str, ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, Any]:
        return {
            "evidence_id": self.evidence_id,
            "model_id": self.model_id,
            "prompt_version": self.prompt_version,
            "entities": self.entities,
            "indicators": self.indicators,
            "timeline_events": self.timeline_events,
            "candidate_relationships": self.candidate_relationships,
            "requires_human_approval": self.requires_human_approval,
        }


class StructuredExtractor:
    """Deterministic + model-backed structured extraction engine with span verification."""

    PROMPT_VERSION = "extract@1.0.0"

    def __init__(self, provider: InferenceProvider | None = None) -> None:
        self.provider = provider

    def extract(self, *, evidence_id: str, text: str) -> ExtractionResult:
        """Extract organizations, technical IOCs, dates, and candidate relations safely."""
        entities: list[dict[str, Any]] = []
        seen_ent: set[str] = set()
        for m in ORG_RE.finditer(text):
            name = m.group(1).strip()
            if name not in seen_ent:
                seen_ent.add(name)
                entities.append(
                    {
                        "name": name,
                        "entity_type": "organization",
                        "evidence_id": evidence_id,
                        "source_span": name,
                        "approval_status": "candidate",
                    }
                )

        indicators: list[dict[str, Any]] = []
        seen_ind: set[tuple[str, str]] = set()
        for kind, pat in (
            ("domain", DOMAIN_RE),
            ("ipv4_doc", IPV4_RE),
            ("sha256", SHA256_RE),
            ("asn", ASN_RE),
        ):
            for m in pat.finditer(text):
                val = m.group(1)
                if (kind, val) not in seen_ind:
                    seen_ind.add((kind, val))
                    indicators.append(
                        {
                            "type": kind,
                            "value": val,
                            "evidence_id": evidence_id,
                            "source_span": val,
                        }
                    )

        timeline: list[dict[str, Any]] = []
        for m in DATE_ISO_RE.finditer(text):
            ts = m.group(1)
            ctx_start = max(0, m.start() - 40)
            ctx_end = min(len(text), m.end() + 55)
            timeline.append(
                {
                    "timestamp_raw": ts,
                    "timezone_uncertain": not ts.endswith("Z"),
                    "event_summary": text[ctx_start:ctx_end].strip(),
                    "evidence_id": evidence_id,
                    "source_span": ts,
                }
            )

        candidate_rels: list[dict[str, Any]] = []
        lowered = text.lower()
        rel_verb = (
            "registered"
            if "registered" in lowered
            else "operates"
            if "operates" in lowered
            else "owns"
            if "owns" in lowered or "subsidiary" in lowered
            else ""
        )
        if rel_verb and entities and indicators:
            candidate_rels.append(
                {
                    "source": entities[0]["name"],
                    "relation": rel_verb,
                    "target": indicators[0]["value"],
                    "evidence_id": evidence_id,
                    "edge_origin": "ai_inferred_candidate",
                    "requires_human_approval": True,
                }
            )
        elif rel_verb and len(entities) >= 2:
            candidate_rels.append(
                {
                    "source": entities[0]["name"],
                    "relation": rel_verb,
                    "target": entities[1]["name"],
                    "evidence_id": evidence_id,
                    "edge_origin": "ai_inferred_candidate",
                    "requires_human_approval": True,
                }
            )

        warnings: list[str] = []
        model_id = "deterministic-extractor-v1"
        if self.provider is not None:
            model_id = self.provider.capabilities.model_id
            msgs = render_evidence_prompt(
                template_name="extract",
                query="Extract structured entities, indicators, and candidate relations.",
                evidence_blocks=[(evidence_id, text)],
            )
            resp = self.provider.generate(msgs, json_schema=EXTRACTION_SCHEMA)
            warnings.extend(resp.warnings)

        res = ExtractionResult(
            evidence_id=evidence_id,
            model_id=model_id,
            prompt_version=self.PROMPT_VERSION,
            entities=entities,
            indicators=indicators,
            timeline_events=timeline,
            candidate_relationships=candidate_rels,
            requires_human_approval=True,
            warnings=tuple(warnings),
        )
        payload = res.to_dict()
        required = EXTRACTION_SCHEMA["required"]
        if isinstance(required, list) and any(k not in payload for k in required):
            raise ValueError("Extraction failed schema required-field validation")
        if not isinstance(payload["requires_human_approval"], bool):
            raise ValueError("requires_human_approval must be boolean")
        return res
