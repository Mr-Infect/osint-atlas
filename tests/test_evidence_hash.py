"""Tests for osint_atlas.evidence_hash."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from osint_atlas.evidence_hash import compute_file_hash, hash_target, main, verify_hash_list


def test_compute_and_verify_sha256(tmp_path: Path) -> None:
    sample = tmp_path / "artifact.txt"
    sample.write_text("osint-atlas-evidence\n", encoding="utf-8")

    rec = compute_file_hash(sample, algorithm="sha256")
    assert rec.algorithm == "sha256"
    assert len(rec.digest) == 64
    assert rec.size_bytes == len(b"osint-atlas-evidence\n")

    sums = tmp_path / "SHA256SUMS"
    sums.write_text(f"{rec.digest}  artifact.txt\n", encoding="utf-8")

    ok, messages = verify_hash_list(sums, base_dir=tmp_path)
    assert ok is True
    assert messages == ["OK: artifact.txt"]

    sample.write_text("tampered\n", encoding="utf-8")
    ok_after, messages_after = verify_hash_list(sums, base_dir=tmp_path)
    assert ok_after is False
    assert any(m.startswith("MISMATCH: artifact.txt") for m in messages_after)


def test_hash_target_recursive_and_cli_json(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    sub = tmp_path / "sub"
    sub.mkdir()
    (sub / "a.txt").write_text("alpha", encoding="utf-8")
    (tmp_path / "b.txt").write_text("beta", encoding="utf-8")

    records = hash_target(tmp_path, algorithm="blake2b", recursive=True)
    assert len(records) == 2

    rc = main([str(tmp_path), "-r", "--json"])
    assert rc == 0
    out = json.loads(capsys.readouterr().out)
    assert len(out) == 2


def test_unsupported_algorithm_raises(tmp_path: Path) -> None:
    f = tmp_path / "x.txt"
    f.write_text("x", encoding="utf-8")
    with pytest.raises(ValueError, match="Unsupported algorithm"):
        compute_file_hash(f, algorithm="md5")
