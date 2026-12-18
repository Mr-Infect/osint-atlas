"""Temporal activity binning, z-score burst detection, inter-arrival, and lockstep analyzer.

Normalizes timestamps strictly to UTC ISO 8601, preserves zero-count empty bins so
averages are unbiased, computes z-scores and inter-arrival stats, detects lockstep
cross-account bursts, and exports JSON/CSV/SVG outputs locally.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from collections.abc import Sequence
from datetime import datetime, timedelta, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging
from osint_atlas.timestamp_utils import normalize_timestamp_utc


def load_posts(path: Path) -> list[dict[str, str]]:
    """Read social posts from JSON list or CSV."""
    if not path.is_file():
        raise FileNotFoundError(f"Posts file not found: {path}")
    if path.suffix.lower() == ".json":
        payload = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(payload, list):
            raise ValueError("JSON posts file must be a list of post objects.")
        return [{str(k): str(v) for k, v in row.items()} for row in payload]
    with path.open("r", encoding="utf-8", newline="") as f:
        return [dict(row) for row in csv.DictReader(f)]


def analyze_temporal_activity(
    posts: list[dict[str, str]],
    *,
    bin_minutes: int = 60,
    z_threshold: float = 2.5,
    sync_window_sec: int = 60,
) -> dict[str, object]:
    """Compute zero-filled UTC bins, z-score burst windows, inter-arrival stats, and co-bursts."""
    if not posts:
        return {"post_count": 0, "bins": [], "burst_bins": [], "sync_events": []}
    if bin_minutes < 1:
        raise ValueError("bin_minutes must be >= 1.")

    parsed: list[tuple[datetime, str, str, str]] = []
    per_account_ts: dict[str, list[datetime]] = defaultdict(list)

    for row in posts:
        utc_str = normalize_timestamp_utc(row["created_utc"])
        dt = datetime.fromisoformat(utc_str.replace("Z", "+00:00"))
        aid = row.get("author_id", "").strip()
        tags = row.get("hashtags", "").strip()
        pid = row.get("post_id", "").strip()
        parsed.append((dt, aid, tags, pid))
        if aid:
            per_account_ts[aid].append(dt)

    parsed.sort(key=lambda item: item[0])
    start_dt = parsed[0][0]
    end_dt = parsed[-1][0]

    def floor_bin(dt: datetime) -> datetime:
        epoch_min = int(dt.timestamp()) // 60
        floored_min = (epoch_min // bin_minutes) * bin_minutes
        return datetime.fromtimestamp(floored_min * 60, tz=timezone.utc)

    first_bin = floor_bin(start_dt)
    last_bin = floor_bin(end_dt)

    bin_counts: Counter[datetime] = Counter()
    bin_tags: dict[datetime, Counter[str]] = defaultdict(Counter)
    for dt, _, tags, _ in parsed:
        b = floor_bin(dt)
        bin_counts[b] += 1
        for tag in [t.strip() for t in tags.split(";") if t.strip()]:
            bin_tags[b][tag] += 1

    bins_list: list[dict[str, object]] = []
    cur = first_bin
    counts_seq: list[int] = []
    while cur <= last_bin:
        c = bin_counts.get(cur, 0)
        counts_seq.append(c)
        top_tag = bin_tags[cur].most_common(1)[0][0] if cur in bin_tags else ""
        bins_list.append(
            {
                "bin_start_utc": cur.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "count": c,
                "top_hashtag": top_tag,
            }
        )
        cur += timedelta(minutes=bin_minutes)

    mean_c = statistics.fmean(counts_seq)
    std_c = statistics.pstdev(counts_seq)
    bursts: list[dict[str, object]] = []
    for entry in bins_list:
        cnt = int(str(entry["count"]))
        z = ((cnt - mean_c) / std_c) if std_c > 0 else 0.0
        entry["z_score"] = round(z, 3)
        if z >= z_threshold:
            bursts.append(dict(entry))

    # Diurnal UTC hour histogram (00..23)
    hour_hist = Counter(dt.hour for dt, _, _, _ in parsed)
    diurnal = {f"{h:02d}": hour_hist.get(h, 0) for h in range(24)}

    # Account inter-arrival summary for accounts with >= 5 posts
    account_cadence: list[dict[str, object]] = []
    for aid, dts in per_account_ts.items():
        if len(dts) < 5:
            continue
        dts_sorted = sorted(dts)
        gaps = [
            (dts_sorted[i + 1] - dts_sorted[i]).total_seconds() for i in range(len(dts_sorted) - 1)
        ]
        account_cadence.append(
            {
                "account_id": aid,
                "post_count": len(dts),
                "min_gap_sec": round(min(gaps), 1),
                "mean_gap_sec": round(statistics.fmean(gaps), 1),
                "std_gap_sec": round(statistics.pstdev(gaps), 1),
            }
        )
    account_cadence.sort(key=lambda r: float(str(r["std_gap_sec"])))

    # Lockstep cross-account synchronization detection on shared hashtags inside sync_window_sec
    tag_events: dict[str, list[tuple[datetime, str]]] = defaultdict(list)
    for dt, aid, tags, _ in parsed:
        for tag in [t.strip() for t in tags.split(";") if t.strip()]:
            tag_events[tag].append((dt, aid))

    sync_events: list[dict[str, object]] = []
    for tag, evs in tag_events.items():
        i = 0
        for j in range(len(evs)):
            while (evs[j][0] - evs[i][0]).total_seconds() > sync_window_sec:
                i += 1
            window_accts = {evs[k][1] for k in range(i, j + 1) if evs[k][1]}
            if len(window_accts) >= 5:
                sync_events.append(
                    {
                        "hashtag": tag,
                        "window_start_utc": evs[i][0].strftime("%Y-%m-%dT%H:%M:%SZ"),
                        "window_end_utc": evs[j][0].strftime("%Y-%m-%dT%H:%M:%SZ"),
                        "distinct_accounts": len(window_accts),
                        "sample_accounts": sorted(window_accts)[:8],
                    }
                )
    # Deduplicate overlapping windows by (hashtag, hour_prefix)
    dedup_sync: list[dict[str, object]] = []
    best_by_slot: dict[tuple[str, str], dict[str, object]] = {}
    for ev in sync_events:
        slot = (str(ev["hashtag"]), str(ev["window_start_utc"])[:13])
        prev = best_by_slot.get(slot)
        if prev is None or int(str(ev["distinct_accounts"])) > int(str(prev["distinct_accounts"])):
            best_by_slot[slot] = ev
    dedup_sync = sorted(best_by_slot.values(), key=lambda e: -int(str(e["distinct_accounts"])))

    return {
        "disclaimer": (
            "Temporal synchronization can reflect legitimate breaking news or scheduled RSS "
            "as well as coordinated activity; verify alternative causes first."
        ),
        "post_count": len(parsed),
        "bin_minutes": bin_minutes,
        "bin_count": len(bins_list),
        "baseline_mean": round(mean_c, 3),
        "baseline_std": round(std_c, 3),
        "z_threshold": z_threshold,
        "burst_bins": bursts,
        "diurnal_utc_histogram": diurnal,
        "tightest_cadence_accounts": account_cadence[:10],
        "sync_events": dedup_sync[:15],
        "bins": bins_list,
    }


def export_timeline_svg(report: dict[str, object], output_path: Path) -> None:
    """Render a clean zero-based UTC bar chart SVG highlighting z-score burst windows."""
    bins = report.get("bins", [])
    assert isinstance(bins, list)
    width, height = 760, 260
    pad_l, pad_b, pad_t = 48, 36, 36
    plot_w = width - pad_l - 20
    plot_h = height - pad_b - pad_t
    max_c = max((int(str(b["count"])) for b in bins), default=1)
    max_c = max(1, max_c)
    thresh = float(str(report.get("z_threshold", 2.5)))

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">',
        f'<rect width="{width}" height="{height}" fill="#0f172a"/>',
        '<text x="380" y="22" fill="#f8fafc" font-size="13" font-family="DejaVu Sans, Arial" '
        'text-anchor="middle">UTC Posting Timeline &amp; Burst Z-Score Anomalies</text>',
        f'<line x1="{pad_l}" y1="{pad_t + plot_h}" x2="{pad_l + plot_w}" '
        f'y2="{pad_t + plot_h}" stroke="#64748b" stroke-width="1"/>',
    ]
    n = max(1, len(bins))
    bar_w = max(2.0, plot_w / n - 1.0)
    for idx, b in enumerate(bins):
        cnt = int(str(b["count"]))
        z = float(str(b.get("z_score", 0.0)))
        bh = (cnt / max_c) * plot_h
        x = pad_l + idx * (plot_w / n)
        y = pad_t + plot_h - bh
        color = "#f43f5e" if z >= thresh else "#38bdf8"
        lines.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{max(1.0, bh):.1f}" '
            f'fill="{color}"/>'
        )
    lines.append("</svg>")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-temporal."""
    parser = argparse.ArgumentParser(
        prog="osint-temporal",
        description="UTC temporal binning, z-score burst, and lockstep synchronization analyzer.",
    )
    parser.add_argument("posts_file", type=Path, help="Input posts.json or posts.csv")
    parser.add_argument("-o", "--output", type=Path, required=True, help="JSON summary output")
    parser.add_argument("--bin-minutes", type=int, default=60)
    parser.add_argument("--z-threshold", type=float, default=2.5)
    parser.add_argument("--sync-window-sec", type=int, default=60)
    parser.add_argument("--svg", type=Path, default=None)
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-temporal."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        posts = load_posts(args.posts_file)
        report = analyze_temporal_activity(
            posts,
            bin_minutes=args.bin_minutes,
            z_threshold=args.z_threshold,
            sync_window_sec=args.sync_window_sec,
        )
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
        if args.svg is not None:
            export_timeline_svg(report, args.svg)
        print(
            json.dumps(
                {
                    "post_count": report["post_count"],
                    "burst_bins": len(report["burst_bins"]),  # type: ignore[arg-type]
                    "sync_events": len(report["sync_events"]),  # type: ignore[arg-type]
                    "math_check_nan": math.isnan(float(str(report["baseline_mean"]))),
                },
                indent=2,
            )
        )
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
