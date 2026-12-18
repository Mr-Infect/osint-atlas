# Module 09: Business and Corporate Intelligence Assessment

Total verified original practice questions: **40**.
Run interactively via CLI: `.venv/bin/osint-exam --module 09 --count 10`.

## 1. `M09-Q001` (GOSI-OBJ-06 | beginner)

Why must an analyst avoid concluding common corporate control solely because two companies share a street address such as `'100 Corporate Way Suite 400'` on incorporation filings?

- **A**: Statutory registered-agent offices and virtual mail-drop providers routinely host hundreds or thousands of unrelated client companies at a single suite.
- **B**: Government registries delete street numbers above 100 automatically.
- **C**: Limited liability corporations are banned from leasing separate warehouses.
- **D**: Shared street suites imply active criminal collusion per FATF rules.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Commercial registered agents act as legal service-of-process intermediaries for massive unrelated client portfolios; independent corroboration via UBOs, officers, or domains is required.

    - **Why B is incorrect**: Registries preserve exact submitted street suite addresses verbatim.
    - **Why C is incorrect**: Operating LLCs regularly rent facilities elsewhere while listing an agent for statutory service.
    - **Why D is incorrect**: Shared registered-agent suites represent high-base-rate legal administration rather than wrongdoing.

## 2. `M09-Q002` (GOSI-OBJ-06 | beginner)

Which legal entity type lacks separate corporate legal personhood, leaving the owner personally liable for business obligations?

- **A**: Sole proprietorship
- **B**: Publicly traded corporation (`PLC` / `Inc.`)
- **C**: Private limited company (`Ltd.`)
- **D**: Limited liability company (`LLC`)

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    A sole proprietorship is legally indistinguishable from its human proprietor, carrying unlimited personal liability.

    - **Why B is incorrect**: Public corporations hold distinct corporate personhood shielding shareholders.
    - **Why C is incorrect**: Private `Ltd.` entities limit owner risk generally to contributed capital.
    - **Why D is incorrect**: LLCs isolate member personal assets from standard corporate obligations.

## 3. `M09-Q003` (GOSI-OBJ-06 | intermediate)

How is a 20-character ISO 17442 Legal Entity Identifier (`LEI`, e.g. `5493001KJTIIGC8Y1R12`) checked mathematically for transcription errors before trusting a financial lookup?

- **A**: Convert letters (`A=10..Z=35`) into a decimal integer and verify `int(expanded) % 97 == 1` (`ISO 7064 Mod 97-10`).
- **B**: Verify its length equals 10 digits with leading zeros (`CIK`).
- **C**: Hash characters 1–18 with MD5.
- **D**: Confirm characters 5–6 equal `'ZZ'`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    ISO 17442 encodes a 2-digit ISO 7064 Mod 97-10 check suffix (`mod 97 == 1`), catching single-digit typos and swaps cleanly offline.

    - **Why B is incorrect**: 10-digit zero-padded IDs describe SEC EDGAR `CIK` identifiers, not 20-char LEIs.
    - **Why C is incorrect**: LEIs use standard ISO 7064 Mod 97 arithmetic, not MD5 digests.
    - **Why D is incorrect**: Characters 5–6 are historically reserved `'00'` in standard LOU-issued LEIs.

## 4. `M09-Q004` (GOSI-OBJ-06 | beginner)

Why must corporate entity matching anchor on `(jurisdiction_code, registration_number)` rather than the trading name string alone?

- **A**: Distinct unrelated businesses in different countries or states routinely register identical trading names (`Meridian Freight`), whereas registry ID + jurisdiction stays unique.
- **B**: Company names never contain English words.
- **C**: Registries reject unique registration numbers after five years.
- **D**: LLC names automatically grant global trademark monopolies.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Corporate names frequently collide across state and national borders (`09-02`, `LAB-09-01`); immutable jurisdiction + company number avoids false merges.

    - **Why B is incorrect**: Common nouns appear constantly across unrelated enterprises.
    - **Why C is incorrect**: Historical registration IDs persist permanently inside official ledgers even after dissolution.
    - **Why D is incorrect**: Business name registration does not confer multi-country trademark exclusivity.

## 5. `M09-Q005` (GOSI-OBJ-03 | intermediate)

When retrieving public company filings programmatically from US SEC EDGAR (`data.sec.gov`), what mandatory HTTP etiquette prevents immediate `403` rate-blocking?

- **A**: Supply a descriptive custom `User-Agent` header naming organization and contact email, and keep request rate at or below `10 requests/second`.
- **B**: Embed a paid OpenCorporates API key inside a cookie.
- **C**: Route requests through default `python-requests/2.x` User-Agent at 100 req/s.
- **D**: Disable TLS certificate verification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Verified SEC Developer FAQ mandates fair-access identification via `User-Agent: SampleCompany AdminContact@samplecompany.com` and <= 10 req/s.

    - **Why B is incorrect**: EDGAR is US public domain requiring zero commercial API key for public endpoints.
    - **Why C is incorrect**: Default Python/curl generic User-Agents trigger SEC fair-access blocking.
    - **Why D is incorrect**: Standard HTTPS TLS verification remains active on `data.sec.gov`.

