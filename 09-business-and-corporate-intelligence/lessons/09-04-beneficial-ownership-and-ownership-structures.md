# Lesson 09-04: Beneficial Ownership and Ownership Structures

**Lesson ID:** `09-04` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `09-02`, `09-03` | **GOSI Alignment:** `GOSI-OBJ-06`

## Learning Objectives
1. Distinguish legal ownership (immediate shareholder of record) from **Ultimate Beneficial Ownership (`UBO`)** (natural persons holding `>= 25%` effective equity or decisive control).
2. Calculate effective equity accurately across multi-tier holding chains and branching direct + indirect stakes.
3. Identify control mechanisms below `25%` (`voting/golden shares`, `split-minority aggregation`, `OFAC 50% rule`) and safely resolve circular cross-holdings.

---

## 1. Multi-Hop UBO Calculation Mathematics
Under FATF Recommendation 24 and standard corporate AML/KYC frameworks (`UK PSC`, `EU AMLD`), identifying the *immediate* parent (`Northcrest Holdings LLC` owning `50%` of `Vendor Co.`) leaves the actual owner hidden unless traversed upward to natural individuals:

$$\text{Effective Ownership}(P \to T) = \sum_{\text{all acyclic paths}} \prod_{e \in \text{path}} w_e$$

**Worked Example:**
- Natural Person `A` owns `60%` of `HoldCo B` (`0.60`), and `HoldCo B` owns `50%` of `Vendor C` (`0.50`) -> Indirect path = `0.60 * 0.50 = 0.30` (**30%**).
- Natural Person `A` *also* owns `10%` of `Vendor C` directly (`0.10`).
- **Total Effective Equity**: `30% + 10% = 40.0%` (`>= 25%` -> confirmed UBO!).

![Beneficial Ownership Chains](../assets/beneficial-ownership-chains.svg)

## 2. Beyond Pure Equity: Control, Split Thresholds & Circular Loops
1. **Non-Equity Control**: An individual owning just `5%` of *Class A Super-Voting Shares* or holding sole director appointment rights exercises `UBO` control despite failing a naive `>= 25%` equity formula.
2. **OFAC 50% Aggregation Rule (`09-08`)**: Under US sanctions guidance, if *Sanctioned Entity X* owns `30%` and *Sanctioned Entity Y* owns `25%` of `Target Z` (`30% + 25% = 55% >= 50%`), `Target Z` is treated as blocked by operation of law even though neither individual stake hit 50% alone and `Target Z` isn't named on the SDN list!
3. **Circular Cross-Holdings**: `Co X` holds `70%` of `Co Y`, while `Co Y` holds `30%` of `Co X`. Graph traversal MUST track active recursion path sets (`cycle detection`) so software never enters infinite loops!

## 3. Computing Multi-Hop UBOs Offline (`Local processing`)

```bash
# Local processing: traverse synthetic holding hierarchies and flag cycles + UBO >= 25%
.venv/bin/osint-corp-graph 09-business-and-corporate-intelligence/datasets/synthetic_ownership.json --target "Target Operating Vendor"
```

## 4. Limitations & Common Mistakes
- **Bearer Shares / Nominee Agreements**: Offshore secrecy jurisdictions permitting unrecorded private trust/nominee deeds conceal real UBOs outside open registries—always state explicit *registry visibility gaps* honestly in reports.

## 5. References & Next Steps
- FATF Guidance on Beneficial Ownership (`Rec. 24`): [https://www.fatf-gafi.org/](https://www.fatf-gafi.org/).
- **Next Lesson:** [09-05: Financial Statements and Corporate Filings](09-05-financial-statements-and-corporate-filings.md)
