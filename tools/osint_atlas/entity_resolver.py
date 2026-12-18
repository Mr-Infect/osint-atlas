"""Explainable entity resolution & record linkage engine (stdlib-only, O(n log n) via blocking).

Implements canonicalization, multi-pass blocking, exact/Levenshtein/Jaro-Winkler/Token-Jaccard
scoring, asymmetric conflict penalties, three-zone adjudication, and CSV/JSON output.

Note: Confidence/similarity scores are analytical prioritization metrics for human
review, never definitive proof that two real or synthetic profiles share an owner.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

LEGAL_STOPWORDS = frozenset({"inc", "llc", "ltd", "corp", "systems", "logistics", "group", "co"})


@dataclass(frozen=True)
class FeatureWeights:
    """Configurable normalized feature weights summing roughly to 1.0."""

    email_exact: float = 0.35
    phone_exact: float = 0.25
    username_jw: float = 0.20
    full_name_token: float = 0.12
    organization_jaccard: float = 0.08
    birth_year_conflict_penalty: float = 0.30
    distinct_org_domain_penalty: float = 0.18


@dataclass(frozen=True)
class LinkCandidate:
    """Explainable linkage score and rationale between two records."""

    left_id: str
    right_id: str
    score: float
    decision_band: str
    feature_breakdown: dict[str, float]
    conflicts: list[str]
    explanation: str


def canonicalize_handle(raw: str) -> str:
    """Lowercase alphanumeric handle stem for delimiter-insensitive comparison."""
    return re.sub(r"[^a-z0-9]", "", raw.strip().lower())


def canonicalize_email(raw: str) -> tuple[str, str, str]:
    """Return `(base_local, domain, canonical_email)` stripping RFC 5233 `+tag`."""
    cleaned = raw.strip().lower()
    if "@" not in cleaned:
        return ("", "", "")
    local, dom = cleaned.rsplit("@", 1)
    base_local = local.split("+", 1)[0]
    return (base_local, dom, f"{base_local}@{dom}")


def _tokenize(text: str, drop_legal: bool = False) -> set[str]:
    tokens = set(re.findall(r"[a-z0-9]+", text.lower()))
    if drop_legal:
        tokens -= LEGAL_STOPWORDS
    return tokens


def levenshtein_distance(a: str, b: str) -> int:
    """Compute exact Levenshtein edit distance using O(min(|a|, |b|)) rolling memory."""
    if a == b:
        return 0
    if len(a) < len(b):
        a, b = b, a
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ch_a in enumerate(a, start=1):
        curr = [i]
        for j, ch_b in enumerate(b, start=1):
            cost = 0 if ch_a == ch_b else 1
            curr.append(min(curr[-1] + 1, prev[j] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1]


def levenshtein_similarity(a: str, b: str) -> float:
    """Normalized Levenshtein similarity in `[0.0, 1.0]`."""
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return 1.0 - (levenshtein_distance(a, b) / max(len(a), len(b)))


def jaro_winkler(a: str, b: str, prefix_weight: float = 0.1) -> float:
    """Compute Jaro-Winkler similarity bounded in `[0.0, 1.0]`."""
    if a == b:
        return 1.0
    len_a, len_b = len(a), len(b)
    if len_a == 0 or len_b == 0:
        return 0.0

    match_dist = max(0, max(len_a, len_b) // 2 - 1)
    a_matched = [False] * len_a
    b_matched = [False] * len_b
    matches = 0
    for i in range(len_a):
        start = max(0, i - match_dist)
        end = min(len_b, i + match_dist + 1)
        for j in range(start, end):
            if not b_matched[j] and a[i] == b[j]:
                a_matched[i] = True
                b_matched[j] = True
                matches += 1
                break
    if matches == 0:
        return 0.0

    transpositions = 0
    k = 0
    for i in range(len_a):
        if not a_matched[i]:
            continue
        while not b_matched[k]:
            k += 1
        if a[i] != b[k]:
            transpositions += 1
        k += 1

    jaro = (
        (matches / len_a) + (matches / len_b) + ((matches - transpositions / 2.0) / matches)
    ) / 3.0
    prefix = 0
    for ch_a, ch_b in zip(a[:4], b[:4], strict=False):
        if ch_a == ch_b:
            prefix += 1
        else:
            break
    return min(1.0, jaro + prefix * prefix_weight * (1.0 - jaro))


def token_jaccard(a: str, b: str, drop_legal: bool = False) -> float:
    """Order-invariant Jaccard token similarity in `[0.0, 1.0]`."""
    ta = _tokenize(a, drop_legal=drop_legal)
    tb = _tokenize(b, drop_legal=drop_legal)
    if not ta and not tb:
        return 1.0
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def token_sort_similarity(a: str, b: str) -> float:
    """Sort alphanumeric tokens alphabetically, then compute Jaro-Winkler similarity."""
    sa = " ".join(sorted(_tokenize(a)))
    sb = " ".join(sorted(_tokenize(b)))
    return jaro_winkler(sa, sb)


def score_record_pair(
    left: dict[str, str],
    right: dict[str, str],
    weights: FeatureWeights | None = None,
    *,
    auto_threshold: float = 0.72,
    review_threshold: float = 0.55,
) -> LinkCandidate:
    """Score two normalized identity records cleanly with explainable conflict adjustments."""
    w = weights or FeatureWeights()
    _, l_dom, l_email = canonicalize_email(left.get("email", ""))
    _, r_dom, r_email = canonicalize_email(right.get("email", ""))

    email_sim = 1.0 if (l_email and r_email and l_email == r_email) else 0.0
    l_phone = left.get("phone_e164", "").strip()
    r_phone = right.get("phone_e164", "").strip()
    phone_sim = 1.0 if (l_phone and r_phone and l_phone == r_phone) else 0.0

    l_user = canonicalize_handle(left.get("username", ""))
    r_user = canonicalize_handle(right.get("username", ""))
    user_sim = jaro_winkler(l_user, r_user) if (l_user and r_user) else 0.0

    name_sim = token_sort_similarity(left.get("full_name", ""), right.get("full_name", ""))
    org_sim = token_jaccard(
        left.get("organization", ""), right.get("organization", ""), drop_legal=True
    )

    conflicts: list[str] = []
    penalty = 0.0

    l_birth = left.get("birth_year", "").strip()
    r_birth = right.get("birth_year", "").strip()
    if l_birth.isdigit() and r_birth.isdigit() and abs(int(l_birth) - int(r_birth)) >= 2:
        conflicts.append(f"birth_year_mismatch({l_birth}!={r_birth})")
        penalty += w.birth_year_conflict_penalty

    l_org_dom = left.get("org_domain", "").strip().lower()
    r_org_dom = right.get("org_domain", "").strip().lower()
    if (l_org_dom and r_org_dom and l_org_dom != r_org_dom) or (
        l_dom
        and r_dom
        and l_dom != r_dom
        and "example.org" not in (l_dom, r_dom)
        and "example.com" not in (l_dom, r_dom)
    ):
        conflicts.append("distinct_org_domains")
        penalty += w.distinct_org_domain_penalty

    # Re-normalize positive contribution over present identifying fields
    # so omitted optional phones do not crush recall.
    raw_pos = (
        w.email_exact * email_sim
        + w.phone_exact * phone_sim
        + w.username_jw * user_sim
        + w.full_name_token * name_sim
        + w.organization_jaccard * org_sim
    )
    active_weight = w.username_jw + w.full_name_token + w.organization_jaccard
    if l_email and r_email:
        active_weight += w.email_exact
    if l_phone and r_phone:
        active_weight += w.phone_exact
    normalized_pos = (raw_pos / active_weight) if active_weight > 0 else 0.0
    final_score = round(max(0.0, min(1.0, normalized_pos - penalty)), 4)

    if final_score >= auto_threshold and not conflicts:
        band = "candidate_link"
    elif final_score >= review_threshold:
        band = "clerical_review"
    else:
        band = "non_match"

    breakdown = {
        "email_exact": round(email_sim, 3),
        "phone_exact": round(phone_sim, 3),
        "username_jw": round(user_sim, 3),
        "full_name_token_sort": round(name_sim, 3),
        "org_jaccard": round(org_sim, 3),
        "conflict_penalty": round(-penalty, 3),
    }
    explanation = f"score={final_score:.2f} ({band}); conflicts={'; '.join(conflicts) or 'none'}"
    return LinkCandidate(
        left_id=left["record_id"],
        right_id=right["record_id"],
        score=final_score,
        decision_band=band,
        feature_breakdown=breakdown,
        conflicts=conflicts,
        explanation=explanation,
    )


def _generate_candidate_pairs(records: list[dict[str, str]]) -> set[tuple[int, int]]:
    """Multi-pass disjunctive blocking over email, phone, and handle/name keys."""
    buckets: dict[str, list[int]] = {}
    for idx, rec in enumerate(records):
        _, _, canon_email = canonicalize_email(rec.get("email", ""))
        if canon_email:
            buckets.setdefault(f"em:{canon_email}", []).append(idx)
        phone = rec.get("phone_e164", "").strip()
        if phone:
            buckets.setdefault(f"ph:{phone}", []).append(idx)
        h_stem = canonicalize_handle(rec.get("username", ""))
        if len(h_stem) >= 4:
            buckets.setdefault(f"hs:{h_stem[:6]}", []).append(idx)
        tokens = sorted(_tokenize(rec.get("full_name", "")))
        if tokens and len(tokens[0]) >= 3:
            dom = rec.get("org_domain", "").strip().lower()[:10]
            buckets.setdefault(f"nm:{tokens[0][:4]}:{dom}", []).append(idx)

    pairs: set[tuple[int, int]] = set()
    for bucket in buckets.values():
        if len(bucket) < 2 or len(bucket) > 150:
            # Skip pathological super-buckets (>150) to guarantee bounded runtime
            continue
        for i in range(len(bucket)):
            for j in range(i + 1, len(bucket)):
                a, b = bucket[i], bucket[j]
                pairs.add((a, b) if a < b else (b, a))
    return pairs


def resolve_csv_records(
    input_csv: Path,
    *,
    auto_threshold: float = 0.72,
    review_threshold: float = 0.55,
    weights: FeatureWeights | None = None,
) -> list[LinkCandidate]:
    """Run blocking + scoring on CSV identity records (ignoring any ground_truth columns)."""
    if not input_csv.is_file():
        raise FileNotFoundError(f"Input CSV not found: {input_csv}")
    with input_csv.open("r", encoding="utf-8", newline="") as f:
        records = [dict(row) for row in csv.DictReader(f)]

    candidate_idxs = _generate_candidate_pairs(records)
    results: list[LinkCandidate] = []
    for i, j in sorted(candidate_idxs):
        scored = score_record_pair(
            records[i],
            records[j],
            weights=weights,
            auto_threshold=auto_threshold,
            review_threshold=review_threshold,
        )
        if scored.decision_band != "non_match":
            results.append(scored)
    results.sort(key=lambda item: (-item.score, item.left_id, item.right_id))
    return results


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-resolve."""
    parser = argparse.ArgumentParser(
        prog="osint-resolve",
        description="Explainable record linkage and entity-resolution scorer with blocking.",
    )
    parser.add_argument("input_csv", type=Path, help="Normalized identity records CSV")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output JSON/CSV file")
    parser.add_argument("--threshold", type=float, default=0.72, help="Candidate link threshold")
    parser.add_argument("--review-threshold", type=float, default=0.55)
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument(
        "--include-review", action="store_true", help="Include clerical_review band in output"
    )
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-resolve."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        all_hits = resolve_csv_records(
            args.input_csv,
            auto_threshold=args.threshold,
            review_threshold=args.review_threshold,
        )
        filtered = (
            all_hits
            if args.include_review
            else [h for h in all_hits if h.decision_band == "candidate_link"]
        )
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.format == "json":
            payload = {
                "disclaimer": (
                    "Similarity scores require human corroboration; "
                    "never treat automated matches as proof."
                ),
                "threshold": args.threshold,
                "candidate_count": len(filtered),
                "links": [asdict(item) for item in filtered],
            }
            args.output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        else:
            with args.output.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        "left_id",
                        "right_id",
                        "score",
                        "decision_band",
                        "conflicts",
                        "explanation",
                    ],
                )
                writer.writeheader()
                for item in filtered:
                    writer.writerow(
                        {
                            "left_id": item.left_id,
                            "right_id": item.right_id,
                            "score": item.score,
                            "decision_band": item.decision_band,
                            "conflicts": "; ".join(item.conflicts),
                            "explanation": item.explanation,
                        }
                    )
        print(json.dumps({"links_emitted": len(filtered), "output": str(args.output)}, indent=2))
        return 0
    except (FileNotFoundError, ValueError, OSError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
