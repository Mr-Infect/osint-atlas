# Lesson 10-07: Tor Circuits, Relays, and Directory Authorities

**Lesson ID:** `10-07` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `10-05`, `10-06` | **Classification:** Advanced Protocol Specialization

## Learning Objectives
1. Interpret Tor Relay Flags (`Guard`, `Exit`, `Fast`, `Stable`, `HSDir`, `Valid`, `BadExit`) inside signed **Directory Consensus** documents (`dir-spec`).
2. Explain weighted path selection rules (`MyFamily`, subnet `/16` diversity, long-lived Entry Guards) preventing collusion by single operators.
3. Differentiate public Exit relays from **Tor Bridges (`obfs4`, `Snowflake`, `WebTunnel`)** used against censorship blocks.

---

## 1. Directory Authorities, Voting & Relay Consensus
Because clients cannot trust unverified peer lists in an adversarial internet, **Directory Authorities** collect signed **Server Descriptors** from relays, test reachability/exit behavior, vote hourly (`minute :00`), and sign one authoritative **Network Consensus** document cached by Directory Mirrors:
- **`Guard` Flag**: High-uptime, high-bandwidth, stable relays eligible as Hop 1. Clients pin **1 primary Entry Guard** for months (`guard_lifetime`) so adversaries spinning up transient relays cannot wait for a client to pick their compromised entry node by chance.
- **`Exit` Flag & Exit Policy**: Relays volunteering to exit toward clearnet TCP ports (`exit-policy` limits SMTP port `25` globally to stop spam abuse!).
- **`BadExit` Flag**: Authorities strip routing eligibility immediately when an Exit relay breaks integrity (e.g., tampering with HTTP binaries or SSL-stripping).
- **`HSDir` Flag**: Relays eligible to hold encrypted **v3 Onion Service Descriptors** inside the distributed hash ring (`10-08`).

## 2. Diversity Constraints on Path Construction
When building a 3-hop circuit (`Guard -> Middle -> Exit`), Tor enforces strict diversity constraints (`path-spec`):
- **Never select two relays in the same `MyFamily`** (declared cross-operator relay groups sharing administration).
- **Never select two relays sharing the exact same IPv4 `/16` subnet** (prevents choosing two colluding relays hosted inside the same small data center!).

## 3. Bridges & Pluggable Transports (`Censorship Circumvention`)
Public Tor Consensus relay IPs are intentionally published so clients can connect—allowing state firewalls to block Guard IPs cleanly. **Bridges** are unlisted entry relays omitted from public consensus, often paired with **Pluggable Transports** (`obfs4` obfuscated byte streams, `Snowflake` WebRTC ephemeral volunteer proxies, `WebTunnel` HTTPS mimicking) so censored human-rights reporters reach the network safely.

## 4. References & Next Steps
- Tor Directory Protocol Specification (`dir-spec`) & Metrics Portal ([https://metrics.torproject.org/](https://metrics.torproject.org/)).
- **Next Lesson:** [10-08: v3 Onion Service Architecture](10-08-v3-onion-service-architecture.md)
