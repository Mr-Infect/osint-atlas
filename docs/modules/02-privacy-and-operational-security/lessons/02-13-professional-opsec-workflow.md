# Lesson 02-13: Professional OPSEC Workflow

- **Lesson ID**: `02-13`
- **Estimated Study Duration**: 90 minutes
- **Prerequisites**: [`02-01`](02-01-investigator-threat-modeling.md)–[`02-12`](02-12-research-account-and-data-management.md)

## 1. Integrating Every Layer Into One Repeatable Standard Operating Procedure

Individual privacy controls fail when applied piecemeal. A professional investigator executes an end-to-end **Pre → During → Post** OPSEC workflow tailored to the threat model before launching a single query.

## 2. End-to-End Professional OPSEC Workflow

```mermaid
flowchart TD
    P1["Phase 1: Pre-Investigation Gate"] --> P1A["1. Threat Model & Tier (osint-opsec)"]
    P1A --> P1B["2. Revert / Provision Clean VM or Container"]
    P1B --> P1C["3. Verify Egress IP, DNS & WebRTC Locally (LAB-02-02 / 04)"]
    P1C --> P2["Phase 2: Collection & Triage"]
    P2 --> P2A["4. Passive Mirrors / Archives First"]
    P2A --> P2B["5. Defang Links; Triage Untrusted Docs with --network=none"]
    P2B --> P2C["6. Hash & Log Every Artifact (UTC + SHA-256)"]
    P2C --> P3["Phase 3: Reporting & Closure"]
    P3 --> P3A["7. Strip Outbound Report Metadata (osint-redact / exiftool)"]
    P3A --> P3B["8. Sign Manifest & Encrypt Archive (GnuPG)"]
    P3B --> P3C["9. Revert VM Snapshot & Purge Temp Working Copies"]
```
*Caption: End-to-End Professional OSINT OPSEC Operational Workflow (original diagram).*

## 3. Operational Checklist by Risk Tier

| Control | Tier 1 (Routine Public) | Tier 2 (Alert / Technical Target) | Tier 3 (High-Sensitivity / Hostile) |
|---|---|---|---|
| **Environment** | Dedicated research browser profile + `.venv` | Isolated VM (clean snapshot) + `--network=none` doc triage | Dedicated VM / Tails + strict hardware/network separation |
| **Network Egress** | Direct or standard research VPN | Verified VPN or Tor Browser + remote DNS (`socks5h://`) | Tor Browser (`Safer`/`Safest` security level), zero direct queries |
| **Document Handling** | `osint-meta` check before viewing | `--network=none` container + static inspection (`REMnux`) | Static text/byte extraction only; never render untrusted binaries |
| **Evidence Security** | `osint-manifest` SHA-256 + local Markdown | SHA-256 + `gpg --symmetric` AES-256 archive | Signed manifest + full-disk encryption + strict retention purge |

## 4. Generating Case Checklists Programmatically (`Local processing`)

```bash
# Label: Local processing | Environment modification (writes checklist file if -o specified)
.venv/bin/osint-opsec --case-id "CASE-2026-PRO" --adversary-tier 3 --collection-mode passive-and-active --handles-untrusted-docs --json
```

## 5. Common Mistakes & Lessons Learned

- **Skipping verification after VPN reconnects**: Laptop sleep/wake cycles frequently drop VPN tunnels briefly, leaking background browser requests over residential Wi-Fi. Always configure firewall kill-switches or verify `ip addr` after resume.
- **Forgetting outbound report hygiene**: An analyst who spent 10 hours hiding their IP behind Tor can undo everything in 2 seconds by emailing `Final_Report.pdf` containing `/Author (J.Doe - Acme Corp)`!

## 6. Ethical & Legal Boundaries

Strong OPSEC supports lawful, transparent, verifiable investigations—it never replaces legal authorization, documentation honesty, or respect for privacy (`ETHICS.md`).

## 7. Knowledge Check & Certification Alignment

- **GOSI Alignment**: `GOSI-OBJ-02`, `GOSI-OBJ-01`, `SEC497-S1-01`..`04`.
- **Questions**:
  1. Why must outbound report metadata stripping (`osint-redact` / `exiftool -all=`) happen *after* verifying raw evidence hashes, and only on outgoing deliverables?
  2. What single operational check should occur immediately after a research laptop wakes from sleep before resuming collection?
- **References**:
  1. Berkeley Protocol on Digital Open Source Investigations (<https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source>, accessed 2026-12-16).
  2. Tor Browser Manual (<https://tb-manual.torproject.org/>, accessed 2026-12-16).

**Next Module**: [Module 03: Advanced Search and Discovery](../../03-advanced-search-and-discovery/README.md)
