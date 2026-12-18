"""Claim and hallucination validation exports.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from osint_atlas.ai.validation.hallucination import (
    ClaimAuditReport,
    UnsupportedClaim,
    audit_generated_claims,
)

__all__ = ["ClaimAuditReport", "UnsupportedClaim", "audit_generated_claims"]
