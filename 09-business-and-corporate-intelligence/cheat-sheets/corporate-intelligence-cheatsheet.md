# Module 09 — Corporate & Business Intelligence Cheat Sheet

## 1. Multi-Hop UBO Calculation Rule
Suppose Natural Person `P` owns **60%** of `HoldCo A`, and `HoldCo A` owns **50%** of `Operating Co B`, AND `P` also directly owns **10%** of `Co B`:
- **Indirect equity through `HoldCo A`**: `0.60 * 0.50 = 0.30` (`30.0%`)
- **Total effective economic ownership**: `30.0% + 10.0% = 40.0%` (`>= 25%` UBO threshold triggered!).
- **Control vs. Equity Caveat**: Even owning `< 25%` equity via non-voting shares can co-exist with **100% voting/veto control** via golden shares or sole director appointment! Always inspect governance/articles, not just percentage shares.

## 2. ISO 17442 LEI Format (`20` Characters)
`[4-char LOU prefix] [00 reserved] [12-char alphanumeric entity] [2-char check digits]`
Validate check digits using **ISO 7064 Mod 97-10** (convert `A=10..Z=35`, integer modulo `97 == 1`).

## 3. Core Financial Health Ratios
- `Current Ratio = Current Assets / Current Liabilities` (`< 1.0` signals tight near-term obligations coverage).
- `Quick Ratio = (Current Assets - Inventory) / Current Liabilities` (removes illiquid stock).
- `Debt-to-Equity = Total Liabilities / Total Equity` (elevated leverage heightens refinancing risk).
- `Operating Cash Flow / Net Income`: Consistently `< 0.5` raises **earnings-quality / receivable accrual** questions!

## 4. Red Flag vs. Proof Discipline
Shared registered agents, recent director turnover, name similarity to sanctioned entities, or a single unprofitable year are **investigative triage cues**, NEVER standalone proof of fraud or sanctions violation.
