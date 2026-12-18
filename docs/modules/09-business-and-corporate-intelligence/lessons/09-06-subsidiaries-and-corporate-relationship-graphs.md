# Lesson 09-06: Subsidiaries and Corporate Relationship Graphs

**Lesson ID:** `09-06` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `09-04`, `08-17` | **GOSI Alignment:** `GOSI-OBJ-06`

## Learning Objectives
1. Map parent, wholly owned, majority, minority associate, and branch entities using `SEC Exhibit 21`, `GLEIF Level 2`, and statutory registers.
2. Merge corporate ownership graphs safely with technical domain portfolios (`WHOIS`/`RDAP`, `CT logs`, `MX`/`NS` records) via node exclusivity rules.
3. Prevent false organizational clustering caused by registered-agent suites, outsourced accounting firms, and shared law-firm incorporators.

---

## 1. Building Corporate & Technical Hybrid Graphs
Modern due diligence fuses corporate entity nodes (`LegalEntity`, `Officer`, `RegisteredAddress`) with technical OSINT observables (`Domain`, `ASN`, `Cert`):
- **True Corporate Bridges**: Parent holding disclosing subsidiary in `SEC Exhibit 21` + subsidiary `RDAP`/CT portfolio managed on parent nameservers (`ns1.parent-corp.example`).
- **False Supernode Bridges (`MUST Downweight`)**:
  - **Formation Agents & Virtual Offices**: `1209 Orange St` / `Suite 400 Business Center` hosting 50,000 unrelated LLCs.
  - **Commercial Law Firms / Nominee Accountants**: Listing identical signing agents across unrelated startups.

## 2. Entity Resolution & Historical Corporate Mergers
Companies rename (`Apex Materials Inc.` -> `Nordic Green Logistics Ltd.`), re-domicile, and spin off divisions regularly. Track entities by **Immutable Registry Number + Jurisdiction** (`corp_num + country`) rather than mutable strings, recording effective valid date spans (`valid_from` / `dissolved_on`) across every graph edge!

## 3. Graph Generation Example (`Local processing`)

```bash
# Local processing: export UBO + subsidiary GraphML and SVG excluding high-degree registered-agent hubs
.venv/bin/osint-corp-graph \
  09-business-and-corporate-intelligence/datasets/synthetic_ownership.json \
  --target "Target Operating Vendor" \
  --svg /tmp/m09_corp.svg
```

## 4. Key Takeaways & References
- Immutable `Registry ID + Jurisdiction` keys prevent string collisions; filtering high-degree registered-agent addresses eliminates thousands of bogus conglomerate links.
- GLEIF Level 2 Relationship Data Record Specification ([https://www.gleif.org/](https://www.gleif.org/)).
- **Next Lesson:** [09-07: Supply-Chain and Third-Party Risk](09-07-supply-chain-and-third-party-risk.md)
