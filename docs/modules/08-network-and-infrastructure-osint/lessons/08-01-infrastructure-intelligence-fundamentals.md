# Lesson 08-01: Infrastructure Intelligence Fundamentals

**Lesson ID:** `08-01` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `01-01`, `02-06`, `04-02` | **GOSI Alignment:** `GOSI-OBJ-01`, `GOSI-OBJ-02`, `GOSI-OBJ-05`

## Learning Objectives
1. Differentiate *passive collection*, *direct network interaction*, *authorized asset assessment*, and *local laboratory execution* across network investigations.
2. Construct an initial external infrastructure model linking domains, IP prefixes, Autonomous Systems, certificates, and mail exchanges.
3. Explain why co-located IP addresses, nameservers, or CDN certificates fail to establish shared organizational control on their own.

---

## 1. Introduction & Strategic Role in OSINT
Every public digital presence rests on tangible technical plumbing: registered domain names (`example.org`), authoritative DNS zones, Autonomous System routing announcements, TLS public-key certificates, HTTP servers, and email exchange fleets. **Network and Infrastructure OSINT** examines those machine-readable registries, routing advertisements, and protocol handshakes to inventory organizational footprints, triage malicious lookalike infrastructure, validate threat reports, and protect public-interest infrastructure from blind spots.

Unlike social media profiles—which frequently rely on changeable aliases or subjective narrative framing—network infrastructure obeys strict internet standards (`RFC 1035` DNS, `RFC 4271` BGP, `RFC 5280` X.509, `RFC 7483` RDAP). Yet standardization creates a subtle cognitive hazard: analysts often mistake *topological adjacency* (two hosts appearing on the same IPv4 `/32` behind a reverse proxy) for *common human ownership*. Learning infrastructure OSINT correctly means mastering both the low-level protocols and their multi-tenant ambiguity rules.

## 2. Fundamental Concepts & Operational Scoping

```mermaid
flowchart LR
    P["1. Passive Archives (CT logs, pDNS, RDAP, RIS)"] --> C["No packets hit target infrastructure"]
    D["2. Direct Query (dig A, TLS handshake, HTTP GET)"] --> R["Single protocol request logged by target"]
    A["3. Authorized Assessment (Explicit Written Scope)"] --> S["Full asset inventory within rate limits"]
    L["4. Local Sandbox (Offline pcap, .eml, JSON, RFC 5737)"] --> Z["Zero external emission"]
```

| Investigation Tier | Technical Definition | Typical Tools / Sources | Legal & OPSEC Implication |
|---|---|---|---|
| **Passive Collection** | Querying independent third-party telemetry, logs, and internet registries | `crt.sh`, `RouteViews`, `RIPE RIS`, `RDAP`, passive DNS, `Shodan` cached indexes | Zero direct packets touch the target host; third-party platform still logs *your* query |
| **Direct Network Interaction** | Transmitting single standards-compliant requests directly to an asset | `dig @ns.org.example`, `curl -I`, `openssl s_client` | Target firewalls, DNS logs, and access logs observe investigator source IP and timing |
| **Authorized Asset Assessment** | Defensive external attack-surface mapping under explicit organizational permission | `Subfinder`, `DNSx`, authorized inventory scripts | Strictly bound by written scope, rate caps, and exclusion lists |
| **Local Laboratory Activity** | Analyzing captured `.pcap`, `.eml`, PEM chains, or RFC 5737/3849 fixtures | `osint-dns`, `osint-x509`, `osint-eml`, `osint-asn` | 100% reproducible, zero external exposure, ideal for training |

> **Ethical & Legal Boundary:** Technical reachability never implies permission. Running invasive port/vulnerability scanners, brute-forcing directory paths outside written authorization, or attempting to circumvent CDN origin protections violates law (`CFAA` / computer misuse statutes) and `ETHICS.md`.

## 3. Technical Architecture of the External Footprint
An organization's internet exposure maps across five interdependent layers:
1. **Control & Naming Layer**: ICANN registrars, EPP locks, `RDAP` records, and parent DNS delegation (`NS`, `SOA`).
2. **Routing & Addressing Layer**: RIR blocks (`198.51.100.0/24`), BGP prefixes, and origin Autonomous Systems (`AS64520`).
3. **Transport & Identity Layer**: TLS servers, X.509 certificate chains, Certificate Transparency logs, and `CAA` policies.
4. **Application & Content Layer**: HTTP headers, `CNAME` SaaS endpoints, web scripts, and public object storage.
5. **Messaging Layer**: `MX` gateways, `SPF`, `DKIM`, `DMARC`, and outbound SMTP relay chains.

A single business change—say spinning up `status.org.example`—leaves coordinated traces across CT logs, DNS `CNAME` records, HTTP headers, and sometimes `SPF` includes. Correlating *multiple independent layers* across *overlapping timestamps* converts raw protocol artifacts into reliable intelligence.

## 4. Practical Demonstration (`Local processing`)

```bash
# Local processing: inspect a saved JSON infrastructure summary using standard CLI tools
python3 - <<'PY'
import ipaddress, json
sample = {"domain": "portal.org.example", "ip": "198.51.100.42", "shared_cdn": True}
ip = ipaddress.ip_address(sample["ip"])
print(json.dumps({"domain": sample["domain"], "is_global": ip.is_global, "shared_cdn": sample["shared_cdn"]}, indent=2))
PY
```

**Expected Output & Interpretation:** `198.51.100.42` belongs to RFC 5737 `TEST-NET-2` (Python `is_global == False`). Whenever `shared_cdn` is true, any other domain mapping to `198.51.100.42` represents a co-tenant rather than confirmed co-ownership.

## 5. Common Mistakes, Limitations & Alternatives
- **Mistake 1 — Blind Active Scanning**: Running noisy enumerators immediately against third-party assets instead of checking passive CT logs and RDAP first.
- **Mistake 2 — Reverse-IP Hallucination**: Assuming 400 domains on a cloud load balancer share corporate control.
- **Limitation**: Commercial infrastructure search engines (`Shodan`, `Censys`) hold stale snapshots (days to weeks old); direct authorized validation confirms live state.
- **Alternative**: When investigating sensitive incidents, extract evidence exclusively from local `.eml` exports, archival WARCs, and public BGP/CT logs before sending a single live DNS query.

## 6. Knowledge Check & Key Takeaways
1. *Question:* Which action leaves packets directly inside an unnotified third party's authoritative DNS query log—reading a `crt.sh` JSON export or executing `dig @ns1.target.test txt`? *Answer:* `dig @ns1.target.test` is direct interaction touching the authoritative nameserver.
2. *Key Takeaway:* Scope comes first, passive precedes active, and shared hosting/CDN topology is an exclusion filter rather than proof of attribution.

## 7. References & Next Steps
- IETF `RFC 5737` (IPv4 Documentation Blocks) & `RFC 6761` (Special-Use Domain Names): [https://datatracker.ietf.org/doc/html/rfc5737](https://datatracker.ietf.org/doc/html/rfc5737)
- **Next Lesson:** [08-02: TCP/IP and Internet Architecture](08-02-tcp-ip-and-internet-architecture.md)
