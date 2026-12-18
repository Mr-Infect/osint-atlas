# Lesson 08-02: TCP/IP and Internet Architecture

**Lesson ID:** `08-02` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `00-03`, `08-01` | **GOSI Alignment:** `GOSI-OBJ-05`

## Learning Objectives
1. Map network encapsulation across the 4-layer TCP/IP suite and 7-layer OSI conceptual reference model.
2. Differentiate TCP, UDP, and ICMP protocol behavior alongside common server port expectations and operational caveats.
3. Explain how NAT, Carrier-Grade NAT (CGNAT), Internet Exchange Points (IXPs), and multi-tenant hosting affect IP attribution.

---

## 1. Introduction & Architecture Models
Internet protocols decouple physical transmission wires from end-to-end applications through layered encapsulation. Understanding what each header guarantees—and what can be spoofed or rewritten mid-path—prevents catastrophic investigative misreadings of packet logs, access logs, and traceroutes.

```
Application Layer  (HTTP, DNS, SMTP, TLS)         <-- Hostnames, User-Agent, SNI
Transport Layer    (TCP: reliable stream | UDP)   <-- Source/Dest Ports (80, 443, 53, 25)
Internet Layer     (IPv4, IPv6, ICMP)             <-- Source/Dest IP, TTL/Hop Limit
Link Layer         (Ethernet / Wi-Fi)             <-- Local LAN MAC only (stripped at L3 router!)
```

Notice a crucial rule for digital forensics and OSINT: **Layer-2 Ethernet MAC addresses never traverse Layer-3 IP routers across the public internet.** An external access log only observes the outermost IP address presented after NAT gateways, proxies, or VPN exit nodes.

## 2. Internal Mechanics: IPv4/IPv6, TCP, UDP, and ICMP
- **IPv4 vs. IPv6 (`RFC 791` / `RFC 8200`)**: IPv4 provides 32-bit addresses (~4.29 billion total), exhausting unallocated free pools and driving widespread Network Address Translation (`NAT`). IPv6 expands addressing to 128 bits (`3.4 x 10^38`), eliminating most client-side NAT while introducing temporary Privacy Extensions (`RFC 8981`) that rotate lower 64-bit interface identifiers so home clients avoid static tracking.
- **TCP (`RFC 9293`)**: Stateful connection-oriented delivery built on a **3-way handshake** (`SYN` -> `SYN-ACK` -> `ACK`). Because the responder echoes an unpredictable Initial Sequence Number back in `SYN-ACK`, blind off-path TCP IP spoofing fails reliably in standard connections—making completed TCP handshakes (`SMTP`, `HTTPS`) substantially harder to spoof than single-packet UDP!
- **UDP (`RFC 768`)**: Connectionless datagrams (`DNS` port 53, `QUIC` port 443, `NTP` port 123). Without a 3-way handshake, raw UDP source IPs can be forged easily unless authenticated at the application layer or filtered at ISP ingress (`BCP 38`).
- **ICMP (`RFC 792`)**: Control/diagnostic messaging (`Echo Request/Reply`, `Time Exceeded`) driving `ping` and `traceroute`. Firewalls routinely drop or rate-limit ICMP; absence of ping replies never proves a host is offline.

## 3. Common Ports vs. Service Assumptions

| Port / Protocol | Default Service | OSINT Analytical Value & Misconception Guardrail |
|---|---|---|
| `22/TCP` | SSH | Remote admin fingerprint (`OpenSSH` banner versions); administrators frequently relocate port 22 |
| `25/TCP`, `587/TCP` | SMTP / Submission | Server-to-server mail (`25`) vs authenticated user submission (`587`) |
| `53/UDP,TCP` | DNS | UDP for small standard queries; TCP for responses >512/EDNS0 bytes or authorized zone transfers (`AXFR`) |
| `80/TCP`, `443/TCP` | HTTP / HTTPS (TLS) | Web banners, redirects, TLS cert SANs (`443` also carries QUIC over `443/UDP`) |
| `3389/TCP` | RDP | Frequently targeted remote desktop interface flagged on authorized internet exposure audits |

*Warning:* Port numbers are pure convention. Shodan or authorized banner inspections match protocol parsers against response payloads, never relying blindly on port numbers alone.

## 4. Public vs. Private Addressing, NAT, CGNAT & Hosting Infrastructure
- **Private (`RFC 1918`)**: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` are unroutable on the public internet. Seeing `192.168.1.44` in an email `Received:` header reflects an internal sender hop, not a global IP.
- **CGNAT (`RFC 6598`)**: `100.64.0.0/10` isolates mobile carrier/ISP internal translation pools before subscribers exit via a shared public NAT gateway. Hundreds of unrelated mobile phones share a single public IP simultaneously!
- **ISPs, IXPs & Cloud Multi-Tenancy**: Traffic crosses local access ISPs into Transit backbones or public **Internet Exchange Points (IXPs)** where networks peer directly. Meanwhile, cloud elastic IPs reassign rapidly across customers.

## 5. Safe Local Commands (`Local processing`) & Expected Outputs

```bash
# Local processing: inspect local host listening sockets without scanning third parties
ss -tulnp | head -n 10
```

Look for `Local Address:Port` bound to `127.0.0.1` (loopback-only services, safe from WAN exposure) versus `0.0.0.0` (all interfaces). In an authorized audit, every unexpected `0.0.0.0:<port>` warrants firewall review.

## 6. Common Mistakes & Limitations
- **Attribution Error**: Treating an observed IP address (`203.0.113.15`) as identifying one household or employee—when behind NAT/CGNAT/university Wi-Fi/corporate proxy, one public IP masks thousands of concurrent users.
- **Traceroute Misreading**: Asymmetric routing paths (packets leave via ISP A and return via ISP B) and MPLS tunnel hiding cause `traceroute` hops to look paradoxical; never infer exact city location purely from router interface DNS strings without latency checks.

## 7. Key Takeaways & References
- Layer-3 IPs cross public routers; Layer-2 MACs stop at the first gateway. Completed TCP handshakes validate source IP reachability against casual spoofing, unlike stateless UDP.
- IETF `RFC 1918` (Address Allocation for Private Internets) & `RFC 6598` (Shared Address Space): [https://datatracker.ietf.org/doc/html/rfc1918](https://datatracker.ietf.org/doc/html/rfc1918)
- **Next Lesson:** [08-03: IP Addressing, CIDR, and Subnetting](08-03-ip-addressing-cidr-and-subnetting.md)
