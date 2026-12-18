"""Hallucination detection, unsupported claim flagging & citation integrity validation.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.phase7_contracts import DeterministicWorkbenchAdapter

EV_TAG_RE = re.compile(r"\b(EV-[A-Z0-9_-]{3,40})\b")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")


@dataclass(frozen=True)
class UnsupportedClaim:
    """Single factual sentence lacking valid EV-* provenance."""

    sentence: str
    reason: str
    cited_ids: tuple[str, ...]


@dataclass(frozen=True)
class ClaimAuditReport:
    """Summary of claim-grounding verification over an AI-generated summary/draft."""

    case_id: str
    total_sentences: int
    supported_sentences: int
    unsupported_claims: tuple[UnsupportedClaim, ...]
    missing_evidence_ids: tuple[str, ...]
    passed: bool


def audit_generated_claims(
    db: IntelligenceDatabase,
    *,
    case_id: str,
    generated_text: str,
) -> ClaimAuditReport:
    """Check every sentence in AI output for valid EV-* citations inside `case_id`."""
    adapter = DeterministicWorkbenchAdapter(db)
    sentences = [s.strip() for s in SENTENCE_SPLIT_RE.split(generated_text.strip()) if s.strip()]
    if not sentences:
        return ClaimAuditReport(
            case_id=case_id,
            total_sentences=0,
            supported_sentences=0,
            unsupported_claims=(),
            missing_evidence_ids=(),
            passed=False,
        )

    all_cited = sorted(set(EV_TAG_RE.findall(generated_text)))
    cit_check = adapter.validate_citations(case_id, all_cited)
    raw_missing = cit_check.get("missing_evidence_ids", [])
    missing_global = {str(x) for x in raw_missing} if isinstance(raw_missing, list) else set()

    unsupported: list[UnsupportedClaim] = []
    supported_count = 0
    for sent in sentences:
        tags = tuple(sorted(set(EV_TAG_RE.findall(sent))))
        # Allow explicit honest abstention sentences without fake citations
        if "insufficient" in sent.lower() and "evidence" in sent.lower():
            supported_count += 1
            continue
        if not tags:
            unsupported.append(
                UnsupportedClaim(
                    sentence=sent,
                    reason="missing_ev_citation",
                    cited_ids=(),
                )
            )
            continue
        bad_tags = [t for t in tags if t in missing_global]
        if bad_tags:
            unsupported.append(
                UnsupportedClaim(
                    sentence=sent,
                    reason=f"fabricated_or_cross_case_ev:{','.join(bad_tags)}",
                    cited_ids=tags,
                )
            )
            continue
        supported_count += 1

    passed = len(unsupported) == 0 and len(missing_global) == 0
    return ClaimAuditReport(
        case_id=case_id,
        total_sentences=len(sentences),
        supported_sentences=supported_count,
        unsupported_claims=tuple(unsupported),
        missing_evidence_ids=tuple(sorted(missing_global)),
        passed=passed,
    )
