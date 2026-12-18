"""Automated verification script for LAB-03-04."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from osint_atlas.file_metadata import extract_metadata

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-03-04"


def main() -> int:
    out = subprocess.check_output(
        [
            sys.executable,
            "-m",
            "osint_atlas.rss_collector",
            "--input-file",
            str(WORK_DIR / "public-notices-feed.xml"),
            "--input-file",
            str(WORK_DIR / "notices-atom.xml"),
            "--json",
        ],
        text=True,
    )
    items = json.loads(out)
    assert len(items) == 2, f"Expected 2 deduplicated feed entries, got {len(items)}"
    assert items[0]["url"] == "https://port-authority.gov.example/tenders/tender-2026-44.pdf"

    pdf_meta = extract_metadata(WORK_DIR / "tender-2026-44.pdf")
    info = pdf_meta.details.get("info_fields", {})
    assert isinstance(info, dict) and info.get("Author") == "Port Authority Procurement Office"

    print("[PASS] LAB-03-04 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
