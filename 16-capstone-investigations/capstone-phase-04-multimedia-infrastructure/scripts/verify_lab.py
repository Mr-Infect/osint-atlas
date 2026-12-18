"""End-to-end automated verifier for CAP-P4-01 (`Multimedia & Infrastructure Verification`)."""

from __future__ import annotations

import json
import math
from pathlib import Path

from osint_atlas.asn_prefix_analyzer import validate_bgp_against_roas
from osint_atlas.ct_analyzer import analyze_ct_entries
from osint_atlas.email_forensics import analyze_eml_file
from osint_atlas.evidence_hash import verify_hash_list
from osint_atlas.geo_coords import wgs84_to_utm
from osint_atlas.geojson_validator import validate_geojson_file
from osint_atlas.image_dup_detector import compare_image_directory
from osint_atlas.image_metadata import inspect_image_metadata
from osint_atlas.infra_graph import build_infra_graph
from osint_atlas.ocr_pipeline import compute_cer_wer, run_ocr_image
from osint_atlas.raster_analyzer import compare_raster_dates
from osint_atlas.rdap_processor import analyze_rdap_bundle
from osint_atlas.video_inspector import extract_keyframes, inspect_video_container
from osint_atlas.x509_inspector import inspect_x509_pem

CAP_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = CAP_DIR.parents[1]
WORK_DIR = REPO_ROOT / "lab-work" / "cap-p4-01"
EV_DIR = WORK_DIR / "evidence"
GT_PATH = CAP_DIR / "fixtures" / "ground_truth_instructor.json"


def main() -> int:
    gt = json.loads(GT_PATH.read_text(encoding="utf-8"))

    # 1. Evidence Chain Integrity
    ok, msgs = verify_hash_list(EV_DIR / "evidence-manifest.json")
    assert ok, f"Capstone evidence manifest check failed: {msgs}"

    # 2. Multimedia (Metadata + Perceptual Matching + OCR + Video)
    m_claim = inspect_image_metadata(EV_DIR / "claim_flood_2026.png")
    assert "2026-11-18" in str(m_claim.text_chunks.get("Description", ""))
    dup = compare_image_directory(EV_DIR, metric="dhash", max_hamming=10)
    matched = [p for p in dup["matched_pairs"] if not p["exact_sha256"]]  # type: ignore[attr-defined]
    assert matched, "Expected near-duplicate perceptual match between 2022 archive and 2026 cropped claim"

    if (EV_DIR / "station_notice.png").is_file():
        ocr = run_ocr_image(EV_DIR / "station_notice.png")
        er = compute_cer_wer(gt["pir2_ocr_expected_phrase"], str(ocr["extracted_text"]).strip())
        assert er.cer < 0.15, f"OCR CER too high: {er}"

    if (EV_DIR / "station_clip.mp4").is_file():
        vinfo = inspect_video_container(EV_DIR / "station_clip.mp4")
        assert vinfo["video_codec"] == "h264"
        kf = extract_keyframes(EV_DIR / "station_clip.mp4", WORK_DIR / "video_out", case_id="CAP-P4-01")
        assert int(str(kf["extracted_keyframes"])) >= 1

    # 3. Geospatial, Solar Elevation & Satellite Raster Delta
    gj = validate_geojson_file(EV_DIR / "basin_zone.geojson")
    assert gj["valid"] is True and gt["pir2_station_inside_basin"] in gj["points_inside_first_polygon"]  # type: ignore[operator]
    assert wgs84_to_utm(40.7128, -74.0060)["zone"] == gt["pir2_utm_zone"]
    assert math.isclose(math.degrees(math.atan2(6.0, 6.0)), gt["pir1_solar_elevation_deg"], abs_tol=0.1)

    r_delta = compare_raster_dates(EV_DIR / "raster_2022_flood.json", EV_DIR / "raster_2026_dry.json")
    assert float(str(r_delta["mean_delta_ndvi"])) > 0.3

    # 4. Infrastructure, PKI, CT, Email Forensics & Supernode False-Lead Filtering
    rdap = analyze_rdap_bundle(json.loads((EV_DIR / "rdap_records.json").read_text("utf-8")))
    assert rdap["count"] == 2
    bgp = validate_bgp_against_roas(
        json.loads((EV_DIR / "bgp_routes.json").read_text("utf-8"))["routes"],
        json.loads((EV_DIR / "rpki_roas.json").read_text("utf-8"))["roas"],
    )
    assert bgp["routes"][1]["rpki_rov_state"] == "invalid_asn"  # type: ignore[index]

    if (EV_DIR / "leaf_emergency.pem").is_file():
        cert = inspect_x509_pem(EV_DIR / "leaf_emergency.pem", ca_bundle=EV_DIR / "ca_chain.pem")
        assert cert["ca_verify_ok"] is True

    ct = analyze_ct_entries(json.loads((EV_DIR / "ct_logs.json").read_text("utf-8"))["entries"], san_warn_threshold=5)
    assert len(ct["multi_tenant_warnings"]) == 1  # type: ignore[arg-type]

    eml = analyze_eml_file(EV_DIR / "urgent_pump_notice.eml")
    assert eml["authentication_summary"]["computed_dmarc_alignment_pass"] is False  # type: ignore[index]

    g = build_infra_graph(json.loads((EV_DIR / "cloud_inventory.json").read_text("utf-8"))["assets"])
    clusters = g["conservative_domain_clusters"]  # type: ignore[assignment]
    for false_lead in gt["pir4_excluded_cdn_false_leads"]:
        assert [false_lead] in clusters

    print("[PASS] CAP-P4-01 capstone checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
