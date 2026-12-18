# Tool Guide: Wireshark

- **Tool Name**: Wireshark
- **Purpose**: Graphical network protocol analyzer for dissecting packet captures (`.pcap` / `.pcapng`) to verify VPN/Tor encapsulation, detect plaintext DNS leaks, and audit WebRTC/STUN UDP traffic.
- **Official Documentation**: <https://www.wireshark.org/docs/wsug_html/>
- **License**: GNU GPL v2+
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows
- **Architecture & Internal Working Principles**: Uses `libpcap`/`Npcap` for capture via `dumpcap` (least-privilege capture binary) and modular protocol dissectors (`dns`, `tls`, `http`, `stun`) to decode layered frames offline or live.
- **Installation (`Environment modification`)**: `sudo apt install -y wireshark` (Linux) or download from <https://www.wireshark.org/>.
- **Important Display Filters (`Local processing` | `Read-only`)**:
  - `dns`: Show all unencrypted DNS queries/responses.
  - `stun`: Reveal WebRTC STUN binding requests bypassing TCP proxies!
  - `tls.handshake.type == 1`: Inspect TLS `ClientHello` SNI hostnames and cipher suites.
  - `http.request`: Inspect plaintext HTTP headers.
- **Practical CLI Companion (`tshark`, `Local processing` | `Read-only`)**:
  ```bash
  tshark -n -r capture.pcapng -Y "dns or stun" -T fields -e frame.time_utc -e ip.src -e ip.dst -e dns.qry.name
  ```
- **Output Interpretation**: Seeing `ip.dst == <ISP_DNS>` on UDP/53 while a VPN is supposedly active confirms a **DNS leak**; seeing `stun` packets to an external IP confirms **WebRTC UDP bypass**.
- **Limitations & When NOT to Use**: Cannot inspect encrypted TLS/Tor payload bodies without session keys; do not run live promiscuous capture on shared corporate/public networks without authorization.
- **Free Alternatives**: `tcpdump` (CLI, lightweight for 4 GB RAM systems), Termshark.
- **Associated Labs**: `LAB-02-04` (`GOSI-OBJ-02`).
- **Last Verified Date**: `2026-12-16`
