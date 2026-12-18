"""Setup script for LAB-05-04."""

from __future__ import annotations

import hashlib
import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-05-04"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(LAB_DIR / "fixtures" / "hibp_mock_feed.json", WORK_DIR / "hibp_mock_feed.json")

    # Build safe offline k-anonymity range bucket fixture for synthetic dummy token
    dummy_digest = hashlib.sha1(b"synthetic-demo-token-2026").hexdigest().upper()
    prefix, suffix = dummy_digest[:5], dummy_digest[5:]
    (WORK_DIR / f"range_{prefix}.txt").write_text(
        f"000111222333444555666777888999AAAABBB:12\n{suffix}:42\nFFFEEDDDCCCBBBAAA99988877766655544433:3\n",
        encoding="utf-8",
    )
    print(f"[OK] LAB-05-04 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