## 6. `M09-Q006` (GOSI-OBJ-06 | intermediate)

What licensing distinction separates **UK Companies House** public API records from **OpenCorporates** bulk database records?

- **A**: UK Companies House publishes data under the **Open Government Licence v3.0 (`OGL`)**, whereas OpenCorporates open data uses the share-alike **Open Database License (`ODbL`)** (with commercial plans for proprietary use).
- **B**: UK Companies House requires paid subscriptions for basic status checks.
- **C**: OpenCorporates prohibits any open-source attribution.
- **D**: Both require SEC CIK numbers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Understanding `OGL v3.0` vs `ODbL` share-alike terms prevents accidental license non-compliance during organizational dataset publishing (`09-03`).

    - **Why B is incorrect**: Companies House REST access uses free API keys under OGL v3.0.
    - **Why C is incorrect**: ODbL specifically mandates attribution and share-alike openness on derivative databases.
    - **Why D is incorrect**: Neither uses US SEC CIK as primary corporate key globally.

## 7. `M09-Q007` (GOSI-OBJ-06 | intermediate)

Natural Person `A` owns `60%` of `HoldCo B`, and `HoldCo B` owns `50%` of `Vendor C`. Simultaneously, `A` directly holds `10%` of `Vendor C`. What is `A`'s total effective economic ownership in `Vendor C`?

- **A**: `40.0%` (`(0.60 * 0.50) + 0.10 = 0.40` -> exceeds `25%` UBO threshold)
- **B**: `30.0%` (direct shares are excluded)
- **C**: `120.0%` (`60 + 50 + 10`)
- **D**: `10.0%` (indirect holdings never count)

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Effective UBO ownership sums products along every acyclic ownership path (`30%` indirect + `10%` direct = `40%`, qualifying above `25%`).

    - **Why B is incorrect**: Ignoring the direct `10%` stake understates beneficial equity.
    - **Why C is incorrect**: Adding parent percentages without multiplying intermediate stakes yields impossible >100% sums.
    - **Why D is incorrect**: Multi-tier holding shells are specifically traversed under FATF Rec. 24.

## 8. `M09-Q008` (GOSI-OBJ-06 | advanced)

According to the U.S. OFAC `50 Percent Rule`, how is an unlisted company `Target Z` treated when Sanctioned Entity `X` owns `30%` and Sanctioned Entity `Y` owns `25%` directly?

- **A**: `Target Z` is treated as blocked (`55% >= 50%` aggregate sanctioned ownership) despite neither individual owner crossing 50% alone and `Target Z` not appearing by name on the SDN list.
- **B**: `Target Z` is completely exempt unless one owner hits `100%`.
- **C**: Only `30%` of `Target Z`'s invoices are frozen.
- **D**: Only entities registered in US Delaware are affected.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    OFAC aggregates interests across one or more blocked persons totaling 50% or more (`09-04`, `09-08`).

    - **Why B is incorrect**: OFAC's rule evaluates *aggregate* direct/indirect ownership `>= 50%`.
    - **Why C is incorrect**: Blocked status applies to the entire entity by operation of law.
    - **Why D is incorrect**: OFAC asset-blocking principles apply wherever US nexus/jurisdiction governs covered transactions.

## 9. `M09-Q009` (GOSI-OBJ-06 | intermediate)

Why can an individual holding only `5%` of a company's economic shares still legally qualify as an Ultimate Beneficial Owner (`UBO`)?

- **A**: Governance articles may assign super-voting rights, golden shares, or sole board appointment control regardless of economic dividend percentage.
- **B**: 5% always rounds up to 25% mathematically.
- **C**: Every employee is automatically a UBO.
- **D**: Balance sheets multiply minority shares by 5x.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Beneficial ownership definitions encompass both equity thresholds AND effective control through voting/veto mechanisms (`09-04`).

    - **Why B is incorrect**: 5% remains 5% economically while voting control differs structurally.
    - **Why C is incorrect**: Non-controlling staff hold no ownership or board governance power.
    - **Why D is incorrect**: Financial reporting applies exact par/share counts without arbitrary multipliers.

## 10. `M09-Q010` (GOSI-OBJ-06 | intermediate)

In `LAB-09-03`, `Harbor Freight Test Corp` reports `Current Assets = $1,800k`, `Inventory = $600k`, and `Current Liabilities = $2,000k`. Compute `Current Ratio` and `Quick Ratio` accurately.

- **A**: `Current Ratio = 0.90`, `Quick Ratio = 0.60`
- **B**: `Current Ratio = 1.11`, `Quick Ratio = 0.30`
- **C**: `Current Ratio = 0.60`, `Quick Ratio = 0.90`
- **D**: `Current Ratio = 1.50`, `Quick Ratio = 1.20`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `1800 / 2000 = 0.90` (`Current Ratio`); `(1800 - 600) / 2000 = 1200 / 2000 = 0.60` (`Quick Ratio`).

    - **Why B is incorrect**: Inverts the denominator/numerator ratio (`2000/1800`).
    - **Why C is incorrect**: Swaps Current Ratio and Quick Ratio values.
    - **Why D is incorrect**: Does not match `$1,800k` assets vs `$2,000k` liabilities.

