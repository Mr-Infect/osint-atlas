"""Automated reference verification pipeline for CAP-P3-01 (Phase 3 Mini-Capstone)."""

from __future__ import annotations

import importlib.util
import json
import re
import sqlite3
import threading
import urllib.request
from datetime import datetime
from pathlib import Path

from osint_atlas.api_collector import collect_paginated_api
from osint_atlas.csv_cleaner import clean_csv_file
from osint_atlas.entity_resolver import resolve_csv_records
from osint_atlas.evidence_hash import verify_hash_list
from osint_atlas.manifest_gen import generate_manifest, write_manifest
from osint_atlas.narrative_analyzer import analyze_narratives
from osint_atlas.social_graph_analyzer import analyze_social_graph, load_edges
from osint_atlas.structured_extractor import extract_html_structure
from osint_atlas.temporal_analyzer import analyze_temporal_activity, load_posts

CAP_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = CAP_DIR.parents[1]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-03"
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def _load_server_mod() -> object:
    spec = importlib.util.spec_from_file_location(
        "capstone_server", CAP_DIR / "scripts" / "capstone_server.py"
    )
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    fx = WORK_DIR / "fixtures"
    assert (fx / "identities_raw.csv").is_file(), "Run setup_lab.py first."

    srv_mod = _load_server_mod()
    server = srv_mod.create_capstone_server(0)  # type: ignore[attr-defined]
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    raw_dir = WORK_DIR / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    try:
        # 1. Collect authenticated paginated API JSON + HTML org page
        pages = collect_paginated_api(
            f"http://127.0.0.1:{port}/api/v1/corporate-records?limit=2",
            output_dir=raw_dir,
            auth_token="cap-p3-token",
            rps=50.0,
        )
        assert len(pages) == 2

        with urllib.request.urlopen(f"http://127.0.0.1:{port}/org", timeout=5) as hr:
            html_bytes = hr.read()
        html_path = raw_dir / "org.html"
        html_path.write_bytes(html_bytes)
    finally:
        server.shutdown()
        server.server_close()

    # 2. Manifest & verify integrity
    manifest = generate_manifest(raw_dir, case_id="CAP-P3-01", collector="verify_lab")
    manifest_path = raw_dir / "manifest.json"
    write_manifest(manifest, manifest_path)
    ok, msgs = verify_hash_list(manifest_path)
    assert ok, f"Manifest verification failed: {msgs}"

    # 3. Extract corporate records + JSON-LD and determine latest authoritative standing
    html_struct = extract_html_structure(html_path)
    assert len(html_struct["json_ld"]) == 1  # type: ignore[arg-type]

    filings: list[dict[str, object]] = []
    for p in pages:
        payload = json.loads((raw_dir / "raw" / p.raw_file).read_text(encoding="utf-8"))
        filings.extend(payload["records"])
    kma_filings = [f for f in filings if f["domain"] == "kestrel-audit.example"]
    kma_filings.sort(key=lambda f: str(f["effective_utc"]))
    latest_status = kma_filings[-1]["status"]
    assert latest_status == "ACTIVE_COMPLIANT"

    # Load into local SQLite ledger cleanly
    with sqlite3.connect(WORK_DIR / "capstone.sqlite") as conn:
        conn.execute("DROP TABLE IF EXISTS corporate_filings")
        conn.execute(
            "CREATE TABLE corporate_filings (filing_id TEXT PRIMARY KEY, domain TEXT, status TEXT, effective_utc TEXT)"
        )
        conn.executemany(
            "INSERT INTO corporate_filings VALUES (?, ?, ?, ?)",
            [(f["filing_id"], f["domain"], f["status"], f["effective_utc"]) for f in filings],
        )
        conn.commit()

    # 4. Clean CSV identities & run conflict-aware entity resolution
    clean_csv = WORK_DIR / "identities_clean.csv"
    clean_rep = clean_csv_file(fx / "identities_raw.csv", clean_csv, dedup_key="record_id")
    assert clean_rep.duplicates_collapsed == 1
    links = resolve_csv_records(clean_csv, auto_threshold=0.72, review_threshold=0.45)
    auto_pairs = {(c.left_id, c.right_id) for c in links if c.decision_band == "candidate_link"}
    assert auto_pairs == {("ID-01", "ID-02")}, f"Expected authentic pair (ID-01, ID-02), got {auto_pairs}"

    # 5. SOCMINT triangulation: graph + temporal + narrative + origin trace
    g_nodes, g_edges = load_edges(fx / "social_edges.json", edge_type_filter="repost")
    g_metrics = analyze_social_graph(g_nodes, g_edges, directed=True)
    assert g_metrics["community_count"] >= 2  # type: ignore[operator]
    assert g_metrics["weakly_connected_components"] == 2

    posts = load_posts(fx / "social_posts.json")
    t_rep = analyze_temporal_activity(posts, bin_minutes=15, z_threshold=2.0, sync_window_sec=60)
    assert len(t_rep["sync_events"]) >= 1  # type: ignore[arg-type]

    n_rep = analyze_narratives(posts, similarity_threshold=0.80)
    assert len(n_rep["template_clusters"]) >= 1  # type: ignore[arg-type]

    # Verify #KestrelDelay origin chain & cohort creation span
    accts = json.loads((fx / "social_accounts.json").read_text(encoding="utf-8"))
    acct_dates = {
        a["account_id"]: datetime.fromisoformat(a["created_utc"].replace("Z", "+00:00"))
        for a in accts
    }
    delay_authors = {p["author_id"] for p in posts if "#KestrelDelay" in p["hashtags"]}
    span_hours = (max(acct_dates[a] for a in delay_authors) - min(acct_dates[a] for a in delay_authors)).total_seconds() / 3600.0
    assert span_hours < 24.0

    # Walk origin chain from SOC-P06 -> SOC-P03 -> SOC-P01
    by_pid = {p["post_id"]: p for p in posts}
    cur = "SOC-P06"
    while by_pid[cur].get("repost_of_post_id"):
        cur = by_pid[cur]["repost_of_post_id"]
    assert cur == "SOC-P01"

    # 6. Redact bystander PII & generate report
    raw_bystander = "Bystander email unrelated.guest@example.org removed."
    scrubbed_note = EMAIL_RE.sub("[REDACTED-EMAIL]", raw_bystander)
    report_txt = (
        "# Intelligence Assessment Report — CAP-P3-01 (Kestrel Meridian Audit)\n\n"
        f"- Corporate Standing (`kestrel-audit.example`): `{latest_status}` (High Confidence)\n"
        "- Authentic Staff Match: `ID-01` <-> `ID-02` (`elena.lindqvist@kestrel-audit.example`)\n"
        "- Excluded Collision: `ID-03` (`1973` vs `1990` birth year + `@nordic-foss.example`)\n"
        "- Confirmed Brand Impersonation: `ID-04` (`tender-kestrel-audit.example`)\n"
        "- Narrative Verdict (`#KestrelDelay`): Synchronized recently created ring repeating stale `2022` filing (`SOC-P01` origin, falsified active suspension claim)\n"
        f"- Privacy Control: {scrubbed_note}\n"
    )
    (WORK_DIR / "intelligence-report.md").write_text(report_txt, encoding="utf-8")
    assert "unrelated.guest@example.org" not in report_txt

    print("[PASS] CAP-P3-01 Phase 3 Mini-Capstone checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
