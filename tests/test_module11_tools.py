"""Unit and integration tests for Module 11 RF, SigMF, FFT, and Wi-Fi PCAP tools."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.fft_spectrum_analyzer import compute_spectrum, export_spectrum_svg
from osint_atlas.iq_sigmf_analyzer import analyze_sigmf, read_sigmf_iq
from osint_atlas.rf_waveform_gen import generate_synthetic_sigmf, generate_synthetic_wireless_pcap
from osint_atlas.wireless_pcap_analyzer import (
    analyze_wireless_pcap,
    is_locally_administered_mac,
)


def test_sigmf_gen_and_fft_peak_recovery(tmp_path: Path) -> None:
    sig_info = generate_synthetic_sigmf(tmp_path, stem="unit_rf", num_samples=2048, seed=123)
    meta_path = Path(str(sig_info["meta_file"]))
    summary = analyze_sigmf(meta_path)
    assert summary["sha512_verified"] is True
    assert summary["samples_analyzed"] == 2048

    _, samples = read_sigmf_iq(meta_path)
    spec = compute_spectrum(samples, sample_rate_hz=1_024_000.0, center_freq_hz=433_920_000.0)
    peaks = spec["peaks"]
    assert isinstance(peaks, list) and len(peaks) >= 2
    offsets = [float(str(p["offset_hz"])) for p in peaks if isinstance(p, dict)]
    assert any(abs(o - 125_000.0) <= 2000.0 for o in offsets)
    assert any(abs(o + 240_000.0) <= 2000.0 for o in offsets)

    svg_path = tmp_path / "out.svg"
    export_spectrum_svg(spec, svg_path)
    assert svg_path.is_file() and "<svg" in svg_path.read_text(encoding="utf-8")


def test_wireless_pcap_and_mac_randomization_bits(tmp_path: Path) -> None:
    assert is_locally_administered_mac(b"\x00\x11\x22\x33\x44\x55") is False
    assert is_locally_administered_mac(b"\x02\xaa\xbb\xcc\xdd\xee") is True
    assert is_locally_administered_mac(b"\xda\x10\x20\x30\x40\x01") is True

    pcap_path = tmp_path / "wifi.pcap"
    info = generate_synthetic_wireless_pcap(pcap_path)
    assert info["frame_count"] == 5

    res = analyze_wireless_pcap(pcap_path)
    assert res["beacon_count"] == 2
    assert res["probe_request_count"] == 3
    assert len(res["unique_global_macs"]) == 2  # type: ignore[arg-type]
    assert len(res["unique_randomized_local_macs"]) == 3  # type: ignore[arg-type]
    collisions = json.loads(json.dumps(res["ssid_multi_bssid_collisions"]))
    assert "Corp-Guest-Test" in collisions
