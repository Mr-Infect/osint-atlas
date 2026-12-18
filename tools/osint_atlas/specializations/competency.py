"""Internal 5-level Competency Framework and 100-point Portfolio Scoring Engine.

Important Educational Boundary: Levels 1-5 and performance bands are strictly
internal educational metrics for OSINT-ATLAS self-paced learning and must NEVER
be represented as externally accredited certifications or industry standards.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

from dataclasses import dataclass

SPECIALIZATION_IDS: tuple[str, ...] = (
    "CTI",
    "DARKINT",
    "GEOINT",
    "FININT",
    "DFIR-OSINT",
    "CYBER-INT",
    "HR-INT",
    "AI-INT",
    "INFO-INT",
    "TECH-INT",
)


@dataclass(frozen=True)
class CompetencyLevelSpec:
    """Definition for one internal OSINT-ATLAS educational competency tier."""

    level: int
    name: str
    summary: str
    knowledge_requirements: str
    practical_requirements: str
    required_evidence: str
    assessment_criteria: str
    common_failures: str
    remediation: str


COMPETENCY_LEVELS: tuple[CompetencyLevelSpec, ...] = (
    CompetencyLevelSpec(
        level=1,
        name="LEVEL 1 — FOUNDATION",
        summary="Understands concepts, terminology, ethics, and core investigative principles.",
        knowledge_requirements=(
            "Terminology, collection boundaries, provenance basics, legal limits."
        ),
        practical_requirements="Pass foundational quiz items (>=80%) and basic CLI checks.",
        required_evidence="Completed orientation quiz and signed scope acknowledgment.",
        assessment_criteria="Accurate distinction between raw data, observation, and inference.",
        common_failures="Treating claims as verified evidence; ignoring TLP/privacy scope.",
        remediation="Review Modules 01–02 and specialization lessons 01–02.",
    ),
    CompetencyLevelSpec(
        level=2,
        name="LEVEL 2 — PRACTITIONER",
        summary="Executes documented SOPs and interprets standard tool outputs accurately.",
        knowledge_requirements=(
            "SOP checklists, tool limitations, deterministic vs heuristic outputs."
        ),
        practical_requirements="Complete >=2 domain labs passing automated `verify.py` checks.",
        required_evidence="Passing lab execution outputs + SHA-256 evidence manifests.",
        assessment_criteria="Correct command flags and non-fabricated output interpretation.",
        common_failures="Confusing shared indicators or tool scores with factual proof.",
        remediation="Repeat SOP walkthroughs and lab HINTS checks.",
    ),
    CompetencyLevelSpec(
        level=3,
        name="LEVEL 3 — ANALYST",
        summary="Independently conducts bounded investigations and validates findings cleanly.",
        knowledge_requirements=("Source reliability grading, corroboration, structured reporting."),
        practical_requirements="Pass all 4 specialization labs and >=85% track assessment.",
        required_evidence="Citation-verified investigation summary citing primary EV-* records.",
        assessment_criteria="Zero uncited factual assertions; explicit limitations documented.",
        common_failures="Single-source reliance; missed circular dependency across mirrors.",
        remediation="Practice ACH sensitivity checks and `audit_generated_claims`.",
    ),
    CompetencyLevelSpec(
        level=4,
        name="LEVEL 4 — ADVANCED ANALYST",
        summary="Handles contradictory evidence, noisy large datasets, and uncertain conclusions.",
        knowledge_requirements=(
            "Competing hypotheses, calibration, adversary deception detection."
        ),
        practical_requirements="Resolve ambiguous case studies and pass adversarial labs.",
        required_evidence="Completed ACH matrix + uncertainty-calibrated analytical brief.",
        assessment_criteria="Explains alternative hypotheses honestly without overclaiming.",
        common_failures="Anchoring on early claims; failing to downgrade circular reporting.",
        remediation="Re-work domain case studies and adversarial falsification drills.",
    ),
    CompetencyLevelSpec(
        level=5,
        name="LEVEL 5 — INTELLIGENCE ENGINEER",
        summary="Develops, evaluates, hardens, and maintains intelligence processing pipelines.",
        knowledge_requirements=(
            "Database/CAS architecture, security boundaries, evaluation, automation."
        ),
        practical_requirements="Score >=85/100 on the 100-pt Specialization Portfolio Project.",
        required_evidence="Reproducible CLI/Workbench artifacts + passing automated tests.",
        assessment_criteria="Clean modular engineering, security guardrails, and honest metrics.",
        common_failures="Cross-case leaks, hardcoded claims, or unverified tool mutations.",
        remediation="Audit implementation against Phase 6/7 contracts and pytest suites.",
    ),
)

PORTFOLIO_RUBRIC_WEIGHTS: dict[str, int] = {
    "intelligence_planning": 10,
    "technical_methodology": 15,
    "tool_selection": 10,
    "evidence_integrity": 10,
    "implementation_quality": 15,
    "analytical_reasoning": 15,
    "validation_and_uncertainty": 10,
    "professional_reporting": 10,
    "reproducibility": 5,
}

PERFORMANCE_BANDS: tuple[tuple[int, int, str], ...] = (
    (0, 49, "Insufficient demonstrated competence"),
    (50, 69, "Developing competence"),
    (70, 84, "Practitioner-level performance"),
    (85, 94, "Advanced performance"),
    (95, 100, "Exceptional performance on the defined project"),
)


def score_portfolio_rubric(scores: dict[str, int]) -> tuple[int, str]:
    """Validate category bounds summing up to 100 and classify internal performance band."""
    total = 0
    for key, max_pts in PORTFOLIO_RUBRIC_WEIGHTS.items():
        val = int(scores.get(key, 0))
        if val < 0 or val > max_pts:
            raise ValueError(f"Rubric category '{key}' must be between 0 and {max_pts}, got {val}")
        total += val
    for low, high, label in PERFORMANCE_BANDS:
        if low <= total <= high:
            return total, label
    return total, "Unclassified"
