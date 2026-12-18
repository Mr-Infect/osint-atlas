# Module 10 — Technical Glossary

- **Circuit (Tor)**: Three-hop (`Guard -> Middle -> Exit`, or 3+3 hops meeting at a Rendezvous Point) encrypted path forwarding fixed 514-byte `Tor cells`.
- **Dark Web vs. Deep Web**: Deep web = legitimate non-indexed authenticated web pages (portals, databases); dark web = overlay services requiring specialized routing software (`.onion`, `.i2p`).
- **Directory Authority (Tor)**: Nine consensus voting servers (eight main + bridge authority) signing the hourly Tor network relay consensus.
- **Double Extortion**: Ransomware model pairing local system encryption with threats to publish exfiltrated data publicly to coerce payment.
- **Garlic Routing (`I2P`)**: Variant of onion routing bundling multiple independent encrypted messages (`cloves`) together along short-lived **unidirectional** inbound/outbound tunnels (`NTCP2`/`SSU2`).
- **Hyphanet (formerly Freenet)**: Decentralized P2P censorship-resistant distributed encrypted data store renamed in June 2023, using `CHK`/`SSK`/`USK` keys rather than live socket tunnels.
- **Initial Access Broker (`IAB`)**: Cybercrime intermediary selling unauthorized organizational entry (VPN/RDP access) upstream to affiliates or ransomware operators.
- **Introduction Point & Rendezvous Point**: v3 Onion Service relays allowing clients and hidden servers to negotiate an encrypted connection via `Ed25519`-blinded HSDir descriptors without ever exposing either IP or using a Tor Exit relay.
- **MITRE `ATT&CK`**: Knowledge base mapping adversary Tactics, Techniques, and Procedures (`Txxxx.xxx`), groups, software, and defensive mitigations.
- **OpenPGP Continuity vs. Identity**: Cryptographic verification (`gpg --verify`) confirms control over one specific private key over time—NEVER legal passport identity without out-of-band key verification.
- **STIX 2.1 / TAXII 2.1**: OASIS JSON threat-intelligence schema (`SDO`/`SCO`/`SRO` bundles) and HTTPS REST collection transport protocol.
- **UTXO (`Unspent Transaction Output`)**: Bitcoin/Litecoin accounting ledger model consuming discrete whole outputs (`inputs -> outputs + change`) rather than mutating a single mutable account balance (Ethereum).
