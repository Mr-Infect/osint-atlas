"""Functional backends for all 10 Specialization Workspaces inside ATLAS Workbench.

Integrates domain math, DFIR signature inspection, GEOINT transforms/NDVI,
FININT financial ratios & sanctions screening, CTI Sigma matching, CYBER
KEV/EPSS scoring, DARKINT Observatory, HR-INT redaction, INFO-INT circularity,
and TECH-INT FFT/SNR/modulation analytics atop Workbench DB/AI services.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import math
import re
from typing import Any

from osint_atlas.specializations.observatory import classify_exposure_claim


def cti_match_sigma_and_score(
    indicators: list[dict[str, Any]], logs: list[dict[str, Any]]
) -> dict[str, Any]:
    """Match synthetic SIEM/endpoint logs against Sigma-style selection filters."""
    hits: list[dict[str, Any]] = []
    watched_domains = {
        str(i.get("value", "")).lower() for i in indicators if i.get("type") == "domain"
    }
    watched_ips = {str(i.get("value", "")) for i in indicators if i.get("type") == "ipv4_doc"}
    for idx, entry in enumerate(logs):
        dest_dom = str(entry.get("query_name", "")).lower()
        dest_ip = str(entry.get("dst_ip", ""))
        proc = str(entry.get("process_name", "")).lower()
        if (
            dest_dom in watched_domains
            or dest_ip in watched_ips
            or ("encoded" in proc and "powershell" in proc)
        ):
            hits.append({"log_index": idx, "entry": entry, "rule": "ATLAS-SIGMA-DEMO-01"})
    return {"logs_scanned": len(logs), "sigma_hits": hits, "hit_count": len(hits)}


def geoint_transform_and_ndvi(
    *,
    lat1: float,
    lon1: float,
    lat2: float,
    lon2: float,
    nir_band: float,
    red_band: float,
    green_band: float,
) -> dict[str, Any]:
    """Compute Haversine geodesic distance (km), UTM zone, NDVI, and NDWI."""
    r_earth = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    dist_km = round(2 * r_earth * math.asin(math.sqrt(min(1.0, a))), 4)
    utm_zone = int((lon1 + 180.0) // 6.0) + 1
    ndvi = round((nir_band - red_band) / max(1e-6, nir_band + red_band), 4)
    ndwi = round((green_band - nir_band) / max(1e-6, green_band + nir_band), 4)
    return {
        "distance_km": dist_km,
        "utm_zone": utm_zone,
        "hemisphere": "N" if lat1 >= 0 else "S",
        "ndvi": ndvi,
        "ndwi": ndwi,
    }


def finint_analyze_ratios_and_sanctions(
    *,
    current_assets: float,
    current_liabilities: float,
    total_debt: float,
    total_equity: float,
    net_income: float,
    revenue: float,
    candidate_name: str,
    watchlist: list[str],
) -> dict[str, Any]:
    """Calculate financial health ratios and screen candidate name safely."""
    cur_ratio = round(current_assets / max(1e-6, current_liabilities), 3)
    d_to_e = round(total_debt / max(1e-6, total_equity), 3)
    net_margin = round((net_income / max(1e-6, revenue)) * 100.0, 2)
    norm_cand = re.sub(r"\b(ltd|llc|inc|corp|gmbh)\b\.?", "", candidate_name.lower()).strip()
    matches = [
        w for w in watchlist if norm_cand and (norm_cand in w.lower() or w.lower() in norm_cand)
    ]
    return {
        "current_ratio": cur_ratio,
        "debt_to_equity": d_to_e,
        "net_margin_pct": net_margin,
        "potential_watchlist_hits": matches,
        "advisory": (
            "Lexical hit requires manual identifier verification before any risk conclusion."
        ),
    }


def dfir_inspect_magic_bytes(hex_prefix: str) -> dict[str, str]:
    """Identify common file signatures from leading magic hex without executing files."""
    clean = re.sub(r"[^0-9a-f]", "", hex_prefix.lower())
    sigs = (
        ("25504446", "PDF Document (%PDF)"),
        ("89504e470d0a1a0a", "PNG Image"),
        ("ffd8ffe", "JPEG Image"),
        ("504b0304", "ZIP / OOXML Container (DOCX/XLSX)"),
        ("53514c69746520666f726d6174", "SQLite 3 Database"),
    )
    for magic, label in sigs:
        if clean.startswith(magic):
            return {"hex_prefix": clean[:16], "detected_format": label}
    return {"hex_prefix": clean[:16], "detected_format": "unknown_or_text"}


def cyber_prioritize_vulnerability(
    *, cvss_base: float, epss_prob: float, in_cisa_kev: bool, asset_criticality: str
) -> dict[str, Any]:
    """Score vulnerability priority combining active KEV status, EPSS, CVSS, and criticality."""
    crit_mult = {"critical": 1.3, "high": 1.15, "medium": 1.0, "low": 0.8}.get(
        asset_criticality.lower(), 1.0
    )
    base_score = (40.0 if in_cisa_kev else 0.0) + (epss_prob * 35.0) + (cvss_base * 2.5)
    composite = round(min(100.0, base_score * crit_mult), 2)
    tier = (
        "P1_IMMEDIATE"
        if in_cisa_kev or composite >= 75
        else "P2_HIGH"
        if composite >= 50
        else "P3_ROUTINE"
    )
    return {
        "in_cisa_kev": in_cisa_kev,
        "epss_prob": epss_prob,
        "cvss_base": cvss_base,
        "asset_criticality": asset_criticality,
        "composite_priority_score": composite,
        "remediation_tier": tier,
    }


def hrint_redact_sensitive_text(raw_text: str) -> dict[str, Any]:
    """Redact protected witness identifiers/coordinates prior to public summary."""
    redacted = re.sub(r"\+?\d[\d\s-]{7,15}\d", "[REDACTED_PHONE]", raw_text)
    redacted = re.sub(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "[REDACTED_EMAIL]", redacted
    )
    redacted = re.sub(
        r"-?\d{1,2}\.\d{4,},\s*-?\d{1,3}\.\d{4,}", "[REDACTED_PRECISE_COORD]", redacted
    )
    return {"original_length": len(raw_text), "redacted_text": redacted}


def techint_analyze_synthetic_iq(
    *,
    sample_rate_hz: float,
    carrier_hz: float,
    amplitude: float,
    noise_std: float,
    n_samples: int = 128,
) -> dict[str, Any]:
    """Generate synthetic complex baseband cosine IQ tone and compute DFT peak + SNR dB."""
    n = max(16, min(n_samples, 512))
    iq = [
        complex(
            amplitude * math.cos(2 * math.pi * carrier_hz * (k / sample_rate_hz)),
            amplitude * math.sin(2 * math.pi * carrier_hz * (k / sample_rate_hz)),
        )
        for k in range(n)
    ]
    # Pure-Python DFT magnitude spectrum
    mags: list[tuple[float, float]] = []
    for k in range(n):
        re_sum = 0.0
        im_sum = 0.0
        for m, sample in enumerate(iq):
            angle = -2 * math.pi * k * m / n
            re_sum += sample.real * math.cos(angle) - sample.imag * math.sin(angle)
            im_sum += sample.real * math.sin(angle) + sample.imag * math.cos(angle)
        freq = k * sample_rate_hz / n
        mag = math.hypot(re_sum, im_sum) / n
        mags.append((freq, mag))
    peak_freq, peak_mag = max(mags, key=lambda x: x[1])
    sig_pow = (amplitude**2) / 2.0
    noise_pow = max(1e-9, noise_std**2)
    snr_db = round(10.0 * math.log10(sig_pow / noise_pow), 2)
    return {
        "sample_rate_hz": sample_rate_hz,
        "n_samples": n,
        "estimated_peak_hz": round(peak_freq, 2),
        "peak_magnitude": round(peak_mag, 4),
        "snr_db": snr_db,
        "hardware_required": False,
    }


def list_specialization_workspaces_summary() -> list[dict[str, Any]]:
    """Return metadata & capabilities for all 10 Specialization Workspaces."""
    demo_claim = classify_exposure_claim(
        {
            "claim_id": "CLM-DEMO",
            "target_org": "Meridian",
            "claimed_date_utc": "2022-05-10",
            "archive_first_seen_utc": "2022-05-10",
        }
    )
    return [
        {
            "id": "CTI",
            "title": "1. Threat Intelligence Ops Center",
            "status": "active",
            "sample_capability": "STIX 2.1 + Sigma log matching",
        },
        {
            "id": "DARKINT",
            "title": "2. Underground Intelligence Observatory",
            "status": "active",
            "sample_capability": f"Claim state: {demo_claim.classification}",
        },
        {
            "id": "GEOINT",
            "title": "3. Humanitarian Geospatial Dashboard",
            "status": "active",
            "sample_capability": "WGS84/UTM + NDVI/NDWI math",
        },
        {
            "id": "FININT",
            "title": "4. Corporate & Financial Workbench",
            "status": "active",
            "sample_capability": "Ratios + Sanctions screening",
        },
        {
            "id": "DFIR-OSINT",
            "title": "5. Digital Evidence Investigation Suite",
            "status": "active",
            "sample_capability": "Magic bytes + Custody hashing",
        },
        {
            "id": "CYBER-INT",
            "title": "6. Defensive Exposure Intelligence",
            "status": "active",
            "sample_capability": "KEV + EPSS + CVSS prioritization",
        },
        {
            "id": "HR-INT",
            "title": "7. Humanitarian Evidence Observatory",
            "status": "active",
            "sample_capability": "Berkeley Protocol + PII Redaction",
        },
        {
            "id": "AI-INT",
            "title": "8. AI Intelligence Research Platform",
            "status": "active",
            "sample_capability": "ATLAS-INTEL-BENCH + GraphRAG",
        },
        {
            "id": "INFO-INT",
            "title": "9. Information Integrity Observatory",
            "status": "active",
            "sample_capability": "Circular origin & C2PA checks",
        },
        {
            "id": "TECH-INT",
            "title": "10. Spectrum Intelligence Workbench",
            "status": "active",
            "sample_capability": "Pure-Python IQ DFT + SNR dB",
        },
    ]
