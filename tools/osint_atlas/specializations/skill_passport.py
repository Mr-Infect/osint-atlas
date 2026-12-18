"""ATLAS Professional Skill Passport — Internal Educational Competency Tracker.

Notice: Tracks self-paced learner progress across lessons, laboratories,
assessments, and 100-point portfolio projects strictly as an independent
open-source educational record. Does NOT issue accredited certifications.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from osint_atlas.specializations.competency import (
    COMPETENCY_LEVELS,
    SPECIALIZATION_IDS,
    score_portfolio_rubric,
)

INDEPENDENT_DISCLAIMER = (
    "OSINT-ATLAS is an independent, open-source educational project. This Skill "
    "Passport is an internal self-paced learning log, NOT an accredited credential "
    "or official SANS/GIAC qualification."
)


@dataclass
class SpecializationProgress:
    """Learning telemetry for a single specialization track without sensitive PII."""

    specialization_id: str
    completed_lessons: list[str] = field(default_factory=list)
    verified_labs: list[str] = field(default_factory=list)
    assessment_score_pct: float = 0.0
    practical_tasks_passed: int = 0
    portfolio_scores: dict[str, int] = field(default_factory=dict)
    evidence_refs: list[str] = field(default_factory=list)
    portfolio_refs: list[str] = field(default_factory=list)

    @property
    def portfolio_total(self) -> int:
        if not self.portfolio_scores:
            return 0
        total, _ = score_portfolio_rubric(self.portfolio_scores)
        return total

    @property
    def portfolio_band(self) -> str:
        if not self.portfolio_scores:
            return "Not scored"
        _, band = score_portfolio_rubric(self.portfolio_scores)
        return band

    @property
    def competency_level(self) -> int:
        """Compute earned internal competency level (1-5) from verified milestones."""
        pt = self.portfolio_total
        if (
            pt >= 85
            and len(self.verified_labs) >= 4
            and self.assessment_score_pct >= 85.0
            and len(self.completed_lessons) >= 6
        ):
            return 5
        if len(self.verified_labs) >= 4 and self.assessment_score_pct >= 85.0 and pt >= 70:
            return 4
        if len(self.verified_labs) >= 4 and self.assessment_score_pct >= 80.0:
            return 3
        if len(self.verified_labs) >= 2 and self.assessment_score_pct >= 70.0:
            return 2
        if len(self.completed_lessons) >= 2 or self.assessment_score_pct >= 60.0:
            return 1
        return 0

    def remediation_items(self) -> list[str]:
        gaps: list[str] = []
        if len(self.completed_lessons) < 6:
            gaps.append(f"Complete remaining lessons ({len(self.completed_lessons)}/6).")
        if len(self.verified_labs) < 4:
            gaps.append(f"Execute remaining verified labs ({len(self.verified_labs)}/4).")
        if self.assessment_score_pct < 85.0:
            gaps.append(f"Improve assessment score from {self.assessment_score_pct}% to >=85%.")
        if self.portfolio_total < 85:
            gaps.append(f"Raise portfolio rubric score from {self.portfolio_total}/100 to >=85.")
        return gaps


class AtlasSkillPassport:
    """Container for cross-specialization internal learner competency tracking."""

    def __init__(self, learner_alias: str) -> None:
        clean_alias = learner_alias.strip()
        if not clean_alias or "@" in clean_alias:
            raise ValueError(
                "Use an anonymous pseudonymous learner alias (no personal email addresses)."
            )
        self.learner_alias = clean_alias
        self.updated_utc = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        self.tracks: dict[str, SpecializationProgress] = {
            sid: SpecializationProgress(specialization_id=sid) for sid in SPECIALIZATION_IDS
        }

    def record_milestone(
        self,
        spec_id: str,
        *,
        lessons: list[str] | None = None,
        labs: list[str] | None = None,
        assessment_score_pct: float | None = None,
        practical_tasks_passed: int | None = None,
        portfolio_scores: dict[str, int] | None = None,
        evidence_refs: list[str] | None = None,
        portfolio_refs: list[str] | None = None,
    ) -> SpecializationProgress:
        if spec_id not in self.tracks:
            raise ValueError(f"Unknown specialization_id: {spec_id!r}")
        tr = self.tracks[spec_id]
        if lessons:
            tr.completed_lessons = sorted(set(tr.completed_lessons) | set(lessons))
        if labs:
            tr.verified_labs = sorted(set(tr.verified_labs) | set(labs))
        if assessment_score_pct is not None:
            tr.assessment_score_pct = max(0.0, min(100.0, float(assessment_score_pct)))
        if practical_tasks_passed is not None:
            tr.practical_tasks_passed = max(0, int(practical_tasks_passed))
        if portfolio_scores is not None:
            score_portfolio_rubric(portfolio_scores)
            tr.portfolio_scores = dict(portfolio_scores)
        if evidence_refs:
            tr.evidence_refs = sorted(set(tr.evidence_refs) | set(evidence_refs))
        if portfolio_refs:
            tr.portfolio_refs = sorted(set(tr.portfolio_refs) | set(portfolio_refs))
        self.updated_utc = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        return tr

    def to_dict(self) -> dict[str, Any]:
        specs: dict[str, Any] = {}
        for sid, tr in self.tracks.items():
            lvl = tr.competency_level
            lvl_name = COMPETENCY_LEVELS[lvl - 1].name if lvl > 0 else "UNSTARTED"
            specs[sid] = {
                "completed_lessons": tr.completed_lessons,
                "verified_labs": tr.verified_labs,
                "assessment_score_pct": tr.assessment_score_pct,
                "practical_tasks_passed": tr.practical_tasks_passed,
                "portfolio_total": tr.portfolio_total,
                "portfolio_band": tr.portfolio_band,
                "competency_level": lvl,
                "competency_label": lvl_name,
                "remediation": tr.remediation_items(),
                "evidence_refs": tr.evidence_refs,
                "portfolio_refs": tr.portfolio_refs,
            }
        return {
            "learner_alias": self.learner_alias,
            "updated_utc": self.updated_utc,
            "disclaimer": INDEPENDENT_DISCLAIMER,
            "specializations": specs,
        }

    def export_json(self, output_path: Path) -> None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(self.to_dict(), indent=2) + "\n", encoding="utf-8")

    def export_markdown(self, output_path: Path | None = None) -> str:
        data = self.to_dict()
        lines = [
            f"# ATLAS Skill Passport — `{self.learner_alias}`",
            "",
            f"> **Notice**: {INDEPENDENT_DISCLAIMER}",
            f"> **Updated**: `{self.updated_utc}`",
            "",
            "| Track | Lessons | Labs | Exam % | Portfolio | Internal Level | Remediation |",
            "|---|---|---|---|---|---|---|",
        ]
        for sid in SPECIALIZATION_IDS:
            s = data["specializations"][sid]
            rem = "; ".join(s["remediation"]) if s["remediation"] else "Complete (Level 5)"
            p_band = f"{s['portfolio_total']}/100 ({s['portfolio_band']})"
            lines.append(
                f"| `{sid}` | {len(s['completed_lessons'])}/6 | {len(s['verified_labs'])}/4 | "
                f"{s['assessment_score_pct']}% | {p_band} | {s['competency_label']} | {rem} |"
            )
        rendered = "\n".join(lines) + "\n"
        if output_path is not None:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(rendered, encoding="utf-8")
        return rendered


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="osint-skill-passport",
        description="Inspect or export local ATLAS Professional Skill Passport records.",
    )
    parser.add_argument("--alias", default="student-atlas-01")
    parser.add_argument("--spec", default="CTI", choices=SPECIALIZATION_IDS)
    parser.add_argument("--lessons", type=int, default=6)
    parser.add_argument("--labs", type=int, default=4)
    parser.add_argument("--exam-pct", type=float, default=90.0)
    parser.add_argument("--portfolio-total", type=int, default=90)
    parser.add_argument("--export-md", type=Path, default=None)
    parser.add_argument("--export-json", type=Path, default=None)
    args = parser.parse_args(list(argv) if argv is not None else None)

    passport = AtlasSkillPassport(args.alias)
    ratio = max(0.0, min(1.0, args.portfolio_total / 100.0))
    from osint_atlas.specializations.competency import PORTFOLIO_RUBRIC_WEIGHTS

    rubric = {k: int(round(w * ratio)) for k, w in PORTFOLIO_RUBRIC_WEIGHTS.items()}
    # Adjust minor rounding difference safely on implementation_quality
    diff = sum(rubric.values()) - args.portfolio_total
    if diff != 0:
        rubric["implementation_quality"] = max(0, min(15, rubric["implementation_quality"] - diff))
    passport.record_milestone(
        args.spec,
        lessons=[f"{args.spec}-0{i}" for i in range(1, min(6, args.lessons) + 1)],
        labs=[f"{args.spec}-LAB-0{i}" for i in range(1, min(4, args.labs) + 1)],
        assessment_score_pct=args.exam_pct,
        portfolio_scores=rubric,
    )
    if args.export_json is not None:
        passport.export_json(args.export_json)
    md = passport.export_markdown(args.export_md)
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
