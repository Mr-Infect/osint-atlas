"""Automated verification script for LAB-03-01."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.search_query_builder import build_search_query

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-03-01"


def main() -> int:
    assert "Sitemap:" in (WORK_DIR / "robots-sample.txt").read_text(encoding="utf-8")

    spec_g = json.loads((WORK_DIR / "query-spec-google.json").read_text(encoding="utf-8"))
    built_g = build_search_query(**spec_g)
    assert "site:northstar-group.example" in built_g.query
    assert "filetype:pdf" in built_g.query
    assert "(audit OR compliance)" in built_g.query
    assert "-careers" in built_g.query
    assert not built_g.warnings

    built_b = build_search_query(
        engine="brave",
        site="northstar-group.example",
        filetype="pdf",
        any_terms=["audit", "compliance"],
        exclude=["careers"],
    )
    assert "ext:pdf" in built_b.query and "NOT careers" in built_b.query

    spec_bad = json.loads((WORK_DIR / "query-spec-bad.json").read_text(encoding="utf-8"))
    built_bad = build_search_query(**spec_bad)
    assert any("Deprecated" in w for w in built_bad.warnings)

    print("[PASS] LAB-03-01 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
