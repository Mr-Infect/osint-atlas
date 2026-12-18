# Tool Guide: `tcpdump` (Lightweight Infrastructure Packet Capture)

*Extends [Module 02 `tcpdump` Guide](../../02-privacy-and-operational-security/tools/tcpdump.md) for Module 08 protocol verification.*

- **Official Documentation**: [tcpdump Manpage](https://www.tcpdump.org/manpages/tcpdump.1.html) | **License**: BSD-3-Clause | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (offline `-r` reads or local lab loopback sniffing).

## Focused Commands
```bash
# Local processing: inspect DNS UDP/53 traffic safely from a pre-captured lab pcap
tcpdump -nn -r lab_capture.pcap 'port 53' | head -n 20
```
- `-nn`: Disables slow/noisy DNS and port-name resolution during capture reads—preventing passive analysis from triggering unsolicited live PTR lookups (`02-06`)!

## Limitations
Always add `-nn` during offline capture triage; without `-n`, `tcpdump` silently issues live reverse-DNS requests for captured IPs, leaking investigation targets to your DNS resolver!