## 11. `M09-Q011` (GOSI-OBJ-06 | intermediate)

A vendor displays `Net Income = +$400k` in FY2026 alongside `Operating Cash Flow = -$120k` (`OCF / Net Income = -0.30`). What financial due-diligence risk deserves scrutiny?

- **A**: Accrual earnings vs. actual cash collection divergence (for example swelling unpaid receivables or aggressive revenue recognition) creating working-capital strain even while paper profits look positive.
- **B**: Conclusive proof of criminal money laundering.
- **C**: Exact certainty that the balance sheet omitted all assets.
- **D**: Zero risk because positive Net Income guarantees infinite cash.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Comparing cash flow from operations against accrual Net Income highlights liquidity and earnings-quality pressure early without leaping to unverified criminal claims.

    - **Why B is incorrect**: Working-capital cash lags arise commonly from fast contract expansion or slow-paying buyers, not proof of crime.
    - **Why C is incorrect**: Assets appear normally across receivables/inventory even when cash conversion slows.
    - **Why D is incorrect**: Companies routinely fail from cash starvation despite reporting positive accounting margins.

## 12. `M09-Q012` (GOSI-OBJ-06 | beginner)

Where in public US `SEC Form 10-K` filings should an investigator look first to verify an issuer's complete list of significant consolidated subsidiaries and incorporation jurisdictions?

- **A**: `Exhibit 21` (Subsidiaries of the Registrant)
- **B**: HTTP `Server` response banner on `data.sec.gov`
- **C**: `robots.txt` on the investor relations portal
- **D**: Domain `CAA` DNS policy

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Regulation S-K Item 601 mandates filing `Exhibit 21` listing significant subsidiaries and states/countries of organization (`09-03`, `09-06`).

    - **Why B is incorrect**: HTTP server headers on SEC servers give zero insight into filer corporate trees.
    - **Why C is incorrect**: `robots.txt` instructs search crawlers only.
    - **Why D is incorrect**: DNS `CAA` authorizes TLS certificate issuers only.

## 13. `M09-Q013` (GOSI-OBJ-06 | intermediate)

Why does parsing SEC `CIK` (`0000320193`) or UK `Company Number` (`01234567`) as numeric integers in Excel or Python without `dtype=str` corrupt downstream joins?

- **A**: Automatic integer conversion strips leading zeros (`01234567` -> `1234567`), breaking exact-key lookups against string-formatted official registries.
- **B**: CSV files forbid numbers starting with zero.
- **C**: SQLite rejects 8-character strings.
- **D**: Pandas converts 8-digit numbers into LEI check digits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Preserving corporate IDs as zero-padded strings (`str`) is essential across Pandas, SQLite, and DuckDB (`09-tools/pandas.md`).

    - **Why B is incorrect**: RFC 4180 CSV stores leading zeros intact cleanly when read as strings.
    - **Why C is incorrect**: SQLite `TEXT` stores zero-padded identifiers cleanly.
    - **Why D is incorrect**: Automatic float/int parsing drops leading zeros silently without computing checksums.

## 14. `M09-Q014` (GOSI-OBJ-06 | intermediate)

In Third-Party Risk Management (`TPRM`), why is verifying only Tier-1 direct supplier corporate health insufficient against operational disruption?

- **A**: Multiple apparently independent Tier-1 suppliers may source critical sub-components, raw materials, or cloud SaaS hosting from the same single-point-of-failure Tier-2 entity.
- **B**: Tier-1 contracts never include pricing.
- **C**: Only Tier-2 suppliers pay corporate taxes.
- **D**: Public registries never list Tier-1 directors.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Upstream Tier-2 supply concentration exposes buyers simultaneously when a single hidden upstream node fails (`09-07`).

    - **Why B is incorrect**: Commercial Tier-1 contracts specify direct pricing normally.
    - **Why C is incorrect**: Statutory tax obligations apply across all corporate tiers.
    - **Why D is incorrect**: Most national corporate registries record Tier-1 director lists cleanly.

## 15. `M09-Q015` (GOSI-OBJ-06 | intermediate)

During automated sanctions screening (`LAB-09-04`), UK entity `Meridian Freight Solutions Ltd. (gb:10948211)` triggers a fuzzy hit against watchlist entry `Meridian Freight LLC (zz_test:SIM-99881)`. What proves this is a `CLEARED_NAME_COLLISION`?

- **A**: Both immutable jurisdiction (`gb` vs `zz_test`) and statutory registration ID (`10948211` vs `SIM-99881`) conflict, plus independent LEI verification anchors the UK company cleanly.
- **B**: Legal suffixes `'Ltd.'` vs `'LLC'` alone guarantee distinct entities automatically.
- **C**: Public UK firms are exempt from global sanctions.
- **D**: Fuzzy scores under 1.0 are always harmless.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Adjudication resolves name collisions reliably by requiring secondary immutable discriminators (`jurisdiction`, `registration ID`, `LEI`, `directors`) rather than suffix spelling alone (`09-08`).

    - **Why B is incorrect**: Sanctioned actors sometimes register slight suffix variants intentionally—suffix differences alone never clear hits without ID/jurisdiction checks.
    - **Why C is incorrect**: Any entity regardless of jurisdiction can be designated or controlled 50%+ by blocked persons.
    - **Why D is incorrect**: True sanctions hits frequently carry minor transliteration variations giving fuzzy scores < 1.0.

