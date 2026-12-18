# Lesson 02-02: Operational Security Lifecycle

- **Lesson ID**: `02-02`
- **Estimated Study Duration**: 90 minutes
- **Prerequisites**: [`02-01`](02-01-investigator-threat-modeling.md)

## 1. What the OPSEC Lifecycle Is and Why It Exists

Operational Security (OPSEC) originated in military and intelligence doctrine as a **continuous five-step risk-management cycle**, not a static checklist of software tools. In OSINT, adversaries rarely defeat investigators by breaking AES-256 or Tor cryptography; they defeat investigators during **routine workflow transitions**—copying a URL from a research VM into a personal Slack message (causing Slack to unfurl and fetch the URL from corporate servers!), pasting an unredacted screenshot containing a local username, or forgetting to rotate a session after an accidental cookie leak.

## 2. Internal Working Principles: The Five-Step OPSEC Process

```mermaid
flowchart LR
    S1["1. Identify Critical Information"] --> S2["2. Analyze Threats"]
    S2 --> S3["3. Analyze Vulnerabilities"]
    S3 --> S4["4. Assess Risk"]
    S4 --> S5["5. Apply Countermeasures & Monitor"]
    S5 -->|"Environment / Scope Changes"| S1
```
*Caption: Five-Step Continuous OPSEC Lifecycle (original diagram).*

1. **Identification of Critical Information**: Define specifically what an adversary must *not* learn (real identity, physical timezone, employer/client, collection selectors, tool signatures).
2. **Analysis of Threats**: Identify who wants that information and their collection sensors (target web server logs, DNS query logs, social platform behavioral telemetry, malicious attachments).
3. **Analysis of Vulnerabilities**: Inspect your *actual* toolchain for gaps—such as WebRTC bypassing a browser proxy, DNS leaking to the host resolver, or Slack/Teams link previews revealing your corporate IP.
4. **Assessment of Risk**: Combine likelihood × impact. Visiting a benign municipal PDF portal does not justify air-gapped hardware, whereas opening an unknown file from a hostile threat-actor forum demands maximum isolation.
5. **Application of Countermeasures & Continuous Reassessment**: Implement technical + procedural controls, verify them with local packet/header tests before going live, and re-run the cycle whenever scope shifts.

## 3. Role in OSINT & Common Lifecycle Breakdowns

| Phase Transition | Common OPSEC Failure | Preventive Countermeasure |
|---|---|---|
| **Pre-Collection** | Launching browser before verifying VPN/Tor egress IP | Verify egress via controlled check (`ip addr`, `curl` against non-target check) inside compartment |
| **During Collection** | Pasting a suspicious URL into host chat/notes app that auto-fetches link previews | Disable link previews; store URLs defanged (`hxxps://example[.]org`) |
| **Post-Collection** | Sharing raw screenshots showing OS clock timezone, bookmarks, or browser extensions | Crop/redact UI chrome; capture DOM/WARC cleanly; verify metadata with `osint-meta` |
| **Closure** | Retaining sensitive artifacts indefinitely on unencrypted sync folders (OneDrive/iCloud) | Encrypt archive with GnuPG; purge ephemeral VM snapshot per retention policy |

## 4. Manual Methodology & Verification Commands

Verify local network posture and check that no unintended proxy/DNS leaks exist before starting a session (`Local processing` | `Read-only`):

```bash
# Label: Local processing | Read-only
# Inspect active interfaces, default routes, and configured DNS stub resolvers
ip -brief addr show
ip route show
cat /etc/resolv.conf
```

**Output Interpretation**:
- `ip -brief addr show` confirms whether an expected tunnel interface (`tun0`, `wg0`) is `UP`. If only `eth0`/`wlan0` is present, your VPN is **not** active.
- `ip route show` reveals whether default traffic (`default via ...`) routes through the tunnel or directly out your ISP gateway.
- `/etc/resolv.conf` reveals if DNS resolves to `127.0.0.53` (systemd-resolved), your local router (`192.168.1.1`), or an isolated resolver.

## 5. Limitations, Common Mistakes & Troubleshooting

- **Mistake**: Confusing **installation** of a security tool with **operational verification**. Installing Tor or a VPN does nothing if a script ignores `HTTP_PROXY` environment variables and opens a raw socket directly.
- **Troubleshooting**: Always test new collection scripts against a **local loopback server** (`127.0.0.1`) first (as practiced in `LAB-02-02`) while monitoring sockets with `tcpdump` or `ss` to confirm zero unexpected host connections.

## 6. Ethical & Legal Boundaries

OPSEC protects lawful investigative integrity and analyst safety. It must never be framed as a shield for unauthorized computer access or harassment (`ETHICS.md`).

## 7. Knowledge Check & Certification Alignment

- **GOSI Alignment**: `GOSI-OBJ-02` (Continuous OPSEC risk identification and mitigation lifecycle).
- **Questions**:
  1. Why is pasting a live target URL into a cloud note or chat application dangerous even from inside a VPN VM?
  2. List the five steps of the OPSEC lifecycle in order and explain why Step 5 loops back to Step 1.
- **References**:
  1. NIST SP 800-53 Rev. 5 (<https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final>, accessed 2026-12-16; Risk management cycle; US Government public domain).

**Next Lesson**: [`02-03`: Digital Attribution and Exposure](02-03-digital-attribution-and-exposure.md)
