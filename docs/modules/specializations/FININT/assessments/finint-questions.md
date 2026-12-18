# FININT Specialization Assessment (Corporate and Financial Intelligence)

Total verified original practice questions: **30**.
Run interactively via CLI: `.venv/bin/osint-exam --module SPEC-FININT --count 10`.

## 1. `SPEC-FININT-Q001` (SPEC-FININT | beginner)

[FININT Foundation #1] What separates a registered statutory nominee director from an Ultimate Beneficial Owner (UBO)?

- **A**: A nominee fulfills formal registry filings, whereas a UBO exercises ultimate real equity ownership or effective economic control.
- **B**: UBO filings always list home street addresses globally.
- **C**: Registered offices represent primary factory warehouses.
- **D**: Legal Entity Identifiers replace all national tax numbers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): A nominee fulfills formal registry filings, whereas a UBO exercises ultimate real equity ownership or effective economic control. [FININT-01].

    - **Why B is incorrect**: Incorrect: 'UBO filings always list home street addresses globally.' conflicts with FININT standards (FININT-01).
    - **Why C is incorrect**: Incorrect: 'Registered offices represent primary factory warehouses.' conflicts with FININT standards (FININT-01).
    - **Why D is incorrect**: Incorrect: 'Legal Entity Identifiers replace all national tax numbers.' conflicts with FININT standards (FININT-01).

## 2. `SPEC-FININT-Q002` (SPEC-FININT | beginner)