## 16. `M09-Q016` (GOSI-OBJ-06 | intermediate)

Why are public procurement open datasets (`USASpending`, `EU TED`, `World Bank Debarred Firms`) particularly valuable when assessing **privately held** contractors?

- **A**: Unlike private revenue accounts hidden from public registers, government contract awards disclose verified buyer relationships, award dates, amounts, and compliance debarments.
- **B**: Procurement datasets include private employee bank PINs.
- **C**: EU TED lists all consumer retail purchases.
- **D**: Procurement portals automatically publish internal HR performance reviews.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Government procurement portals reveal real contract delivery, sole-source awards, and multilateral debarments for private entities (`09-09`).

    - **Why B is incorrect**: Public contracting disclosures exclude sensitive personal banking credentials.
    - **Why C is incorrect**: TED covers public-sector government tenders exceeding statutory thresholds.
    - **Why D is incorrect**: Public portals track institutional buyer-supplier contracts, not private internal HR evaluations.

## 17. `M09-Q017` (GOSI-OBJ-06 | intermediate)

An incoming email (`billing@meridian.example`) requests changing a municipal vendor's bank remittance account, yet `osint-eml` (`LAB-09-05`) reveals `Return-Path` & `Reply-To` belong to newly minted `invoice-corp.test` alongside a `DMARC=fail` header. What corporate risk is occurring?

- **A**: Business Email Compromise / Corporate Impersonation attempting payment redirection—verify banking updates exclusively through pre-established out-of-band official contacts.
- **B**: Normal UK Companies House annual fee adjustment.
- **C**: Legitimate GLEIF LEI Mod 97 renewal.
- **D**: A valid circular shareholding loop.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Mismatched `Return-Path`/`Reply-To` + unaligned DMARC + fresh CT/RDAP clone domain signals classic invoice redirection impersonation (`09-10`).

    - **Why B is incorrect**: Statutory filing fees never arrive via spoofed third-party bank-change emails.
    - **Why C is incorrect**: GLEIF renewals do not alter corporate bank routing accounts via unaligned emails.
    - **Why D is incorrect**: Email domain spoofing belongs to messaging/brand impersonation, not corporate share ownership.

## 18. `M09-Q018` (GOSI-OBJ-06 | beginner)

Why do corporate brand protection teams monitor `Certificate Transparency` logs (`08-11`, `09-11`) for Punycode strings (`xn--...`) and newly registered lookalike hostnames?

- **A**: CT feeds expose impersonation domains the moment an operator requests a free public TLS certificate, allowing early defensive employee/mail blocking without probing attacker hosts.
- **B**: CT logs block trademark filings in WIPO automatically.
- **C**: Punycode guarantees an authentic subsidiary domain.
- **D**: Monitoring CT deletes fraudulent WHOIS records.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Passive CT streams provide near real-time alerting when lookalike or homoglyph (`xn--`) brand certificates enter public trust logs (`09-11`).

    - **Why B is incorrect**: CT logs document TLS certificates passively without interacting with trademark registries.
    - **Why C is incorrect**: Punycode (`xn--`) encodes internationalized domain names, frequently abused for visual homoglyph spoofing.
    - **Why D is incorrect**: CT visibility enables defensive alerts rather than automatic registry deletion.

## 19. `M09-Q019` (GOSI-OBJ-01 | intermediate)

In a professional due-diligence report (`09-12`), how must an analyst handle an offshore intermediate holding jurisdiction where corporate registries withhold shareholder names publicly?

- **A**: Document the statutory visibility gap explicitly (`Moderate/Low attribution confidence pending vendor UBO attestation`) rather than guessing owners or claiming clean verification.
- **B**: Assume no UBO exists above 25%.
- **C**: Bypass portal paywalls or purchase private stolen tax data.
- **D**: Substitute the registered-agent secretary's name as the beneficial owner.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Intellectual honesty requires stating registry opacity transparently and escalating private corporate KYC documentation requests safely inside policy (`09-04`, `09-12`).

    - **Why B is incorrect**: Opaque jurisdiction laws hide ownership—never implying zero major shareholders exist.
    - **Why C is incorrect**: Bypassing access controls or consuming stolen private records violates law and `ETHICS.md`.
    - **Why D is incorrect**: Corporate agents/secretaries are administrative contacts, not economic UBOs.

## 20. `M09-Q020` (GOSI-OBJ-06 | intermediate)

Suppose an ownership traversal graph (`09-04`, `osint-corp-graph`) encounters `Co A -> 70% -> Co B -> 30% -> Co A` (`circular holding`). Why is active-path cycle tracking essential?

- **A**: Naive recursive traversal without cycle detection loops infinitely until crashing stack memory or inflating ownership weights past 100%.
- **B**: Cycles automatically convert shares into debt liabilities.
- **C**: GLEIF deletes cyclic GraphML edges automatically.
- **D**: Circular holdings are impossible under all global corporate laws.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Cycle-aware graph traversal terminates cleanly while logging `cycle_warning: true` for analyst review (`09-04`).

    - **Why B is incorrect**: Cross-holdings remain equity instruments requiring careful consolidated accounting.
    - **Why C is incorrect**: GraphML files accept cycles cleanly; traversal software must prevent infinite recursion.
    - **Why D is incorrect**: Cross-shareholding structures occur legally in several corporate groups and conglomerates.

