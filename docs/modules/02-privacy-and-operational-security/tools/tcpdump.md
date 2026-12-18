# Tool Guide: tcpdump

- **Tool Name**: `tcpdump`
- **Purpose**: Lightweight command-line packet capture and `.pcap` reader ideal for verifying DNS, STUN, and proxy isolation inside low-RAM headless VMs and containers.
- **Official Documentation**: <https://www.tcpdump.org/manpages/tcpdump.1.html>
- **License**: BSD 3-Clause
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, BSD (Windows via WSL2/WinDump alternatives)
- **Architecture & Internal Working Principles**: Compiles Berkeley Packet Filter (BPF) bytecode into the kernel socket filter (`libpcap`) so only matching packets are copied to user space, keeping CPU/RAM minimal.
- **Installation (`Environment modification`)**: Preinstalled on many Linux systems; otherwise `sudo apt install -y tcpdump`.
- **Important Flags**:
  - `-n` / `-nn`: Do **not** resolve IP addresses or port numbers to names (mandatory OPSEC rule to avoid DNS leaks during inspection!).
  - `-r <file.pcap>`: Read offline capture file (`Local processing` | `Read-only`).
  - `-w <out.pcap>`: Write raw packets to capture file for Wireshark analysis.
  - `-i lo` / `-i eth0`: Capture on loopback or specific interface (`Environment modification` / requires privileges).
- **Practical Commands (`Local processing` | `Read-only`)**:
  ```bash
  # Read an offline capture for DNS (53), DoT (853), and STUN (3478) without DNS resolution
  tcpdump -nn -r lab-capture.pcap 'port 53 or port 853 or port 3478'
  ```
- **Output Interpretation**: Check source/destination IPs and ports: plaintext `UDP 53` to an ISP resolver proves DNS left the tunnel; `TCP 9050` on `lo` confirms local Tor SOCKS routing.
- **Limitations & When NOT to Use**: Minimal application-layer decoding compared to Wireshark/tshark; capture on live interfaces requires root/`CAP_NET_RAW`.
- **Free Alternatives**: Wireshark, `tshark`, `ss -tulnp` (socket inspection without packet capture).
- **Associated Labs**: `LAB-02-04` (`GOSI-OBJ-02`).
- **Last Verified Date**: `2026-12-16`
