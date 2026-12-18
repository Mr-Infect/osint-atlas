"""Automated verifier for LAB-08-02 (offline + ephemeral loopback DNS responder)."""
from __future__ import annotations

import json
import shutil
import socket
import subprocess
import threading
from pathlib import Path

from osint_atlas.dns_analyzer import analyze_dns_records

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-02"


def _run_loopback_dns_once(ready: threading.Event, port_box: list[int]) -> None:
    """Respond to one UDP/A query for portal.org.example on 127.0.0.1."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("127.0.0.1", 0))
    sock.settimeout(3.0)
    port_box.append(sock.getsockname()[1])
    ready.set()
    try:
        data, addr = sock.recvfrom(1024)
        txid = data[:2]
        idx = 12
        while idx < len(data) and data[idx] != 0:
            idx += 1 + data[idx]
        question = data[12 : idx + 5]
        # Header: QR=1, AA=1, QD=1, AN=1; Answer: pointer 0xc00c, A=1, IN=1, TTL=300, len=4
        hdr = txid + bytes.fromhex("84000001000100000000")
        ans = bytes.fromhex("c00c000100010000012c0004") + socket.inet_aton("198.51.100.10")
        sock.sendto(hdr + question + ans, addr)
    finally:
        sock.close()


def main() -> int:
    raw = json.loads((WORK_DIR / "dns_zone.json").read_text(encoding="utf-8"))
    res = analyze_dns_records(raw["records"], min_ttl_warn=120)
    assert "org.example" in res["dnssec_signed_domains"]  # type: ignore[operator]
    dangling = [c for c in res["external_cnames"] if c["dangling_candidate"]]  # type: ignore[attr-defined]
    assert len(dangling) == 1 and dangling[0]["qname"] == "status.org.example"

    dig_bin = shutil.which("dig")
    if dig_bin:
        ready = threading.Event()
        port_box: list[int] = []
        t = threading.Thread(target=_run_loopback_dns_once, args=(ready, port_box), daemon=True)
        t.start()
        ready.wait(timeout=2.0)
        proc = subprocess.run(
            [
                dig_bin,
                "@127.0.0.1",
                "-p",
                str(port_box[0]),
                "+tries=1",
                "+time=2",
                "portal.org.example",
                "A",
                "+short",
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=5,
        )
        assert "198.51.100.10" in proc.stdout
    print("[PASS] LAB-08-02 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