## 21. `M09-Q021` (GOSI-OBJ-06 | beginner)

Why should corporate intelligence research treat a company's public filings in **UK Companies House** (`micro-entity accounts`) carefully before scoring profitability?

- **A**: Small/micro UK entities lawfully submit abridged balance sheets omitting full P&L income statements, revenue, and customer concentration footnotes.
- **B**: Companies House forbids filing balance sheets.
- **C**: OGL v3 deletes net assets lines from JSON.
- **D**: All UK firms use SEC EDGAR instead.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Micro-entity reporting exemptions yield sparse public accounting disclosures—analysts adjust expectations instead of flagging abridged filings as concealment (`09-05`).

    - **Why B is incorrect**: UK companies must file statutory annual accounts matching size exemptions.
    - **Why C is incorrect**: OGL governs open reuse licensing without altering balance-sheet fields.
    - **Why D is incorrect**: US SEC EDGAR applies to US securities issuers/reporting firms.

## 22. `M09-Q022` (GOSI-OBJ-06 | intermediate)

A prospective single-source supplier derives `62%` of annual revenue from one anchor buyer (`Harbor Freight Test Corp`, FY26) and exhibits `Debt-to-Equity = 3.0x`. Why does this raise third-party continuity concern?

- **A**: Losing that single anchor client could cut revenue below fixed debt-service capacity rapidly, jeopardizing delivery continuity on downstream contracts.
- **B**: High customer focus guarantees immediate tax exemption.
- **C**: Debt-to-Equity of `3.0x` means debt equals zero.
- **D**: Customer concentration forces domain suspension (`serverHold`).

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    High customer concentration paired with high financial leverage heightens operational fragility during demand shocks (`09-05`, `09-07`).

    - **Why B is incorrect**: Tax obligations depend on taxable profits/rules, unaffected favorably by buyer concentration.
    - **Why C is incorrect**: `3.0x` indicates total liabilities equal three times shareholders' equity.
    - **Why D is incorrect**: DNS EPP `serverHold` reflects domain registration issues, not debt ratios.

## 23. `M09-Q023` (GOSI-OBJ-06 | intermediate)

Under corporate financial auditing standards (`ASC 850` / `IAS 24`), what defines a **related-party transaction** warranting careful scrutiny in due diligence?

- **A**: An exchange of services, loans, or property leases conducted between the company and its own executives, directors, family members, or commonly controlled affiliates outside normal arm's-length market competition.
- **B**: Selling inventory to two unrelated supermarkets.
- **C**: Paying public corporate utility electricity bills.
- **D**: Filing Form 10-K on SEC EDGAR.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Related-party leases/loans can transfer cash selectively to insiders or distort apparent operational costs, making footnote inspection vital (`09-05`).

    - **Why B is incorrect**: Independent third-party commercial buyers represent standard arm's-length revenue.
    - **Why C is incorrect**: Regulated utility bills are standard operating expenses.
    - **Why D is incorrect**: Filing statutory forms is routine compliance.

## 24. `M09-Q024` (GOSI-OBJ-06 | beginner)

Which statement describes why **World Bank Listing of Ineligible Firms** matters for corporate procurement due diligence?

- **A**: Major multilateral development banks (`ADB`, `EBRD`, `IDB`, `AfDB`) cross-debar entities sanctioned for fraud, corruption, or collusion across internationally funded contracts.
- **B**: It lists stock ticker prices exclusively.
- **C**: It registers domain `.bank` nameservers.
- **D**: It tracks personal social media accounts.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Cross-debarment flags integrity violations vetted through formal international procurement investigations (`09-08`, `SOURCES.md`).

    - **Why B is incorrect**: Equity market ticker listings lie on exchanges, not debarment rosters.
    - **Why C is incorrect**: ICANN/TLD operators manage `.bank` DNS.
    - **Why D is incorrect**: Debarment databases record corporate/contractor procurement sanctions only.

## 25. `M09-Q025` (GOSI-OBJ-06 | intermediate)

In public tender analysis (`09-09`), two competing contractors submit bid PDFs within 4 minutes of each other. Inspecting file metadata (`07-03`) shows both PDFs share the same `Author` username and corporate software license (`CreatorTool`), and their registry filings share the same executive secretary. How should this be escalated?

- **A**: Document the correlated metadata + governance overlap as a formal **potential conflict / coordinated-bidding indicator** for procurement compliance review rather than publishing criminal allegations independently.
- **B**: Delete one vendor's bid from public portals silently.
- **C**: Assume Microsoft Word assigns identical local usernames worldwide randomly.
- **D**: Declare ExifTool invalid for PDF inspection.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Technical document provenance paired with corporate registry ties strengthens conflict-of-interest triage when tested cautiously against benign shared-consultant hypotheses (`09-09`).

    - **Why B is incorrect**: Analysts never modify third-party tender records.
    - **Why C is incorrect**: Matching custom internal workstation tags + overlapping corporate secretaries warrant legitimate explanation (e.g., outsourced bid-writer consultant vs collusion).
    - **Why D is incorrect**: PDF/XMP inspection is valid metadata OSINT cleanly verified via `osint-meta`.

