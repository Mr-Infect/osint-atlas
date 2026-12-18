"""Automated verification script for LAB-07-08."""

from __future__ import annotations

import json
import math
from pathlib import Path

from osint_atlas.evidence_hash import verify_hash_list
from osint_atlas.geo_coords import haversine_km_and_bearing
from osint_atlas.manifest_gen import generate_manifest, write_manifest
from osint_atlas.perceptual_hash import hamming_distance, hash_image_file

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-08"


def main() -> int:
    ev = WORK_DIR / "evidence"
    dossier = json.loads((ev / "case_dossier.json").read_text(encoding="utf-8"))

    h1 = hash_image_file(ev / "archive_plaza_2021.png")
    h2 = hash_image_file(ev / "viral_plaza_crop.png")
    assert h1.sha256 != h2.sha256
    assert hamming_distance(h1.phash_hex, h2.phash_hex) <= 6

    c = dossier["claimed_post"]
    a = dossier["archival_match"]
    dist_km, _ = haversine_km_and_bearing(a["verified_lat"], a["verified_lon"], c["claimed_lat"], c["claimed_lon"])
    assert dist_km > 4000.0

    sh = dossier["measured_shadow_geometry"]
    elev_deg = round(math.degrees(math.atan(sh["bollard_height_m"] / sh["flat_shadow_length_m"])), 2)
    assert elev_deg == 36.87  # Impossible at 47.6N in Dec (noon sun <= ~19 deg)

    manifest = generate_manifest(ev, case_id="CASE-LAB-07-08", collector="verify_lab")
    mp = ev / "manifest.json"
    write_manifest(manifest, mp)
    ok, msgs = verify_hash_list(mp)
    assert ok, f"Manifest verify failed: {msgs}"

    (WORK_DIR / "provenance-verdict.json").write_text(
        json.dumps(
            {
                "earliest_pub_utc": a["earliest_indexed_utc"],
                "distance_mismatch_km": dist_km,
                "solar_elevation_deg": elev_deg,
                "verdict": "miscaptioned_archival_media_high_confidence",
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print("[PASS] LAB-07-08 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
