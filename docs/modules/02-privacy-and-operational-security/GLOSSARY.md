# Module 02: Glossary

- **Anonymity Set**: The group of indistinguishable users within which an investigator blends; larger, uniform sets reduce linkability.
- **Canary Token**: A purposefully embedded external callback trigger (unique DNS hostname, remote image URL, or document external resource) that alerts its creator when opened or resolved.
- **Client Hints (`Sec-CH-UA*`)**: Structured HTTP request headers replacing parts of the legacy `User-Agent` string that expose browser, platform, and architecture when requested by a server.
- **Compartmentalization**: Separating identities, network paths, storage, and devices across investigative roles so compromise or exposure of one compartment does not contaminate others.
- **DoH / DoT**: DNS over HTTPS (RFC 8484) and DNS over TLS (RFC 7858), encrypting DNS queries between stub resolver and recursive resolver.
- **Entropy (Fingerprinting)**: Measured in bits (`log2(1/p)`), quantifying how much a browser or system attribute narrows down a device among a population.
- **ICE Candidate**: An IP address and transport port pair (host, server-reflexive, or relay) gathered by WebRTC to establish peer-to-peer media/data channels.
- **Onion Routing**: Multi-layered nested encryption where each relay decrypts only one routing layer, knowing its predecessor and successor but never both origin and destination.
- **OPSEC (Operational Security)**: A systematic risk-management process identifying critical information, analyzing threats/vulnerabilities, and applying proportional countermeasures.
- **SOCKS5**: A session-layer proxy protocol capable of forwarding TCP (and optionally UDP) traffic and delegating DNS hostname resolution to the proxy server (`--socks5-hostname`).
- **Storage Partitioning**: Modern browser defense keying cookies, `localStorage`, and caches by `(top-level site, embedded origin)` to block cross-site tracking.