## 26. `M09-Q026` (GOSI-OBJ-06 | intermediate)

What operational tactic defines **dissolved corporate identity hijacking** (`09-10`)?

- **A**: Adversaries impersonate a recently struck-off or dissolved legitimate company—re-registering its lapsed domain or reusing old archived company registration numbers while lacking tie to past founders.
- **B**: An LLC converting legally into an S-Corporation.
- **C**: Filing timely annual financial accounts.
- **D**: Securing `DMARC p=reject` across corporate domains.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Cross-checking `status: dissolved` + RDAP expiration-drop dates exposes dormant corporate impersonators hiding behind real archived entity numbers (`09-10`).

    - **Why B is incorrect**: Lawful entity conversion preserves continuity cleanly in registry transition histories.
    - **Why C is incorrect**: Regular compliance maintains `Active` standing.
    - **Why D is incorrect**: Strict DMARC protects brands against email impersonation.

## 27. `M09-Q027` (GOSI-OBJ-03 | beginner)

Why does automated scraping of CAPTCHA-gated portals (such as India MCA21 session forms) violate OSINT-ATLAS policies?

- **A**: Bypassing anti-bot CAPTCHAs circumvents explicit platform access controls; analysts must retrieve public records interactively within permitted terms or rely on open API alternatives.
- **B**: Indian corporate numbers use Cyrillic characters.
- **C**: CURL refuses HTTPS POST requests.
- **D**: SQLite crashes on Indian currency symbols.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    OSINT-ATLAS explicitly prohibits automated CAPTCHA bypasses (`ETHICS.md`, `09-03`).

    - **Why B is incorrect**: MCA uses standard ASCII alphanumeric `CIN`/`DIN` identifiers.
    - **Why C is incorrect**: Compliance limits derive from ethics and site controls, not `curl` HTTP limitations.
    - **Why D is incorrect**: UTF-8 SQLite handles global Unicode cleanly.

## 28. `M09-Q028` (GOSI-OBJ-06 | intermediate)

Why do **Intellectual Property databases** (`WIPO Global Brand Database`, `USPTO`) complement corporate registration checks during brand protection and competitive due diligence?

- **A**: Trademark/patent assignments confirm active IP ownership chains, Nice classification scope, R&D engineering focus, and license transfers across subsidiaries globally.
- **B**: IP databases publish corporate bank balances daily.
- **C**: Patents replace corporate incorporation certificates.
- **D**: Trademark records contain SMTP DMARC policies.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    IP registries prove who actually owns core intangible assets—vital in M&A when an operating subsidiary licenses trademarks from a separate offshore HoldCo (`09-11`).

    - **Why B is incorrect**: Bank balances appear on balance sheets/audited filings, not IP portals.
    - **Why C is incorrect**: IP filings track inventions/marks separately from corporate charter registration.
    - **Why D is incorrect**: Mail policies reside in DNS TXT records.

## 29. `M09-Q029` (GOSI-OBJ-06 | intermediate)

In corporate M&A or holding architectures (`09-02`), what differentiates a **subsidiary** from a **Joint Venture (`JV`)**?

- **A**: A subsidiary is controlled (>50% voting stake or controlling board governance) by a single parent company, whereas a JV is a shared enterprise formed jointly by two or more distinct parent organizations.
- **B**: Subsidiaries cannot register domain names.
- **C**: Joint ventures are illegal outside Delaware.
- **D**: JVs never sign vendor contracts.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Understanding consolidated parent control vs co-owned JV governance shapes sanctions aggregation, financial consolidation, and technical infrastructure inheritance (`09-02`, `09-06`).

    - **Why B is incorrect**: Subsidiaries operate normal independent/shared domain portfolios.
    - **Why C is incorrect**: Joint ventures exist worldwide under corporate and partnership law.
    - **Why D is incorrect**: Incorporated JVs enter commercial contracts directly.

## 30. `M09-Q030` (GOSI-OBJ-06 | intermediate)

Which Balance Sheet identity MUST always hold true across consistent GAAP or IFRS accounting statements?

- **A**: `Total Assets = Total Liabilities + Shareholders Equity`
- **B**: `Operating Cash Flow = Revenue + Inventory`
- **C**: `Net Income = Total Assets / Current Ratio`
- **D**: `Gross Profit = Liabilities - Equity`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Double-entry accounting balances asset resources strictly against creditor liabilities plus owner equity (`09-05`).

    - **Why B is incorrect**: Operating cash flow reconciles Net Income + non-cash charges and working capital shifts.
    - **Why C is incorrect**: Income flow metrics cannot be equated arbitrarily to balance sheet ratios.
    - **Why D is incorrect**: Gross profit equals `Revenue - Cost of Goods Sold`.

## 31. `M09-Q031` (GOSI-OBJ-06 | intermediate)

Running `osint-corp-norm` clusters `'Meridian Freight Solutions Ltd.'` and `'Meridian Freight Solutions Limited'` to `'meridian freight solutions'`. Does clustering legal-name variants confirm both records are one single corporation?

