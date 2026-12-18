# Lesson 10-10: I2P, Hyphanet, and Alternative Overlay Networks

**Lesson ID:** `10-10` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `10-05`, `10-08` | **Classification:** Advanced Specialization

## Learning Objectives
1. Explain **I2P (`Invisible Internet Project`)** **Garlic Routing**, **unidirectional 10-minute tunnels**, **Kademlia `netDb` floodfill DHT**, and modern **NTCP2/SSU2** Noise-authenticated transports.
2. Contrast **Hyphanet** (renamed cleanly from **Freenet** in June 2023) distributed P2P encrypted datastores (`CHK`, `SSK`, `USK`) and `Opennet` vs friend-to-friend `Darknet` modes against circuit-switched Tor/I2P.
3. Evaluate intelligence collection implications across centralized vs fully decentralized overlay architectures.

---

## 1. I2P (`Invisible Internet Project`) Internals
Unlike Tor (designed primarily for anonymous clearnet egress plus `.onion` services), **I2P** is engineered from the ground up as a **self-contained peer-to-peer packet-switched internal overlay** (hosting `.i2p` *eepsites*, BitTorrent/I2PSnark, and messaging inside the network; external outproxies exist only optionally via volunteers):
- **Garlic Routing & Cloves**: Bundles multiple encrypted messages (`cloves`—each holding independent delivery instructions + target LeaseSet) inside one encrypted *garlic* payload so network observers see even fewer correlations across message boundaries.
- **Unidirectional Tunnels (`10-Minute Lifetime`)**: Alice builds separate **Outbound Tunnels** (`Alice -> R1 -> R2`) and **Inbound Tunnels** (`R3 -> R4 -> Alice`) rotating every 10 minutes—preventing timing symmetry between request and reply on one single bidirectional relay chain!
- **Decentralized `netDb` (`Kademlia DHT`)**: Instead of Tor's 9 centralized Directory Authorities, I2P distributes RouterInfos and Destination `LeaseSets` across high-capacity volunteer **Floodfill Routers** using modern **NTCP2** (`TCP`) and **SSU2** (`UDP`) transports secured via the **Noise Protocol (`ECIES-X25519` / `Ed25519`)**.

## 2. Hyphanet (Formerly Freenet, Renamed June 2023)
Created originally by Ian Clarke (2000) and officially rebranded **Hyphanet** in June 2023 (`hyphanet.org`):
- **Distributed Data Store vs. Live Sockets**: Hyphanet is **NOT** an interactive web tunnel proxy! Authors publish files and static *freesites* encrypted and split into blocks stored across peer disk caches worldwide—remaining retrievable **even after the original publisher disconnects**!
- **Key Types**: `CHK` (*Content Hash Key*—immutable SHA-verified files), `SSK` (*Signed Subspace Key*—signed namespaces), `USK` (*Updatable Subspace Key*—versioned freesites).
- **Darknet vs. Opennet**: Supports strict *Friend-to-Friend (`Darknet`)* peering exclusively between trusted human contacts alongside automatic *Opennet* peer discovery.

![Tor I2P Hyphanet Comparison](../assets/i2p-hyphanet-comparison.svg)

## 3. Architecture & Intelligence Research Comparison

| Property | Tor (`v3 .onion`) | I2P (`.i2p`) | Hyphanet (ex-Freenet) |
|---|---|---|---|
| **Core Design** | Low-latency TCP circuits | Internal P2P packet overlay | Decentralized persistent datastore |
| **Directory Discovery** | 9 Directory Authorities + HSDir | Kademlia DHT (`netDb` floodfills) | Local datastore small-world hops |
| **Content Persistence** | Origin server must stay online | Origin host must stay online | Persists across peer caches offline |
| **Latency Profile** | Low–moderate (~300–900 ms) | Moderate; suited internal messaging/files | High retrieval delay on rare keys |
| **OSINT Implication** | Stable `.onion` snapshots when online; clearnet leaks exist | Separate `.i2p` address book (`jump services`); weak outproxy support | Static content snapshots survive takedown; difficult real-time discovery |

## 4. References & Next Steps
- I2P Documentation ([https://geti2p.net/en/docs/how/intro](https://geti2p.net/en/docs/how/intro)) & Hyphanet Project ([https://www.hyphanet.org/](https://www.hyphanet.org/)).
- **Next Lesson:** [10-11: Dark Web Information Source Classification](10-11-dark-web-information-source-classification.md)
