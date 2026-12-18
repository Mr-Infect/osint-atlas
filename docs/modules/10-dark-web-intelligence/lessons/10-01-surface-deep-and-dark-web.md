# Lesson 10-01: Surface, Deep, and Dark Web Architecture

**Lesson ID:** `10-01` | **Estimated Study Duration:** 75 minutes | **Prerequisites:** `02-07`, `03-01` | **Classification:** Certification Core (`GOSI-OBJ-02`, `GOSI-OBJ-06`)

## Learning Objectives
1. Distinguish precisely between the Internet, World Wide Web, Surface Web, Deep Web, Dark Web, private enterprise networks, and overlay darknets.
2. Refute common myths equating encryption, non-indexed data, or anonymity software automatically with criminal activity or factual veracity.
3. Document major legitimate public-interest darknet applications across journalism, human rights protection, censorship circumvention, and defensive CTI.

---

## 1. Deconstructing the "Iceberg" Myth
Popular media relies on an oversimplified "iceberg" graphic implying the Deep Web and Dark Web are mysterious criminal vaults. Engineering reality is cleaner:
- **The Internet**: Global interconnected TCP/IP packet-switching network of Autonomous Systems (`08-09`).
- **World Wide Web (`WWW`)**: Hypertext application protocol ecosystem (`HTTP`/`HTTPS` + HTML) running atop the Internet.
- **Surface Web**: Publicly reachable HTTP/HTTPS pages discovered and indexed by conventional search engines (`Google`, `Bing`, `Brave`).
- **Deep Web**: Any Internet/Web resource **not** exposed to public search crawlers—your university grade portal, online banking balance, corporate intranet SharePoint, government court database behind dynamic query forms, and paid medical research APIs. Over ~99% of Deep Web content is completely lawful private, authenticated, or unlinked infrastructure (`03-02`).
- **Dark Web & Overlay Darknets**: Services accessible *only* via specialized overlay routing software (`Tor` `.onion`, `I2P` `.i2p`, `Hyphanet`) rather than standard authoritative public DNS and direct IP routing.

![Surface Deep and Dark Web Comparison](../assets/surface-deep-dark-comparison.svg)

## 2. Legitimate Applications & Analytical Guardrails
1. **Investigative Journalism & Whistleblowing**: Major outlets (`The New York Times`, `ProPublica`, `CBC`, `Deutsche Welle`) operate verified `.onion` mirrors and `SecureDrop` submission nodes so sources under authoritarian surveillance share documents safely.
2. **Human Rights & Censorship Resistance**: Citizens behind state-level DPI firewalls reach news archives, public repositories, and `Signal`/OS updates via Tor Bridges and Tor `.onion` endpoints (`Debian`, `DuckDuckGo`, `Tor Project`).
3. **Analytic Warning**: Just as anonymity protects dissidents, anonymity protects threat actors—*and scammers impersonating threat actors*. Content inside `.onion` sites enjoys **zero presumption of authenticity**: anonymous claims require identical Admiralty reliability & source corroboration (`01-03`) as clearnet rumors!

## 3. References & Next Steps
- Tor Project Overview ([https://www.torproject.org/](https://www.torproject.org/)) & Berkeley Protocol (`SOURCES.md`).
- **Next Lesson:** [10-02: History and Evolution of Darknet Ecosystems](10-02-history-and-evolution-of-darknet-ecosystems.md)
