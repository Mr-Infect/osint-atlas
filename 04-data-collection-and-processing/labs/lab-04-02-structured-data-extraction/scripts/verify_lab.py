"""Automated verification script for LAB-04-02."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.csv_cleaner import clean_csv_file
from osint_atlas.json_normalizer import extract_records, write_normalized_records
from osint_atlas.structured_extractor import extract_html_structure, extract_xml_records

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-04-02"


def main() -> int:
    html_res = extract_html_structure(WORK_DIR / "registry-page.html")
    assert len(html_res["json_ld"]) == 1  # type: ignore[arg-type]
    assert len(html_res["tables"][0]) == 2  # type: ignore[index]

    xml_res = extract_xml_records(WORK_DIR / "filings.xml", item_tag="filing")
    assert len(xml_res) == 2 and xml_res[0]["@id"] == "F-101"

    entities_raw = json.loads((WORK_DIR / "entities.json").read_text(encoding="utf-8"))
    flat = extract_records(entities_raw, record_path="entities")
    assert flat[0]["meta.tier"] == 1
    write_normalized_records(flat, WORK_DIR / "entities-flat.jsonl", fmt="jsonl")

    csv_rep = clean_csv_file(WORK_DIR / "vendors.csv", WORK_DIR / "vendors-clean.csv", dedup_key="entity_id")
    assert csv_rep.rows_read == 3
    assert csv_rep.rows_written == 2
    assert csv_rep.conflicts_detected == 1

    print("[PASS] LAB-04-02 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