- **A**: No—`entity_uid` shows distinct jurisdictions (`gb:10948211` vs `us_de:8891204`). Name normalization flags candidate duplicates requiring subsidiary filing or officer corroboration.
- **B**: Yes—US Delaware LLCs automatically duplicate UK registrations.
- **C**: Yes—`Limited` and `Ltd.` always mean identical entities.
- **D**: No—because LEIs only check lowercase strings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Matching normalized names across distinct jurisdictions could reflect either an international sister subsidiary OR complete coincidence—verify officers/filings before merging (`LAB-09-01`).

    - **Why B is incorrect**: Each state/country incorporates independent legal entities.
    - **Why C is incorrect**: Unrelated domestic companies routinely pick identical English names in separate jurisdictions.
    - **Why D is incorrect**: ISO 17442 LEIs are upper-case 20-character alphanumeric codes.

## 32. `M09-Q032` (GOSI-OBJ-06 | intermediate)

Verify ISO 7064 Mod 97-10 validation: why does `osint-corp-norm --lei 5493001KJTIIGC8Y1R99` return `valid: false` while `...1R12` passes?

- **A**: Altering the trailing 2 check digits from `12` to `99` changes the integer modulo 97 remainder away from `1` (`mod 97 != 1`).
- **B**: 99 exceeds the year 1999.
- **C**: LEIs cannot end with odd numbers.
- **D**: GLEIF restricts check digits to `12` exclusively.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    The trailing two digits solve `remainder == 1 (mod 97)` uniquely for each 18-character prefix (`09-02`).

    - **Why B is incorrect**: Check digits are modulo arithmetic residues, not calendar years.
    - **Why C is incorrect**: Valid LEIs regularly end in odd or even check pairs spanning `02`–`98`.
    - **Why D is incorrect**: Each entity code produces its own unique 2-digit check pair.

## 33. `M09-Q033` (GOSI-OBJ-06 | beginner)

What does an **unqualified ('clean') vs 'going-concern'** paragraph inside a corporate financial audit report signify for vendor selection?

- **A**: A going-concern warning reveals auditors harbor substantial doubt that the vendor can fund normal operations over the next 12 months—a major supplier delivery warning.
- **B**: Going-concern means the auditor endorses fast rapid expansion.
- **C**: Unqualified means the auditor failed to review the company.
- **D**: Audit reports review only domain DNS TTL settings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Auditor going-concern paragraphs provide authoritative independent solvency alerts (`09-05`).

    - **Why B is incorrect**: 'Going concern' doubts question near-term business survival.
    - **Why C is incorrect**: 'Unqualified' is positive terminology indicating clean fair presentation without scope restrictions.
    - **Why D is incorrect**: Auditors inspect financial statements and internal accounting controls.

## 34. `M09-Q034` (GOSI-OBJ-06 | intermediate)

Why should corporate intelligence workflows fuse public **RDAP/CT logs** (`08`) with **corporate registries** (`09`) rather than treating company filings cleanly in isolation?

- **A**: Technical domains, `MX`/`TXT` vendor verifications, and newly minted lookalike certificates expose undisclosed brands, acquisition domains, shadow IT, and live impersonation months faster than annual corporate filings.
- **B**: RDAP registries store complete audited cash flow tables.
- **C**: Certificate logs enforce corporate dividend payouts.
- **D**: Combining technical and legal evidence bypasses copyright law.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Cross-domain correlation connects static legal charters with real-time operational infrastructure and active brand threats (`09-06`, `09-11`).

    - **Why B is incorrect**: RDAP stores domain/IP registration metadata exclusively.
    - **Why C is incorrect**: TLS issuance operates independently of corporate governance finances.
    - **Why D is incorrect**: Lawful OSINT honors copyright and license rules regardless of data fusion.

## 35. `M09-Q035` (GOSI-OBJ-06 | intermediate)

Why must analysts evaluate **resignation/turnover cadence of directors and statutory auditors** carefully without asserting wrongdoing immediately?

- **A**: Frequent abrupt auditor changes warrant deeper governance inquiry, yet routine executive turnover also follows mergers, retirements, or private equity exits cleanly.
- **B**: Any CEO departure confirms SEC accounting fraud.
- **C**: Auditors remain employed forever unless fired for crime.
- **D**: Corporate filings forbid appointing new officers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Governance churn is a triage signal tested via `Form 8-K` Item 4.01/5.02 explanations and alternative benign hypotheses (`09-01`, `09-12`).

    - **Why B is incorrect**: Executives transition routinely for career, acquisition, or retirement reasons.
    - **Why C is incorrect**: Boards periodically rotate external audit firms under governance best practices.
    - **Why D is incorrect**: Updated officer filings reflect normal corporate lifecycle changes.

## 36. `M09-Q036` (GOSI-OBJ-03 | beginner)

Why is **OpenRefine** (`BSD-3-Clause`) widely paired with raw corporate procurement CSV exports?

