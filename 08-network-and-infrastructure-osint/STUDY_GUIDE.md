# Module 08 — Study Guide & Recommended Sequence

## Suggested Study Pacing (30–38 Hours Total)

| Phase | Lessons & Labs | Estimated Hours | Core Mastery Goal |
|---|---|---|---|
| **Part 1: Packets, CIDR & DNS (`08-01`–`08-06`)** | `08-01`..`08-06`, `LAB-08-01`, `LAB-08-02` | 10–12 hrs | Manual subnet math, DNS hierarchy, 13 record types, DNSSEC, passive DNS timelines |
| **Part 2: Registries, BGP & PKI (`08-07`–`08-12`)** | `08-07`..`08-12`, `LAB-08-03`, `LAB-08-04`, `LAB-08-05`, `LAB-08-06` | 10–13 hrs | RDAP JSON & EPP status, 5 RIRs, `AS_PATH` & RPKI, OpenSSL X.509, CT Merkle & SAN noise |
| **Part 3: Web, Email, Cloud & Synthesis (`08-13`–`08-18`)** | `08-13`..`08-18`, `LAB-08-07`, `LAB-08-08`, Case Studies `cs-08-01`..`03` | 10–13 hrs | HTTP headers, `.eml` `Received:`/`SPF`/`DKIM`/`DMARC`, CDN multi-tenancy, CTI graphs & `module-08-questions.json` |

## Practical Study Tips

- **Compute Subnets by Hand Before Using `osint-asn`**: Work at least 5 `/26`, `/28`, `/22`, and IPv6 `/48` problems on paper so certification exam questions without terminal tools remain effortless.
- **Keep Active vs. Passive Boundaries Explicit**: Before typing any domain or IP into `dig`, `curl`, `openssl s_client`, or external SaaS portals, ask: *Will packets touch the target infrastructure or notify a commercial query log?*
- **Verify Every Attribution Link Twice**: Shared IP, shared cert SAN, or shared NS provider alone = **insufficient attribution evidence**. Always check whether a supernode is a CDN, cloud edge, or registrar parked page.