[FININT Foundation #2] Why do layered holding structures across disparate jurisdictions complicate ownership graphs?

- **A**: LEI numbers automatically reveal confidential bank balances.
- **B**: Cross-border disclosure lags, bearer-share legacies, and incomplete foreign registries leave intermediate equity edges unresolved.
- **C**: Income statements record shareholder voting agreements cleanly.
- **D**: Companies House forbids corporate directors.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Cross-border disclosure lags, bearer-share legacies, and incomplete foreign registries leave intermediate equity edges unresolved. [FININT-02].

    - **Why A is incorrect**: Incorrect: 'LEI numbers automatically reveal confidential bank balances.' conflicts with FININT standards (FININT-02).
    - **Why C is incorrect**: Incorrect: 'Income statements record shareholder voting agreements cleanly.' conflicts with FININT standards (FININT-02).
    - **Why D is incorrect**: Incorrect: 'Companies House forbids corporate directors.' conflicts with FININT standards (FININT-02).

## 3. `SPEC-FININT-Q003` (SPEC-FININT | beginner)

[FININT Foundation #3] What liquidity signal does a Current Ratio (`Current Assets / Current Liabilities`) below `1.0` indicate?

- **A**: Guaranteed criminal insolvency fraud.
- **B**: Complete compliance with OFAC sanctions.
- **C**: Short-term obligations exceed liquid near-term assets, though industry working-capital norms must still be evaluated before inferring distress.
- **D**: Overstated net profit margin.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Short-term obligations exceed liquid near-term assets, though industry working-capital norms must still be evaluated before inferring distress. [FININT-03].

    - **Why A is incorrect**: Incorrect: 'Guaranteed criminal insolvency fraud.' conflicts with FININT standards (FININT-03).
    - **Why B is incorrect**: Incorrect: 'Complete compliance with OFAC sanctions.' conflicts with FININT standards (FININT-03).
    - **Why D is incorrect**: Incorrect: 'Overstated net profit margin.' conflicts with FININT standards (FININT-03).

## 4. `SPEC-FININT-Q004` (SPEC-FININT | beginner)

[FININT Foundation #4] Why does OSINT-ATLAS warn against treating unusual financial ratios alone as proof of fraud or money laundering?

- **A**: Public EDGAR filings intentionally randomize asset totals.
- **B**: Ratio math violates IFRS audit standards.
- **C**: Balance sheets exclude long-term debt completely.
- **D**: Seasonal inventory, capital expansion, leasing structure, and legitimate accounting standards drive large benign ratio swings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Seasonal inventory, capital expansion, leasing structure, and legitimate accounting standards drive large benign ratio swings. [FININT-03].

    - **Why A is incorrect**: Incorrect: 'Public EDGAR filings intentionally randomize asset totals.' conflicts with FININT standards (FININT-03).
    - **Why B is incorrect**: Incorrect: 'Ratio math violates IFRS audit standards.' conflicts with FININT standards (FININT-03).
    - **Why C is incorrect**: Incorrect: 'Balance sheets exclude long-term debt completely.' conflicts with FININT standards (FININT-03).

## 5. `SPEC-FININT-Q005` (SPEC-FININT | beginner)

[FININT Foundation #5] When screening an entity name against OFAC or UN sanctions lists, why trigger manual review on fuzzy lexical matches?

- **A**: Common corporate tokens (`Meridian`, `Pelagic`) create high false-positive collisions; analysts must verify birthdates, LEIs, addresses, and jurisdictions.
- **B**: Exact string matches never miss transliterated names.
- **C**: OFAC lists prohibit secondary entity verification.
- **D**: High Jaro-Winkler similarity implies legal sanctions liability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Common corporate tokens (`Meridian`, `Pelagic`) create high false-positive collisions; analysts must verify birthdates, LEIs, addresses, and jurisdictions. [FININT-04].

    - **Why B is incorrect**: Incorrect: 'Exact string matches never miss transliterated names.' conflicts with FININT standards (FININT-04).
    - **Why C is incorrect**: Incorrect: 'OFAC lists prohibit secondary entity verification.' conflicts with FININT standards (FININT-04).
    - **Why D is incorrect**: Incorrect: 'High Jaro-Winkler similarity implies legal sanctions liability.' conflicts with FININT standards (FININT-04).

## 6. `SPEC-FININT-Q006` (SPEC-FININT | beginner)

[FININT Foundation #6] In public procurement due diligence, what red-flag pattern warrants deeper verification—not automatic accusation?

- **A**: Purchasing standard office software from two public distributors.
- **B**: Newly formed vendor winning sole-source awards tied to shared registered agents or undisclosed conflicts of interest.
- **C**: Updating corporate LEI renewal annually via GLEIF.
- **D**: Publishing audited IFRS cash-flow statements.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Newly formed vendor winning sole-source awards tied to shared registered agents or undisclosed conflicts of interest. [FININT-05].

    - **Why A is incorrect**: Incorrect: 'Purchasing standard office software from two public distributors.' conflicts with FININT standards (FININT-05).
    - **Why C is incorrect**: Incorrect: 'Updating corporate LEI renewal annually via GLEIF.' conflicts with FININT standards (FININT-05).
    - **Why D is incorrect**: Incorrect: 'Publishing audited IFRS cash-flow statements.' conflicts with FININT standards (FININT-05).

## 7. `SPEC-FININT-Q007` (SPEC-FININT | intermediate)

[FININT Technical #7] Analyzing telemetry for `FININT-06`: what distinguishes a Cash Flow Statement from an accrual-based Income Statement?

- **A**: Reports shareholder voting rights exclusively.
- **B**: Excludes debt service obligations by regulation.
- **C**: Tracks real cash inflows/outflows across operations, investing, and financing rather than non-cash accounting revenue recognition.
- **D**: Measures website domain DNS TTL stability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Tracks real cash inflows/outflows across operations, investing, and financing rather than non-cash accounting revenue recognition. [FININT-06].

    - **Why A is incorrect**: Incorrect: 'Reports shareholder voting rights exclusively.' conflicts with FININT standards (FININT-06).
    - **Why B is incorrect**: Incorrect: 'Excludes debt service obligations by regulation.' conflicts with FININT standards (FININT-06).
    - **Why D is incorrect**: Incorrect: 'Measures website domain DNS TTL stability.' conflicts with FININT standards (FININT-06).

## 8. `SPEC-FININT-Q008` (SPEC-FININT | intermediate)

[FININT Technical #8] Analyzing telemetry for `FININT-01`: what organization issues standardized 20-character ISO 17442 Legal Entity Identifiers (LEIs)?

- **A**: FIRST EPSS Special Interest Group.
- **B**: Tor Project Directory Authorities.
- **C**: UNESCO Humanitarian Heritage Registry.
- **D**: Global Legal Entity Identifier Foundation (GLEIF) and accredited Local Operating Units.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Global Legal Entity Identifier Foundation (GLEIF) and accredited Local Operating Units. [FININT-01].

    - **Why A is incorrect**: Incorrect: 'FIRST EPSS Special Interest Group.' conflicts with FININT standards (FININT-01).
    - **Why B is incorrect**: Incorrect: 'Tor Project Directory Authorities.' conflicts with FININT standards (FININT-01).
    - **Why C is incorrect**: Incorrect: 'UNESCO Humanitarian Heritage Registry.' conflicts with FININT standards (FININT-01).

## 9. `SPEC-FININT-Q009` (SPEC-FININT | intermediate)

[FININT Technical #9] Analyzing telemetry for `FININT-02`: when entity resolution yields two companies sharing an identical name in two jurisdictions, what is the safe action?

- **A**: Keep distinct canonical entity IDs separated (`jurisdiction + reg_id`) rather than prematurely merging ownership graphs.
- **B**: Merge nodes automatically using highest Jaro-Winkler score.
- **C**: Delete the older company filing from `intel_db`.
- **D**: Assume common parent beneficial ownership.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Keep distinct canonical entity IDs separated (`jurisdiction + reg_id`) rather than prematurely merging ownership graphs. [FININT-02].

    - **Why B is incorrect**: Incorrect: 'Merge nodes automatically using highest Jaro-Winkler score.' conflicts with FININT standards (FININT-02).
    - **Why C is incorrect**: Incorrect: 'Delete the older company filing from `intel_db`.' conflicts with FININT standards (FININT-02).
    - **Why D is incorrect**: Incorrect: 'Assume common parent beneficial ownership.' conflicts with FININT standards (FININT-02).

## 10. `SPEC-FININT-Q010` (SPEC-FININT | intermediate)

[FININT Technical #10] Analyzing telemetry for `FININT-04`: what ethics rule governs `FININT` outputs inside OSINT-ATLAS regarding automated legal judgments?

- **A**: Ban reading public SEC EDGAR 10-K disclosures.
- **B**: Never produce automated legal/sanctions guilt conclusions or adverse credit/employment decisions against real individuals.
- **C**: Skip citing evidence IDs inside corporate charts.
- **D**: Encrypt public registries inside proprietary containers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Never produce automated legal/sanctions guilt conclusions or adverse credit/employment decisions against real individuals. [FININT-04].

    - **Why A is incorrect**: Incorrect: 'Ban reading public SEC EDGAR 10-K disclosures.' conflicts with FININT standards (FININT-04).
    - **Why C is incorrect**: Incorrect: 'Skip citing evidence IDs inside corporate charts.' conflicts with FININT standards (FININT-04).
    - **Why D is incorrect**: Incorrect: 'Encrypt public registries inside proprietary containers.' conflicts with FININT standards (FININT-04).

## 11. `SPEC-FININT-Q011` (SPEC-FININT | intermediate)

[FININT Technical #11] Analyzing telemetry for `FININT-01`: what separates a registered statutory nominee director from an Ultimate Beneficial Owner (UBO)?

- **A**: UBO filings always list home street addresses globally.
- **B**: Registered offices represent primary factory warehouses.
- **C**: A nominee fulfills formal registry filings, whereas a UBO exercises ultimate real equity ownership or effective economic control.
- **D**: Legal Entity Identifiers replace all national tax numbers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): A nominee fulfills formal registry filings, whereas a UBO exercises ultimate real equity ownership or effective economic control. [FININT-01].

    - **Why A is incorrect**: Incorrect: 'UBO filings always list home street addresses globally.' conflicts with FININT standards (FININT-01).
    - **Why B is incorrect**: Incorrect: 'Registered offices represent primary factory warehouses.' conflicts with FININT standards (FININT-01).
    - **Why D is incorrect**: Incorrect: 'Legal Entity Identifiers replace all national tax numbers.' conflicts with FININT standards (FININT-01).

## 12. `SPEC-FININT-Q012` (SPEC-FININT | intermediate)

[FININT Technical #12] Analyzing telemetry for `FININT-02`: why do layered holding structures across disparate jurisdictions complicate ownership graphs?

- **A**: LEI numbers automatically reveal confidential bank balances.
- **B**: Income statements record shareholder voting agreements cleanly.
- **C**: Companies House forbids corporate directors.
- **D**: Cross-border disclosure lags, bearer-share legacies, and incomplete foreign registries leave intermediate equity edges unresolved.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Cross-border disclosure lags, bearer-share legacies, and incomplete foreign registries leave intermediate equity edges unresolved. [FININT-02].

    - **Why A is incorrect**: Incorrect: 'LEI numbers automatically reveal confidential bank balances.' conflicts with FININT standards (FININT-02).
    - **Why B is incorrect**: Incorrect: 'Income statements record shareholder voting agreements cleanly.' conflicts with FININT standards (FININT-02).
    - **Why C is incorrect**: Incorrect: 'Companies House forbids corporate directors.' conflicts with FININT standards (FININT-02).

## 13. `SPEC-FININT-Q013` (SPEC-FININT | intermediate)

[FININT Technical #13] Analyzing telemetry for `FININT-03`: what liquidity signal does a Current Ratio (`Current Assets / Current Liabilities`) below `1.0` indicate?

- **A**: Short-term obligations exceed liquid near-term assets, though industry working-capital norms must still be evaluated before inferring distress.
- **B**: Guaranteed criminal insolvency fraud.
- **C**: Complete compliance with OFAC sanctions.
- **D**: Overstated net profit margin.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Short-term obligations exceed liquid near-term assets, though industry working-capital norms must still be evaluated before inferring distress. [FININT-03].

    - **Why B is incorrect**: Incorrect: 'Guaranteed criminal insolvency fraud.' conflicts with FININT standards (FININT-03).
    - **Why C is incorrect**: Incorrect: 'Complete compliance with OFAC sanctions.' conflicts with FININT standards (FININT-03).
    - **Why D is incorrect**: Incorrect: 'Overstated net profit margin.' conflicts with FININT standards (FININT-03).

## 14. `SPEC-FININT-Q014` (SPEC-FININT | intermediate)

[FININT Technical #14] Analyzing telemetry for `FININT-03`: why does OSINT-ATLAS warn against treating unusual financial ratios alone as proof of fraud or money laundering?

- **A**: Public EDGAR filings intentionally randomize asset totals.
- **B**: Seasonal inventory, capital expansion, leasing structure, and legitimate accounting standards drive large benign ratio swings.
- **C**: Ratio math violates IFRS audit standards.
- **D**: Balance sheets exclude long-term debt completely.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Seasonal inventory, capital expansion, leasing structure, and legitimate accounting standards drive large benign ratio swings. [FININT-03].

    - **Why A is incorrect**: Incorrect: 'Public EDGAR filings intentionally randomize asset totals.' conflicts with FININT standards (FININT-03).
    - **Why C is incorrect**: Incorrect: 'Ratio math violates IFRS audit standards.' conflicts with FININT standards (FININT-03).
    - **Why D is incorrect**: Incorrect: 'Balance sheets exclude long-term debt completely.' conflicts with FININT standards (FININT-03).

## 15. `SPEC-FININT-Q015` (SPEC-FININT | intermediate)

[FININT Technical #15] Analyzing telemetry for `FININT-04`: when screening an entity name against OFAC or UN sanctions lists, why trigger manual review on fuzzy lexical matches?

- **A**: Exact string matches never miss transliterated names.
- **B**: OFAC lists prohibit secondary entity verification.
- **C**: Common corporate tokens (`Meridian`, `Pelagic`) create high false-positive collisions; analysts must verify birthdates, LEIs, addresses, and jurisdictions.
- **D**: High Jaro-Winkler similarity implies legal sanctions liability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Common corporate tokens (`Meridian`, `Pelagic`) create high false-positive collisions; analysts must verify birthdates, LEIs, addresses, and jurisdictions. [FININT-04].

    - **Why A is incorrect**: Incorrect: 'Exact string matches never miss transliterated names.' conflicts with FININT standards (FININT-04).
    - **Why B is incorrect**: Incorrect: 'OFAC lists prohibit secondary entity verification.' conflicts with FININT standards (FININT-04).
    - **Why D is incorrect**: Incorrect: 'High Jaro-Winkler similarity implies legal sanctions liability.' conflicts with FININT standards (FININT-04).

## 16. `SPEC-FININT-Q016` (SPEC-FININT | intermediate)

[FININT Case Scenario #16] During a live fictional audit referencing `FININT-05`: in public procurement due diligence, what red-flag pattern warrants deeper verification—not automatic accusation?

- **A**: Purchasing standard office software from two public distributors.
- **B**: Updating corporate LEI renewal annually via GLEIF.
- **C**: Publishing audited IFRS cash-flow statements.
- **D**: Newly formed vendor winning sole-source awards tied to shared registered agents or undisclosed conflicts of interest.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Newly formed vendor winning sole-source awards tied to shared registered agents or undisclosed conflicts of interest. [FININT-05].

    - **Why A is incorrect**: Incorrect: 'Purchasing standard office software from two public distributors.' conflicts with FININT standards (FININT-05).
    - **Why B is incorrect**: Incorrect: 'Updating corporate LEI renewal annually via GLEIF.' conflicts with FININT standards (FININT-05).
    - **Why C is incorrect**: Incorrect: 'Publishing audited IFRS cash-flow statements.' conflicts with FININT standards (FININT-05).

## 17. `SPEC-FININT-Q017` (SPEC-FININT | intermediate)

[FININT Case Scenario #17] During a live fictional audit referencing `FININT-06`: what distinguishes a Cash Flow Statement from an accrual-based Income Statement?

- **A**: Tracks real cash inflows/outflows across operations, investing, and financing rather than non-cash accounting revenue recognition.
- **B**: Reports shareholder voting rights exclusively.
- **C**: Excludes debt service obligations by regulation.
- **D**: Measures website domain DNS TTL stability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Tracks real cash inflows/outflows across operations, investing, and financing rather than non-cash accounting revenue recognition. [FININT-06].

    - **Why B is incorrect**: Incorrect: 'Reports shareholder voting rights exclusively.' conflicts with FININT standards (FININT-06).
    - **Why C is incorrect**: Incorrect: 'Excludes debt service obligations by regulation.' conflicts with FININT standards (FININT-06).
    - **Why D is incorrect**: Incorrect: 'Measures website domain DNS TTL stability.' conflicts with FININT standards (FININT-06).

## 18. `SPEC-FININT-Q018` (SPEC-FININT | intermediate)

[FININT Case Scenario #18] During a live fictional audit referencing `FININT-01`: what organization issues standardized 20-character ISO 17442 Legal Entity Identifiers (LEIs)?

- **A**: FIRST EPSS Special Interest Group.
- **B**: Global Legal Entity Identifier Foundation (GLEIF) and accredited Local Operating Units.
- **C**: Tor Project Directory Authorities.
- **D**: UNESCO Humanitarian Heritage Registry.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Global Legal Entity Identifier Foundation (GLEIF) and accredited Local Operating Units. [FININT-01].

    - **Why A is incorrect**: Incorrect: 'FIRST EPSS Special Interest Group.' conflicts with FININT standards (FININT-01).
    - **Why C is incorrect**: Incorrect: 'Tor Project Directory Authorities.' conflicts with FININT standards (FININT-01).
    - **Why D is incorrect**: Incorrect: 'UNESCO Humanitarian Heritage Registry.' conflicts with FININT standards (FININT-01).

## 19. `SPEC-FININT-Q019` (SPEC-FININT | intermediate)

[FININT Case Scenario #19] During a live fictional audit referencing `FININT-02`: when entity resolution yields two companies sharing an identical name in two jurisdictions, what is the safe action?

- **A**: Merge nodes automatically using highest Jaro-Winkler score.
- **B**: Delete the older company filing from `intel_db`.
- **C**: Keep distinct canonical entity IDs separated (`jurisdiction + reg_id`) rather than prematurely merging ownership graphs.
- **D**: Assume common parent beneficial ownership.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Keep distinct canonical entity IDs separated (`jurisdiction + reg_id`) rather than prematurely merging ownership graphs. [FININT-02].

    - **Why A is incorrect**: Incorrect: 'Merge nodes automatically using highest Jaro-Winkler score.' conflicts with FININT standards (FININT-02).
    - **Why B is incorrect**: Incorrect: 'Delete the older company filing from `intel_db`.' conflicts with FININT standards (FININT-02).
    - **Why D is incorrect**: Incorrect: 'Assume common parent beneficial ownership.' conflicts with FININT standards (FININT-02).

## 20. `SPEC-FININT-Q020` (SPEC-FININT | intermediate)

[FININT Case Scenario #20] During a live fictional audit referencing `FININT-04`: what ethics rule governs `FININT` outputs inside OSINT-ATLAS regarding automated legal judgments?

- **A**: Ban reading public SEC EDGAR 10-K disclosures.
- **B**: Skip citing evidence IDs inside corporate charts.
- **C**: Encrypt public registries inside proprietary containers.
- **D**: Never produce automated legal/sanctions guilt conclusions or adverse credit/employment decisions against real individuals.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Never produce automated legal/sanctions guilt conclusions or adverse credit/employment decisions against real individuals. [FININT-04].

    - **Why A is incorrect**: Incorrect: 'Ban reading public SEC EDGAR 10-K disclosures.' conflicts with FININT standards (FININT-04).
    - **Why B is incorrect**: Incorrect: 'Skip citing evidence IDs inside corporate charts.' conflicts with FININT standards (FININT-04).
    - **Why C is incorrect**: Incorrect: 'Encrypt public registries inside proprietary containers.' conflicts with FININT standards (FININT-04).

## 21. `SPEC-FININT-Q021` (SPEC-FININT | intermediate)

[FININT Case Scenario #21] During a live fictional audit referencing `FININT-01`: what separates a registered statutory nominee director from an Ultimate Beneficial Owner (UBO)?

- **A**: A nominee fulfills formal registry filings, whereas a UBO exercises ultimate real equity ownership or effective economic control.
- **B**: UBO filings always list home street addresses globally.
- **C**: Registered offices represent primary factory warehouses.
- **D**: Legal Entity Identifiers replace all national tax numbers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): A nominee fulfills formal registry filings, whereas a UBO exercises ultimate real equity ownership or effective economic control. [FININT-01].

    - **Why B is incorrect**: Incorrect: 'UBO filings always list home street addresses globally.' conflicts with FININT standards (FININT-01).
    - **Why C is incorrect**: Incorrect: 'Registered offices represent primary factory warehouses.' conflicts with FININT standards (FININT-01).
    - **Why D is incorrect**: Incorrect: 'Legal Entity Identifiers replace all national tax numbers.' conflicts with FININT standards (FININT-01).

## 22. `SPEC-FININT-Q022` (SPEC-FININT | intermediate)

[FININT Case Scenario #22] During a live fictional audit referencing `FININT-02`: why do layered holding structures across disparate jurisdictions complicate ownership graphs?

- **A**: LEI numbers automatically reveal confidential bank balances.
- **B**: Cross-border disclosure lags, bearer-share legacies, and incomplete foreign registries leave intermediate equity edges unresolved.
- **C**: Income statements record shareholder voting agreements cleanly.
- **D**: Companies House forbids corporate directors.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Cross-border disclosure lags, bearer-share legacies, and incomplete foreign registries leave intermediate equity edges unresolved. [FININT-02].

    - **Why A is incorrect**: Incorrect: 'LEI numbers automatically reveal confidential bank balances.' conflicts with FININT standards (FININT-02).
    - **Why C is incorrect**: Incorrect: 'Income statements record shareholder voting agreements cleanly.' conflicts with FININT standards (FININT-02).
    - **Why D is incorrect**: Incorrect: 'Companies House forbids corporate directors.' conflicts with FININT standards (FININT-02).

## 23. `SPEC-FININT-Q023` (SPEC-FININT | intermediate)

[FININT Case Scenario #23] During a live fictional audit referencing `FININT-03`: what liquidity signal does a Current Ratio (`Current Assets / Current Liabilities`) below `1.0` indicate?

- **A**: Guaranteed criminal insolvency fraud.
- **B**: Complete compliance with OFAC sanctions.
- **C**: Short-term obligations exceed liquid near-term assets, though industry working-capital norms must still be evaluated before inferring distress.
- **D**: Overstated net profit margin.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Short-term obligations exceed liquid near-term assets, though industry working-capital norms must still be evaluated before inferring distress. [FININT-03].

    - **Why A is incorrect**: Incorrect: 'Guaranteed criminal insolvency fraud.' conflicts with FININT standards (FININT-03).
    - **Why B is incorrect**: Incorrect: 'Complete compliance with OFAC sanctions.' conflicts with FININT standards (FININT-03).
    - **Why D is incorrect**: Incorrect: 'Overstated net profit margin.' conflicts with FININT standards (FININT-03).

## 24. `SPEC-FININT-Q024` (SPEC-FININT | intermediate)

[FININT Case Scenario #24] During a live fictional audit referencing `FININT-03`: why does OSINT-ATLAS warn against treating unusual financial ratios alone as proof of fraud or money laundering?

- **A**: Public EDGAR filings intentionally randomize asset totals.
- **B**: Ratio math violates IFRS audit standards.
- **C**: Balance sheets exclude long-term debt completely.
- **D**: Seasonal inventory, capital expansion, leasing structure, and legitimate accounting standards drive large benign ratio swings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Seasonal inventory, capital expansion, leasing structure, and legitimate accounting standards drive large benign ratio swings. [FININT-03].

    - **Why A is incorrect**: Incorrect: 'Public EDGAR filings intentionally randomize asset totals.' conflicts with FININT standards (FININT-03).
    - **Why B is incorrect**: Incorrect: 'Ratio math violates IFRS audit standards.' conflicts with FININT standards (FININT-03).
    - **Why C is incorrect**: Incorrect: 'Balance sheets exclude long-term debt completely.' conflicts with FININT standards (FININT-03).

## 25. `SPEC-FININT-Q025` (SPEC-FININT | advanced)

[FININT Advanced Judgment #25] Resolving ambiguous evidence under `FININT-04`: when screening an entity name against OFAC or UN sanctions lists, why trigger manual review on fuzzy lexical matches?

- **A**: Common corporate tokens (`Meridian`, `Pelagic`) create high false-positive collisions; analysts must verify birthdates, LEIs, addresses, and jurisdictions.
- **B**: Exact string matches never miss transliterated names.
- **C**: OFAC lists prohibit secondary entity verification.
- **D**: High Jaro-Winkler similarity implies legal sanctions liability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Common corporate tokens (`Meridian`, `Pelagic`) create high false-positive collisions; analysts must verify birthdates, LEIs, addresses, and jurisdictions. [FININT-04].

    - **Why B is incorrect**: Incorrect: 'Exact string matches never miss transliterated names.' conflicts with FININT standards (FININT-04).
    - **Why C is incorrect**: Incorrect: 'OFAC lists prohibit secondary entity verification.' conflicts with FININT standards (FININT-04).
    - **Why D is incorrect**: Incorrect: 'High Jaro-Winkler similarity implies legal sanctions liability.' conflicts with FININT standards (FININT-04).

## 26. `SPEC-FININT-Q026` (SPEC-FININT | advanced)

[FININT Advanced Judgment #26] Resolving ambiguous evidence under `FININT-05`: in public procurement due diligence, what red-flag pattern warrants deeper verification—not automatic accusation?

- **A**: Purchasing standard office software from two public distributors.
- **B**: Newly formed vendor winning sole-source awards tied to shared registered agents or undisclosed conflicts of interest.
- **C**: Updating corporate LEI renewal annually via GLEIF.
- **D**: Publishing audited IFRS cash-flow statements.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Newly formed vendor winning sole-source awards tied to shared registered agents or undisclosed conflicts of interest. [FININT-05].

    - **Why A is incorrect**: Incorrect: 'Purchasing standard office software from two public distributors.' conflicts with FININT standards (FININT-05).
    - **Why C is incorrect**: Incorrect: 'Updating corporate LEI renewal annually via GLEIF.' conflicts with FININT standards (FININT-05).
    - **Why D is incorrect**: Incorrect: 'Publishing audited IFRS cash-flow statements.' conflicts with FININT standards (FININT-05).

## 27. `SPEC-FININT-Q027` (SPEC-FININT | advanced)

[FININT Advanced Judgment #27] Resolving ambiguous evidence under `FININT-06`: what distinguishes a Cash Flow Statement from an accrual-based Income Statement?

- **A**: Reports shareholder voting rights exclusively.
- **B**: Excludes debt service obligations by regulation.
- **C**: Tracks real cash inflows/outflows across operations, investing, and financing rather than non-cash accounting revenue recognition.
- **D**: Measures website domain DNS TTL stability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Tracks real cash inflows/outflows across operations, investing, and financing rather than non-cash accounting revenue recognition. [FININT-06].

    - **Why A is incorrect**: Incorrect: 'Reports shareholder voting rights exclusively.' conflicts with FININT standards (FININT-06).
    - **Why B is incorrect**: Incorrect: 'Excludes debt service obligations by regulation.' conflicts with FININT standards (FININT-06).
    - **Why D is incorrect**: Incorrect: 'Measures website domain DNS TTL stability.' conflicts with FININT standards (FININT-06).

## 28. `SPEC-FININT-Q028` (SPEC-FININT | advanced)

[FININT Advanced Judgment #28] Resolving ambiguous evidence under `FININT-01`: what organization issues standardized 20-character ISO 17442 Legal Entity Identifiers (LEIs)?

- **A**: FIRST EPSS Special Interest Group.
- **B**: Tor Project Directory Authorities.
- **C**: UNESCO Humanitarian Heritage Registry.
- **D**: Global Legal Entity Identifier Foundation (GLEIF) and accredited Local Operating Units.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Global Legal Entity Identifier Foundation (GLEIF) and accredited Local Operating Units. [FININT-01].

    - **Why A is incorrect**: Incorrect: 'FIRST EPSS Special Interest Group.' conflicts with FININT standards (FININT-01).
    - **Why B is incorrect**: Incorrect: 'Tor Project Directory Authorities.' conflicts with FININT standards (FININT-01).
    - **Why C is incorrect**: Incorrect: 'UNESCO Humanitarian Heritage Registry.' conflicts with FININT standards (FININT-01).

## 29. `SPEC-FININT-Q029` (SPEC-FININT | advanced)

[FININT Advanced Judgment #29] Resolving ambiguous evidence under `FININT-02`: when entity resolution yields two companies sharing an identical name in two jurisdictions, what is the safe action?

- **A**: Keep distinct canonical entity IDs separated (`jurisdiction + reg_id`) rather than prematurely merging ownership graphs.
- **B**: Merge nodes automatically using highest Jaro-Winkler score.
- **C**: Delete the older company filing from `intel_db`.
- **D**: Assume common parent beneficial ownership.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Keep distinct canonical entity IDs separated (`jurisdiction + reg_id`) rather than prematurely merging ownership graphs. [FININT-02].

    - **Why B is incorrect**: Incorrect: 'Merge nodes automatically using highest Jaro-Winkler score.' conflicts with FININT standards (FININT-02).
    - **Why C is incorrect**: Incorrect: 'Delete the older company filing from `intel_db`.' conflicts with FININT standards (FININT-02).
    - **Why D is incorrect**: Incorrect: 'Assume common parent beneficial ownership.' conflicts with FININT standards (FININT-02).

## 30. `SPEC-FININT-Q030` (SPEC-FININT | advanced)

[FININT Advanced Judgment #30] Resolving ambiguous evidence under `FININT-04`: what ethics rule governs `FININT` outputs inside OSINT-ATLAS regarding automated legal judgments?

- **A**: Ban reading public SEC EDGAR 10-K disclosures.
- **B**: Never produce automated legal/sanctions guilt conclusions or adverse credit/employment decisions against real individuals.
- **C**: Skip citing evidence IDs inside corporate charts.
- **D**: Encrypt public registries inside proprietary containers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Never produce automated legal/sanctions guilt conclusions or adverse credit/employment decisions against real individuals. [FININT-04].

    - **Why A is incorrect**: Incorrect: 'Ban reading public SEC EDGAR 10-K disclosures.' conflicts with FININT standards (FININT-04).
    - **Why C is incorrect**: Incorrect: 'Skip citing evidence IDs inside corporate charts.' conflicts with FININT standards (FININT-04).
    - **Why D is incorrect**: Incorrect: 'Encrypt public registries inside proprietary containers.' conflicts with FININT standards (FININT-04).

