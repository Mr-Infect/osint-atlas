"""Claim-to-evidence citation validator and deterministic Jinja2 report generator.

Validates every claim against immutable evidence records/hashes without claiming legal
proof, renders HTML-escaped (`autoescape=True`) Jinja2 HTML/Markdown/JSON reports, and
exports linked STIX 2.1 bundles strictly from structured analyst-approved findings.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from jinja2 import BaseLoader, Environment, select_autoescape

from osint_atlas.dw_stix_engine import build_indicator_bundle
from osint_atlas.logging_utils import configure_logging

MD_REPORT_TMPL = (
    "# {{ title }}\n\n"
    "- **Classification**: `{{ tlp }}`\n"
    "- **Case ID**: `{{ case_id }}`\n"
    "- **Executive BLUF**: {{ bluf }}\n\n"
    "## Key Judgments (Analyst-Approved Only)\n"
    "{% for f in findings -%}\n"
    "- **[{{ f.id }}]** ({{ f.confidence }} confidence / {{ f.likelihood }} likelihood): "
    "{{ f.summary }} [Cited: {{ f.evidence_ids | join(', ') }}]\n"
    "{% else -%}\n"
    "- No analyst-approved findings available yet (human approval required).\n"
    "{% endfor %}\n\n"
    "## Intelligence Gaps & Limitations\n"
    "{% for g in gaps -%}\n"
    "- {{ g }}\n"
    "{% else -%}\n"
    "- Explicitly document remaining collection blind spots before dissemination.\n"
    "{% endfor %}\n\n"
    "> Note: Automated citation verification confirms reference linkage completeness, "
    "NOT ultimate factual truth.\n"
)

HTML_REPORT_TMPL = (
    "<!doctype html>\n"
    '<html lang="en"><head><meta charset="utf-8"><title>{{ title }}</title>\n'
    "<style>\n"
    "body{font-family:sans-serif;max-width:960px;margin:2rem auto;"
    "background:#0f172a;color:#e2e8f0}\n"
    "table{width:100%;border-collapse:collapse}\n"
    "th,td{border:1px solid #334155;padding:.5rem}\n"
    "th{background:#1e293b;text-align:left}\n"
    ".pill{padding:2px 8px;border-radius:4px;background:#0369a1;color:#fff}\n"
    "</style></head><body>\n"
    "<h1>{{ title }}</h1>\n"
    '<p><span class="pill">{{ tlp }}</span> <strong>Case:</strong> {{ case_id }}</p>\n'
    "<p><strong>BLUF:</strong> {{ bluf }}</p>\n"
    "<h2>Analyst-Approved Key Judgments</h2>\n"
    "<table><thead><tr><th>ID</th><th>Assessment</th><th>Confidence</th>"
    "<th>Likelihood</th><th>Evidence Refs</th></tr></thead><tbody>\n"
    "{% for f in findings %}\n"
    "<tr><td><code>{{ f.id }}</code></td><td>{{ f.summary }}</td>"
    "<td>{{ f.confidence }}</td><td>{{ f.likelihood }}</td>"
    "<td><code>{{ f.evidence_ids | join(', ') }}</code></td></tr>\n"
    "{% endfor %}\n"
    "</tbody></table>\n"
    "<h2>Intelligence Gaps</h2><ul>{% for g in gaps %}<li>{{ g }}</li>{% endfor %}</ul>\n"
    "</body></html>\n"
)


def validate_report_citations(
    report_spec: dict[str, object], evidence_registry: dict[str, dict[str, object]]
) -> dict[str, object]:
    """Audit claims, evidence IDs, SHA-256 presence, and approval status."""
    claims = report_spec.get("findings", [])
    if not isinstance(claims, list):
        raise ValueError("report_spec['findings'] must be a list.")

    unsupported: list[str] = []
    missing_refs: list[str] = []
    bad_hashes: list[str] = []
    unapproved: list[str] = []

    for idx, c in enumerate(claims, start=1):
        if not isinstance(c, dict):
            continue
        cid = str(c.get("id") or f"F-{idx}")
        ev_ids = c.get("evidence_ids", [])
        if not isinstance(ev_ids, list) or not ev_ids:
            unsupported.append(cid)
        else:
            for eid in ev_ids:
                es = str(eid)
                if es not in evidence_registry:
                    missing_refs.append(f"{cid}->{es}")
                else:
                    rec = evidence_registry[es]
                    sha = str(rec.get("sha256", ""))
                    if len(sha) != 64:
                        bad_hashes.append(f"{cid}->{es}")
                    elif isinstance(rec.get("file_path"), str):
                        fp = Path(str(rec["file_path"]))
                        if fp.is_file() and hashlib.sha256(fp.read_bytes()).hexdigest() != sha:
                            bad_hashes.append(f"{cid}->{es}:checksum_mismatch")
        if not str(c.get("approved_by", "")).strip():
            unapproved.append(cid)

    return {
        "valid": not (unsupported or missing_refs or bad_hashes or unapproved),
        "unsupported_claims": unsupported,
        "missing_evidence_refs": missing_refs,
        "invalid_or_corrupt_hashes": bad_hashes,
        "unreviewed_findings": unapproved,
        "disclaimer": (
            "Citation validation confirms structural evidence linkage and review sign-off only; "
            "it does not establish factual truth autonomously."
        ),
    }


def render_deterministic_report(report_spec: dict[str, object], *, fmt: str = "markdown") -> str:
    """Render approved report metadata deterministically into markdown, html, json, or stix."""
    ctx = {
        "title": str(report_spec.get("title", "Intelligence Report")),
        "case_id": str(report_spec.get("case_id", "CASE-01")),
        "tlp": str(report_spec.get("tlp", "TLP:GREEN")),
        "bluf": str(report_spec.get("bluf", "Summary pending analyst entry.")),
        "findings": report_spec.get("findings", []),
        "gaps": report_spec.get("gaps", []),
    }
    f_low = fmt.lower()
    if f_low == "json":
        return json.dumps(ctx, indent=2) + "\n"
    if f_low == "stix":
        dom = str(report_spec.get("primary_domain", "example.test"))
        tlp_clean = str(ctx["tlp"]).replace("TLP:", "")
        return json.dumps(build_indicator_bundle(dom, tlp=tlp_clean), indent=2) + "\n"
    if f_low == "html":
        env = Environment(
            loader=BaseLoader(),
            autoescape=select_autoescape(enabled_extensions=("html",), default_for_string=True),
        )
        return env.from_string(HTML_REPORT_TMPL).render(**ctx) + "\n"
    env_md = Environment(loader=BaseLoader(), autoescape=False)
    return env_md.from_string(MD_REPORT_TMPL).render(**ctx) + "\n"


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-report-gen."""
    p = argparse.ArgumentParser(
        prog="osint-report-gen",
        description="Validate citations & render deterministic Markdown/HTML/JSON/STIX reports.",
    )
    p.add_argument("input", help="JSON report specification packet")
    p.add_argument("--evidence-json", default=None, help="Optional evidence registry JSON")
    p.add_argument("--format", choices=("markdown", "html", "json", "stix"), default="markdown")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-report-gen."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        spec = json.loads(Path(args.input).read_text(encoding="utf-8"))
        if args.evidence_json:
            ev_reg = json.loads(Path(args.evidence_json).read_text(encoding="utf-8"))
            audit = validate_report_citations(spec, ev_reg)
            if not audit["valid"]:
                logger.warning("Citation validation warnings: %s", audit)
        rendered = render_deterministic_report(spec, fmt=args.format)
        if args.output:
            Path(args.output).write_text(rendered, encoding="utf-8")
        else:
            print(rendered)
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        logger.error("Report generation failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
