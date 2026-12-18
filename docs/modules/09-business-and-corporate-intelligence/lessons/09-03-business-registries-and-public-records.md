# Lesson 09-03: Business Registries and Public Records

**Lesson ID:** `09-03` | **Estimated Study Duration:** 95 minutes | **Prerequisites:** `04-05`, `09-02` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-06`

## Learning Objectives
1. Compare public access architecture, geographic scope, freshness, and licensing across **SEC EDGAR**, **UK Companies House**, **India MCA**, **GLEIF**, **OpenCorporates**, procurement portals, and IP databases.
2. Comply strictly with mandatory API etiquette (`SEC User-Agent`, rate caps, HTTP Basic Auth, `OGL v3`, and `ODbL`).
3. Navigate privacy redaction norms, filing lags, and anti-bot/CAPTCHA portals without violating access boundaries.

---

## 1. Multi-Jurisdiction Registry Source Catalog (`Verified 2026-12-17`)

| Source / Registry | Coverage & Records Available | Auth & Access Terms | Data Freshness & Licensing |
|---|---|---|---|
| **U.S. SEC EDGAR (`data.sec.gov`)** | Public issuers: `10-K` annuals, `10-Q` quarterlies, `8-K` material events, `Exhibit 21` subsidiaries, `Form 4` insider holdings | **No API key**; MUST send descriptive `User-Agent: OrgName contact@domain` & stay `<= 10 req/s` | Near real-time upon filing; **US Public Domain** |
| **UK Companies House** | All UK limited companies/LLPs: status (`active`/`dissolved`), SIC codes, officers, PSC beneficial owners, micro/full PDFs/XBRL accounts, charges | Free REST API (`HTTP Basic Auth` with API key as username, blank password) | Real-time updates; **Open Government Licence v3.0 (`OGL`)** |
| **India Ministry of Corporate Affairs (`MCA21`)** | Indian incorporated entities (`CIN`/`DIN`), authorized/paid-up capital, compliance status | Public web lookup (`V3 portal`); certified document downloads require fee; CAPTCHA-protected | Daily updates; **Do NOT bypass CAPTCHAs** or scrape automated sessions |
| **GLEIF API (`api.gleif.org`)** | Global `LEI` reference data (`Level 1` who-is-who + `Level 2` parent/child ownership accounting links) | Open REST JSON-API, zero fee | Updated continuously from LOUs; **CC0 / Open LEI Terms** |
| **OpenCorporates** | 200M+ companies normalized across 140+ jurisdictions | Free web / open-project API caps; commercial plans for proprietary scale | Registry lag varies days–months by state; **ODbL** (share-alike attribution required) |
| **Public Procurement (`USASpending`, `EU TED`, `World Bank`)** | Government contract awards, contractor IDs, debarred vendor lists | Open bulk downloads & REST APIs | Monthly/award lag; Public Domain / EU Open Data |
| **IP Offices (`WIPO`, `USPTO`, `EUIPO`)** | Trademarks, patents, inventors, prior-art assignees (`branddb.wipo.int`) | Free web portals + rate-limited bulk XML | Reflects official filing/grant dates |

## 2. Common Investigative Mistakes Across Jurisdictions
1. **Omitting `SEC` `User-Agent`**: Sending default `python-requests/...` headers triggers immediate HTTP `403` rate-blocking on `data.sec.gov`.
2. **Ignoring `ODbL` Share-Alike Terms**: Distributing enriched proprietary datasets built from OpenCorporates without honoring `ODbL` attribution/share-alike triggers license breach.
3. **Bypassing CAPTCHA / Paywalls**: Never script CAPTCHA solvers against state corporate portals (`MCA` or Secretary of State pages); inspect public records manually or switch to authorized open bulk mirrors (`GLEIF`/`EDGAR`).

## 3. Practical API Request Header Standard (`Local Reference`)

```python
# SEC EDGAR fair-access compliance pattern (do NOT scrape with generic headers)
headers = {"User-Agent": "OSINTAtlas-Education curriculum@riverwatch.example"}
```

## 4. Key Takeaways & References
- Every jurisdiction balances openness differently: `SEC`/`GLEIF`/`Companies House` offer structured open APIs, while state/commercial portals enforce licensing and rate limits that analysts must honor.
- SEC Developer FAQ ([https://www.sec.gov/os/webmaster-faq#developers](https://www.sec.gov/os/webmaster-faq#developers)) & UK Companies House Docs ([https://developer.company-information.service.gov.uk/](https://developer.company-information.service.gov.uk/)).
- **Next Lesson:** [09-04: Beneficial Ownership and Ownership Structures](09-04-beneficial-ownership-and-ownership-structures.md)
