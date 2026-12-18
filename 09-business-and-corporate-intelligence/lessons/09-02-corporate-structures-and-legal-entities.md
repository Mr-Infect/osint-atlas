# Lesson 09-02: Corporate Structures and Legal Entities

**Lesson ID:** `09-02` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `09-01` | **GOSI Alignment:** `GOSI-OBJ-06`

## Learning Objectives
1. Differentiate sole proprietorships, partnerships, LLCs, private limited companies, public issuers, holding companies, subsidiaries, and joint ventures (`JVs`).
2. Explain corporate legal personhood, limited liability boundaries, governance roles (directors, officers, statutory secretaries), and registered offices.
3. Validate **20-character ISO 17442 Legal Entity Identifiers (`LEI`)** programmatically using mod-97-10 check digits.

---

## 1. Taxonomy of Legal Forms

| Entity Structure | Legal Personhood | Liability & Disclosure Profile | OSINT Visibility |
|---|---|---|---|
| **Sole Proprietorship** | Tied directly to owner | Unlimited personal liability | Minimal national filings; DBA / municipal permits |
| **General / Limited Partnership (`LP`/`LLP`)** | Mixed (`LP` general partner liable; `LLP` shielded) | Flow-through tax governance | Partnership filings; limited financial disclosure unless regulated |
| **Limited Liability Company (`LLC`) / `Ltd` / `GmbH`** | Separate legal entity | Owners (`members`/`shareholders`) shielded up to capital stake | Strong registration filings (`UK`/`EU` disclose accounts; select US states omit owners publicly) |
| **Publicly Traded Corporation (`Inc`/`PLC`)** | Separate; publicly traded equity | Strict continuous disclosure (`10-K`, `10-Q`, insider `Form 4`) | Highest public transparency globally |
| **Holding Company (`HoldCo`)** | Holds equity in subsidiaries without operating factories | Consolidates equity/tax governance across jurisdictions | Crucial bridge between operating vendors and ultimate owners |
| **Joint Venture (`JV`)** | Contractual or incorporated `50/50` vehicle | Shared operational governance across two independent parent groups | Appears in material contract footnotes (`SEC Exhibit 21`, annual reports) |

![Corporate Ownership Architecture](../assets/corporate-ownership-and-ubo.svg)

## 2. Corporate Governance & Identifier Hygiene
Never match corporations by trading name (`"Apex Supply"`) alone—trading names collide across dozens of countries (`DBAs`). Always anchor entities on:
- **Jurisdiction Code + Registry Number** (`gb / 09123456`, `us_de / 5432109`).
- **Central Index Key (`CIK`)** on US SEC EDGAR (`10 digits`).
- **ISO 17442 `LEI`**: `20` alphanumeric characters (`[4-char LOU][00 reserved][12-char Entity][2 check digits]`), checked globally via `ISO 7064 Mod 97-10` where letters convert (`A=10..Z=35`) and `int(digits) % 97 == 1`!

## 3. Verification via CLI (`Local processing`)

```bash
# Local processing: verify ISO 17442 LEI check digits and strip legal suffix noise cleanly
.venv/bin/osint-corp-norm --lei 5493001KJTIIGC8Y1R12
```

*(Note: `5493001KJTIIGC8Y1R12` is the public GLEIF example pattern; `osint-corp-norm` checks mathematical `mod 97 == 1` cleanly offline without live queries.)*

## 4. Limitations & Common Mistakes
- **Mistaking Registered Offices for Operational Headquarters**: Incorporating in Delaware (`us_de`) or London financial suites (`Companies House`) reflects statutory service addresses, *not* manufacturing warehouses.
- **Confusing Officers vs. Owners**: A paid local nominee director or corporate secretary manages compliance paperwork—holding 0% economic ownership!

## 5. References & Next Steps
- GLEIF ISO 17442 Standard ([https://www.gleif.org/](https://www.gleif.org/)).
- **Next Lesson:** [09-03: Business Registries and Public Records](09-03-business-registries-and-public-records.md)
