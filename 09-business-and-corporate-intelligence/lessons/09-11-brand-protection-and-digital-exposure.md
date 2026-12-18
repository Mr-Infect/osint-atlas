# Lesson 09-11: Brand Protection and Digital Exposure

**Lesson ID:** `09-11` | **Estimated Study Duration:** 75 minutes | **Prerequisites:** `08-11`, `08-16`, `09-10` | **GOSI Alignment:** `GOSI-OBJ-06`

## Learning Objectives
1. Consolidate corporate domain portfolios, IP trademarks (`WIPO` / `USPTO`), CT lookalike monitoring, and executive exposure hygiene defensively.
2. Detect typosquatting, homoglyph domains (`punycode xn--`), and unauthorized brand impersonation accounts across public search and CT logs.
3. Recommend practical defensive remediations (`DMARC p=reject`, `CAA` locks, defensive domain registration, trademark monitoring) rather than retaliatory take-downs.

---

## 1. Domain Portfolios, Intellectual Property & CT Monitoring
Enterprise M&A acquisitions leave sprawling domain portfolios behind (`legacy-subsidiary.example`, expired campaign domains). Brand protection teams track:
- **Public CT Streams (`08-11`)**: Spot newly minted lookalike certificates (`riverwatch-billing.test` or `xn--rverwatch-....test` Punycode IDN homoglyphs!) hours after creation without scanning anything!
- **WIPO / USPTO Trademark Records (`branddb.wipo.int`)**: Identify legitimate brand mark owners, international Nice classes (`Class 9 Software`, `Class 36 Finance`), and historical license assignments cleanly before filing abuse complaints.
- **Corporate Git / Code Leak Hygiene (`04-02`, `08-16`)**: Authorized defensive monitoring scans the company's own public developer orgs for accidentally committed `.env` test configs or internal API hostnames.

## 2. References & Next Steps
- WIPO Global Brand Database ([https://branddb.wipo.int/](https://branddb.wipo.int/)) & ICANN Uniform Domain-Name Dispute-Resolution Policy (`UDRP`).
- **Next Lesson:** [09-12: Professional Corporate Due Diligence](09-12-professional-corporate-due-diligence.md)
