"""Setup script for Lab 00-01: stages isolated evidence copy and SHA256SUMS."""

from __future__ import annotations

import hashlib
import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-00-01"


def main() -> int:
    evidence_dst = WORK_DIR / "evidence"
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    shutil.copytree(LAB_DIR / "fixtures", evidence_dst)

    lines: list[str] = []
    for name in ("company-profile.json", "notice-attachment.txt"):
        digest = hashlib.sha256((evidence_dst / name).read_bytes()).hexdigest()
        lines.append(f"{digest}  {name}")
    # Intentionally record pre-tamper digest for tampered-note.txt
    stale_digest = hashlib.sha256(b"original-unmodified-note\n").hexdigest()
    lines.append(f"{stale_digest}  tampered-note.txt")

    (WORK_DIR / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Staged Lab 00-01 workspace at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
