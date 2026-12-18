# Tool Guide: `Wireshark` (DNS, TLS & BGP Capture Analysis)

*Extends [Module 02 Wireshark Guide](../../02-privacy-and-operational-security/tools/wireshark.md) for Module 08 offline `.pcap` forensics.*

- **Official Documentation**: [Wireshark Display Filter Reference](https://www.wireshark.org/docs/dfref/) | **License**: GPL-2.0 | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (when inspecting offline `.pcapng` captures).

## Essential Infrastructure Display Filters
- `dns && !mdns`: Isolate unicast DNS queries, `rcode`, `ttl`, and `RRSIG` lengths.
- `tls.handshake.type == 1`: Inspect outgoing client `Server Name Indication` (`tls.handshake.extensions_server_name`).
- `tls.handshake.type == 11`: Inspect cleartext TLS 1.2 Server Certificate chains (note TLS 1.3 encrypts certificate messages!).
- `bgp.type == 2`: Inspect BGP `UPDATE` path attributes (`AS_PATH`, withdrawn prefixes) inside research capture files (`08-09`).

## Limitations
Wireshark cannot decrypt TLS 1.3 server certificates or application payloads from passive captures unless session keys (`SSLKEYLOGFILE`) are captured locally inside your own research VM (`02-04`).
