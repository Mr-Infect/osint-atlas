# Lesson 10-09: Tor Browser Security and Isolation

**Lesson ID:** `10-09` | **Estimated Study Duration:** 75 minutes | **Prerequisites:** `02-04`, `10-05` | **Classification:** Certification Core (`GOSI-OBJ-02`)

## Learning Objectives
1. Explain Tor Browser's **First-Party Isolation (`FPI`)**, **Uniform Fingerprinting (`Letterboxing`, rounded fonts/timezones)**, and **Stream Isolation per URL bar origin**.
2. Compare Tor Browser **Standard**, **Safer**, and **Safest** security tiers and justify disabling JavaScript (`Safest`) during high-risk research.
3. Prevent investigator attribution failures caused by non-Tor background apps, drag-and-drop PDF opens, and Tor-over-VPN misconfigurations.

---

## 1. Why Stock Firefox Over SOCKS5 Leaks Investigators
Pointing standard Chromium or Firefox manually at `127.0.0.1:9050` fails completely against browser tracking (`02-04`): WebRTC leaks local NIC IPs (`02-06`), installed system fonts + canvas GPU signatures fingerprint your unique OS hardware, and cross-site third-party cookies correlate tabs across different investigations!

**Tor Browser** patches Firefox ESR deeply along four defensive pillars:
1. **First-Party Isolation (`FPI`)**: Partitions cookies, HTTP caches, `localStorage`, DNS caches, and TLS session tickets strictly by top-level URL domain (`bar` host)—so an analytics tracker embedded on Site A and Site B receives zero shared state.
2. **Per-Tab Circuit Isolation**: Two tabs visiting different domains travel across distinct Tor Circuits (`Exit A` vs `Exit B`).
3. **Anti-Fingerprinting Uniformity**: Locks timezone to `UTC`, limits WebGL/Canvas readouts behind permissions, restricts bundled system fonts, and adds gray **Letterboxing** around viewport margins so unique monitor sizes blend into uniform 200x100px buckets.
4. **Security Levels**: **Standard** allows JS; **Safer** blocks JS on non-HTTPS sites and disables JIT optimization; **Safest** disables JavaScript completely across *all* sites (`HTTPS` & `.onion`) and switches SVG/font parsing safely (`Mandatory for risky cyber research!`).

## 2. Operational Isolation Traps
- **External Document Viewers**: Downloading a malicious `.docx` or `.pdf` inside Tor Browser and double-clicking it launches LibreOffice or Adobe outside Tor—allowing embedded remote `http://` UNC/image fetches to leak your real home IP directly! Always analyze inside an offline container (`02-09`, `02-10`).
- **Tails / Whonix vs. Single Host**: Dedicated VM gateway isolation (`Whonix` workstation -> gateway architecture) forces all kernel sockets strictly through Tor, preventing rogue apps from bypassing SOCKS proxies cleanly.

## 3. References & Next Steps
- Tor Browser Design & Implementation Specification (`tb-design`): [https://2019.www.torproject.org/projects/torbrowser/design/](https://2019.www.torproject.org/projects/torbrowser/design/).
- **Next Lesson:** [10-10: I2P, Hyphanet, and Alternative Network Concepts](10-10-i2p-freenet-and-alternative-network-concepts.md)
