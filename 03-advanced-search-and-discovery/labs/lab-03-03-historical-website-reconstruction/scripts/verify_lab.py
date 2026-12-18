"""Automated verification script for LAB-03-03."""

from __future__ import annotations

from pathlib import Path

from osint_atlas.archive_parser import parse_cdx_file, parse_warc_file

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-03-03"


def main() -> int:
    wb = parse_cdx_file(WORK_DIR / "wayback-cdx.json")
    assert wb.total_captures == 5
    assert wb.unique_digests == 4
    assert wb.status_transitions == [
        "20230615090000:200",
        "20251118120000:404",
        "20260801150000:301",
    ]

    cc = parse_cdx_file(WORK_DIR / "commoncrawl.cdxj")
    assert cc.total_captures == 2

    warc = parse_warc_file(WORK_DIR / "sample-capture.warc")
    assert [r["type"] for r in warc] == ["warcinfo", "request", "response"]
    assert "audit pending" in (WORK_DIR / "sample-capture.warc").read_text(encoding="utf-8")

    print("[PASS] LAB-03-03 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
