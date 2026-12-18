#!/usr/bin/env python3
"""Verification script for LAB-14-04: Zero-Base Chart Integrity & XSS-Escaped HTML Visualizations."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-04-unbiased-charts-and-html-visuals"


def main() -> int:
    h = (WORK_DIR / "safe_brief.html").read_text(encoding="utf-8")
    assert "<script>alert(1)</script>" not in h and "&lt;script&gt;alert(1)&lt;/script&gt;" in h
    assert "y_min=0" in (WORK_DIR / "bar_zero_base.svg").read_text(encoding="utf-8")
    print(f"[{LAB_ID}] PASS: Verified Jinja2 HTML XSS escaping and non-truncated zero baseline.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