- **A**: It enables interactive key-collision clustering and reversible facets locally (`127.0.0.1`) to standardize messy vendor strings (`'Corp.'`, `'Corporation'`) without sending proprietary supplier lists to external SaaS services.
- **B**: It submits automated FOIA requests to SEC EDGAR.
- **C**: It executes raw SQLite kernel injections.
- **D**: It scrapes CAPTCHA-locked corporate portals automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Local offline clustering standardizes procurement entities cleanly while protecting sensitive vendor evaluation lists (`09-tools/openrefine.md`).

    - **Why B is incorrect**: OpenRefine is an offline data-cleaning workbench, not a FOIA portal.
    - **Why C is incorrect**: OpenRefine runs locally inside sandboxed memory without kernel SQL injection features.
    - **Why D is incorrect**: Bypassing CAPTCHAs violates OSINT rules and OpenRefine doesn't automate CAPTCHA breaking.

## 37. `M09-Q037` (GOSI-OBJ-06 | intermediate)

Company `X` (`Debt-to-Equity = 0.4x`, `Quick Ratio = 2.1`) vs Company `Y` (`Debt-to-Equity = 4.2x`, `Quick Ratio = 0.45`). Which company has higher near-term solvency resilience during an interest-rate or credit shock?

- **A**: Company `X` (low debt leverage and ample liquid quick assets > 2x current obligations)
- **B**: Company `Y` (higher debt ratio multiplies liquid reserves automatically)
- **C**: Both exhibit identical solvency resilience
- **D**: Neither can be compared without knowing domain registrar TTL

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Low leverage + strong liquid asset coverage insulates Company `X` during credit tightening compared to heavily leveraged, cash-tight Company `Y` (`09-05`).

    - **Why B is incorrect**: 4.2x Debt/Equity signals heavy debt obligations relative to equity cushion.
    - **Why C is incorrect**: Financial metrics show starkly contrasting balance-sheet stability.
    - **Why D is incorrect**: Balance-sheet ratios operate independently of DNS TTLs.

## 38. `M09-Q038` (GOSI-OBJ-06 | intermediate)

When reviewing `SEC Form 8-K` filings (`09-03`), why are 8-K reports monitored between quarterly `10-Q` deadlines?

- **A**: `Form 8-K` mandates rapid ~4-business-day disclosure of unscheduled material events including CEO/auditor changes, cyber incidents (`Item 1.05`), bankruptcies, and major acquisitions.
- **B**: Form 8-K contains annual employee cafeterias schedules.
- **C**: Form 8-K replaces XBRL GAAP rules completely.
- **D**: Form 8-K applies exclusively to UK LLP firms.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `8-K` provides timely event-driven risk awareness between slow quarterly/annual accounting reports (`09-03`).

    - **Why B is incorrect**: `8-K` tracks material corporate investor events cleanly.
    - **Why C is incorrect**: `8-K` supplements `10-Q`/`10-K` periodic GAAP reporting.
    - **Why D is incorrect**: `Form 8-K` is a US SEC EDGAR statutory filing.

## 39. `M09-Q039` (GOSI-OBJ-06 | beginner)

Why should an organization defending against corporate brand impersonation implement **`DMARC p=reject`** alongside **`CAA`** DNS policies?

- **A**: `DMARC p=reject` blocks unauthorized lookalike mail spoofing the primary corporate domain, while `CAA` restricts unauthorized CAs from issuing certificates (`08-05`, `09-11`).
- **B**: `DMARC` locks UK Companies House director filings automatically.
- **C**: `CAA` hides all SEC 10-K filings.
- **D**: Both stop all phonetic corporate name collisions inside OFAC lists.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Infrastructure hardening (`DMARC` + `CAA` + passive CT monitoring) sharply reduces corporate impersonation surfaces (`09-11`).

    - **Why B is incorrect**: Corporate registries require registrar/filing authentication PINs, unrelated to email DMARC.
    - **Why C is incorrect**: Public securities filings remain accessible on SEC EDGAR.
    - **Why D is incorrect**: Email/PKI policies never change statutory business names in watchlists.

## 40. `M09-Q040` (GOSI-OBJ-01 | intermediate)

In `LAB-09-04`, `osint-corp-dd` returns `overall_triage: ELEVATED_REVIEW` even though `corroborated_hits` is empty (`Meridian Freight LLC` cleared as collision). Why was `ELEVATED_REVIEW` triggered cleanly?

- **A**: `Harbor Freight Test Corp`'s FY2026 financial indicators (`Current Ratio 0.9`, `Debt/Equity 3.0x`, `OCF < 0`, `62%` single customer, related-party notes) justify targeted commercial/credit risk follow-up independently of sanctions.
- **B**: `osint-corp-dd` marks every UK company as elevated automatically.
- **C**: Cleared name collisions automatically fail due diligence.
- **D**: LEI `5493001KJTIIGC8Y1R12` failed Mod 97.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Holistic due diligence tracks financial, ownership, and regulatory risk axes separately—financial delivery risk requires contractual mitigation even cleanly cleared of sanctions (`09-12`).

    - **Why B is incorrect**: UK registration (`gb`) operates neutrally without risk penalties.
    - **Why C is incorrect**: Adjudicated false-positive collisions are cleanly separated from `corroborated_hits`.
    - **Why D is incorrect**: LEI `5493001KJTIIGC8Y1R12` verified `valid: true`.

