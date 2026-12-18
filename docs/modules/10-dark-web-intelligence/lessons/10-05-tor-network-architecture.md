# Lesson 10-05: Tor Network Architecture

**Lesson ID:** `10-05` | **Estimated Study Duration:** 100 minutes | **Prerequisites:** `02-07`, `08-02`, `10-04` | **Classification:** Certification Core (`GOSI-OBJ-02`, `SEC497-S5-04`)

## Learning Objectives
1. Explain Tor's distributed design across Clients, Guard Relays, Middle Relays, Exit Relays, Directory Authorities, and Directory Mirrors.
2. Differentiate **Transport Encryption**, **End-to-End Application Encryption**, **Network Anonymity**, and **Application-Layer Privacy**.
3. Diagnose network latency, Exit Relay visibility boundaries, DNS-leak mechanics (`SOCKS5h` vs `SOCKS5`), and global passive correlation limits.

---

## 1. Tor Distributed Relay Architecture
The Tor network (`tor-spec`) provides **low-latency circuit-based anonymity** over TCP by bouncing encrypted connections across three independent volunteer-run relays—separating *who is talking* from *where they are going*:

![Tor Three-Hop Circuit and Layered Encryption](../assets/tor-circuit-and-layered-crypto.svg)

| Tor Component | Role & Visibility | Security Property |
|---|---|---|
| **Guard Relay (`R1`)** | Persistent first hop (`~2–3 months` guard rotation) receiving client's real IP | Knows **Origin IP**, CANNOT read destination or plaintext; persistent guard defends against long-term profiling (`Predecessor Attack`) |
| **Middle Relay (`R2`)** | Forwards encrypted cells from `R1` to `R3` | Knows **neither client IP nor destination server** |
| **Exit Relay (`R3`)** | Egresses Tor back onto public TCP/IP clearnet ports (`80`, `443`) | Knows **Destination IP**, CANNOT identify client IP—**sees plaintext traffic if destination lacks HTTPS!** |
| **Directory Authorities (`9` servers)** | Trusted hardcoded authorities voting hourly on signed **Network Consensus** | Prevent single-entity Sybil route poisoning cleanly via signed majority quorum |
| **Directory Mirrors** | Volunteer relays caching signed Consensus & descriptors to offload authorities | Scale global client bootstrap cleanly |

## 2. Five Distinct Security Layers (Never Conflate Them!)
1. **Tor Link TLS**: Encrypts hop-by-hop TCP connections (`Client<->R1`, `R1<->R2`, `R2<->R3`) protecting against local ISP inspection.
2. **Onion Layered Circuit Keys**: Encrypts payloads three times inside Tor circuits so intermediate relays cannot read end-to-end payload contents.
3. **End-to-End Application Encryption (`HTTPS`/`OpenPGP`)**: Crucial whenever traffic leaves an **Exit Relay**! Plain `http://example.org` over Tor lets the Exit Relay inspect/inject HTML, cookies, and downloads cleanly (`MITM risk at Exit`).
4. **Network Routing Anonymity**: Hides client IP from the destination server (`R3` IP appears in server logs instead).
5. **Application-Layer Privacy**: Browser fingerprinting (`User-Agent`, screen dimensions, Canvas, JavaScript timers) de-anonymizes users cleanly *even over Tor* unless protected by uniform **Tor Browser** anti-fingerprinting (`10-09`)!

## 3. SOCKS5 vs. `SOCKS5h` & DNS Resolution Leaks
Tor exposes a local **SOCKS5 proxy** (`127.0.0.1:9050` daemon / `9150` Tor Browser):
- Using `curl --socks5 127.0.0.1:9050 https://example.org` resolves `example.org` **LOCALLY over your ISP's DNS** before opening the Tor socket (**Critical DNS Leak!**).
- Always use **`curl --socks5-hostname`** (`SOCKS5h`, remote hostname resolution) so the hostname string travels inside the encrypted Tor circuit to the Exit Relay (or onion handler) without ever hitting local UDP/53!

## 4. Trust Boundaries & Performance Limits
- **Global Adversary Limit**: Because Tor optimizes for interactive web latency rather than inserting huge random delays (like mix networks), an adversary observing *both* ingress traffic entering Guard `R1` and egress traffic leaving Exit `R3` can correlate packet timing bursts statistically (`end-to-end traffic correlation`).
- **Bandwidth Limits**: Routing across three continents multiplies RTT latency and restricts streaming/bulk throughput compared to direct fiber.

## 5. References & Next Steps
- Tor Project Protocol Spec (`tor-spec`): [https://spec.torproject.org/](https://spec.torproject.org/).
- **Next Lesson:** [10-06: Onion Routing and Cryptographic Foundations](10-06-onion-routing-and-cryptographic-foundations.md)
