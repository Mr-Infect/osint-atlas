# Lesson 09-05: Financial Statements and Corporate Filings

**Lesson ID:** `09-05` | **Estimated Study Duration:** 100 minutes | **Prerequisites:** `09-03` | **GOSI Alignment:** `GOSI-OBJ-06`

## Learning Objectives
1. Interpret the three core financial statements (**Balance Sheet**, **Income Statement**, **Cash Flow Statement**) plus **Auditor Opinions** and **Notes**.
2. Compute liquidity (`Current`, `Quick`), leverage (`Debt-to-Equity`), profitability (`Operating/Net Margin`), and quality (`OCF / Net Income`) ratios manually.
3. Diagnose related-party transactions and revenue concentration risks (`>= 25%` single-customer reliance) while respecting financial analysis limits.

---

## 1. Three Financial Statements & What They Test

| Statement | Time Semantics | Key Elements & Analytical Role |
|---|---|---|
| **Balance Sheet** | **Point-in-time snapshot** (`As of Dec 31`) | `Assets = Liabilities + Equity`; evaluates cash liquidity, inventory bloat, short-term vs long-term debt maturity |
| **Income Statement (`P&L`)** | **Period flow** (`FY 2026`) | `Revenue - COGS = Gross Profit - OpEx = Operating Income -> Net Income`; accrual accounting measures earned margin |
| **Cash Flow Statement** | **Actual cash movement** (`FY 2026`) | **Operating (`OCF`)**, Investing (`CapEx`), Financing (debt/equity raises); hardest to disguise artificially |

## 2. Manually Worked Financial Ratio Case
Suppose vendor **Harbor Freight Test Corp** (`FY 2026`) discloses:
- `Current Assets = $1,800k` (`Cash $250k`, `Accounts Receivable $950k`, `Inventory $600k`)
- `Current Liabilities = $2,000k` | `Total Liabilities = $4,500k` | `Total Equity = $1,500k`
- `Revenue = $5,000k` | `Net Income = $400k` | `Operating Cash Flow = -$120k` (negative cash!)

Calculations:
- **`Current Ratio`** = `1,800 / 2,000 = 0.90` (`< 1.0`: current liabilities exceed short-term assets!).
- **`Quick Ratio`** = `(1,800 - 600) / 2,000 = 0.60` (acute immediate liquidity pressure without selling slow inventory).
- **`Debt-to-Equity`** = `4,500 / 1,500 = 3.00x` (elevated financial leverage).
- **`Net Margin`** = `400 / 5,000 = 8.0%`, YET **`OCF / Net Income`** = `-120 / 400 = -0.30` -> **Red Flag Divergence**: accounting profit exists on paper primarily because unpaid receivables ballooned while actual operating cash drained out!

## 3. Auditor Reports, Footnotes & Related-Party Risk
- **Going-Concern / Qualified Audit Opinions**: An auditor paragraph warning of *"substantial doubt about ability to continue as a going concern"* signals urgent vendor delivery risk far sooner than stock prices!
- **Notes (`ASC 850` / `IAS 24` Related Parties & Segment Concentration)**: Footnotes reveal whether 60% of revenue comes from *one* government contract or leases paid directly to the CEO's private holding company.

## 4. Safe Offline Verification (`Local processing`)

```bash
# Local processing: evaluate 3-year synthetic financial statements cleanly
.venv/bin/osint-fin 09-business-and-corporate-intelligence/datasets/synthetic_financials.json
```

## 5. Limitations & Analytic Restraint
Private micro-companies (`UK Micro-Entity` exemptions) file severely abbreviated balance sheets without P&L revenue details. Moreover, high capital expenditure or rapid upfront contract hiring legitimately creates temporary negative cash flow—never diagnose "accounting fraud" purely from a single negative ratio without multi-year context.

## 6. Key Takeaways & References
- Always cross-check `Net Income` against `Operating Cash Flow` and read audit notes for going-concern and related-party leases.
- U.S. SEC Investor Guide to Financial Statements ([https://www.sec.gov/](https://www.sec.gov/)).
- **Next Lesson:** [09-06: Subsidiaries and Corporate Relationship Graphs](09-06-subsidiaries-and-corporate-relationship-graphs.md)
