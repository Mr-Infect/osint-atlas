"""Automated verification script for LAB-06-05."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.evidence_hash import verify_hash_list
from osint_atlas.manifest_gen import generate_manifest, write_manifest

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-06-05"


def main() -> int:
    ev_dir = WORK_DIR / "evidence"
    posts_file = ev_dir / "posts.json"
    archive_file = ev_dir / "municipal_archive.json"
    assert posts_file.is_file() and archive_file.is_file(), "Run setup_lab.py first."

    posts = json.loads(posts_file.read_text(encoding="utf-8"))
    by_id = {p["post_id"]: p for p in posts}

    # Walk backward from secondary amplifier POST-0000002 to origin
    cur_id = "POST-0000002"
    chain: list[str] = [cur_id]
    while by_id[cur_id].get("repost_of_post_id"):
        cur_id = by_id[cur_id]["repost_of_post_id"]
        chain.append(cur_id)
    assert chain[-1] == "POST-0000001"
    assert by_id["POST-0000003"]["reply_to_post_id"] == "POST-0000002"

    archive = json.loads(archive_file.read_text(encoding="utf-8"))
    old_hash = archive["historical_maintenance_event"]["photo_sha256"]
    viral_hash = archive["live_status_2026_12_10"]["reported_image_sha256"]
    assert old_hash == viral_hash
    assert archive["live_status_2026_12_10"]["bridge_status"] == "OPEN"

    manifest = generate_manifest(ev_dir, case_id="CASE-M06-VERIFY-05", collector="lab-06-05")
    manifest_path = ev_dir / "manifest.json"
    write_manifest(manifest, manifest_path)
    ok, msgs = verify_hash_list(manifest_path)
    assert ok, f"Manifest failed: {msgs}"

    (WORK_DIR / "verification-verdict.json").write_text(
        json.dumps(
            {
                "origin_chain": chain,
                "independent_witness_count": 1,
                "verdict": "falsified_miscaptioned_archival_media",
                "confidence": "high",
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print("[PASS] LAB-06-05 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
