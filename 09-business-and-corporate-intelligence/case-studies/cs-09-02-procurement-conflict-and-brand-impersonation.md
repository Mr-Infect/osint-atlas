# Case Study CS-09-02: Financial Divergence, Procurement & Corporate Impersonation

**Case ID:** `CS-09-02` | **Status:** Fictional Educational Scenario | **Related Lessons:** `09-05`, `09-09`, `09-10`, `09-11`

## 1. Scenario & Intelligence Requirements
Municipal buyer `OCDS-DOC-2026-01` requested due diligence on contractor **Harbor Freight Test Corp** after a freshly registered portal (`harborfreight-billing.test`) emailed an updated wire-transfer notice.

## 2. Evidence & Reasoning
- **Financial Trend (`osint-fin`)**: Between FY25 and FY26, `Current Ratio` deteriorated from `1.57` to `0.90`, `Debt-to-Equity` jumped to `3.0x`, `Operating Cash Flow` turned negative (`-$120k`) despite positive accounting `Net Income ($400k)`, and top-customer revenue reliance spiked to `62%` alongside related-party lease notes.
- **Impersonation Check (`09-10`, `08-14`)**: Cross-checking official disclosures and email alignment confirmed `harborfreight-billing.test` lacked historical registry presence or valid corporate domain DMARC alignment.

## 3. Findings & Recommendations
1. **Impersonation**: Reject bank-routing changes from `harborfreight-billing.test` cleanly via out-of-band confirmation at official registry contacts.
2. **Supplier Risk**: Require performance bonds or staged milestone payments rather than accusing Harbor Freight Test Corp of fraud purely from FY26 working-capital strain.
