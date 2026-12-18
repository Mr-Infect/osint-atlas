"""Public corporate financial statement ratio & risk indicator analyzer (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def analyze_financial_statements(periods: list[dict[str, object]]) -> dict[str, object]:
    """Compute liquidity, leverage, profitability, and cash-conversion quality metrics."""
    analyzed: list[dict[str, object]] = []
    for p in periods:
        ca = float(str(p.get("current_assets", 0.0)))
        inv = float(str(p.get("inventory", 0.0)))
        cl = float(str(p.get("current_liabilities", 0.0)))
        tl = float(str(p.get("total_liabilities", cl)))
        eq = float(str(p.get("total_equity", 0.0)))
        rev = float(str(p.get("revenue", 0.0)))
        op_inc = float(str(p.get("operating_income", 0.0)))
        ni = float(str(p.get("net_income", 0.0)))
        ocf = float(str(p.get("operating_cash_flow", 0.0)))
        top_cust = float(str(p.get("top_customer_revenue_pct", 0.0)))
        rel_party = bool(p.get("material_related_party_notes", False))

        curr_ratio = round(ca / cl, 4) if cl > 0 else None
        quick_ratio = round((ca - inv) / cl, 4) if cl > 0 else None
        d_to_e = round(tl / eq, 4) if eq > 0 else None
        op_margin = round((op_inc / rev) * 100.0, 2) if rev > 0 else None
        net_margin = round((ni / rev) * 100.0, 2) if rev > 0 else None
        ocf_quality = round(ocf / ni, 4) if ni > 0 else None

        risk_cues: list[str] = []
        if curr_ratio is not None and curr_ratio < 1.0:
            risk_cues.append(f"Current ratio {curr_ratio} < 1.0 (near-term liquidity strain).")
        if d_to_e is not None and d_to_e >= 2.5:
            risk_cues.append(f"Debt-to-Equity {d_to_e}x indicates elevated leverage.")
        if ni > 0 and ocf < 0:
            risk_cues.append(f"Positive Net Income ({ni}) vs Negative Operating Cash Flow ({ocf}).")
        if top_cust >= 25.0:
            risk_cues.append(f"Customer concentration risk: top customer {top_cust}% of revenue.")
        if rel_party:
            risk_cues.append("Material related-party footnote disclosures require review.")

        analyzed.append(
            {
                "entity": p.get("entity", "unknown"),
                "fiscal_year": p.get("fiscal_year"),
                "current_ratio": curr_ratio,
                "quick_ratio": quick_ratio,
                "debt_to_equity": d_to_e,
                "operating_margin_pct": op_margin,
                "net_margin_pct": net_margin,
                "ocf_to_net_income": ocf_quality,
                "risk_indicators": risk_cues,
            }
        )

    return {
        "period_count": len(analyzed),
        "periods": analyzed,
        "disclaimer": (
            "Financial ratios diagnose stress/concentration; "
            "they do not establish accounting fraud."
        ),
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-fin."""
    p = argparse.ArgumentParser(
        prog="osint-fin",
        description="Compute corporate financial ratios and cash-flow quality cues offline.",
    )
    p.add_argument("input", help="JSON financial periods file")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-fin."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        rows = raw.get("periods", raw) if isinstance(raw, dict) else raw
        out = json.dumps(analyze_financial_statements(rows), indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Financial analysis failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
