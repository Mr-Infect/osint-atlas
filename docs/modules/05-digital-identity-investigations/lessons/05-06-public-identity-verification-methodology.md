# Lesson 05-06: Public Identity Verification Methodology

**Lesson ID:** `05-06` | **Estimated Duration:** 80 minutes | **Prerequisites:** `05-01`–`05-05`, `01-06` (ACH)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Execute a repeatable **5-stage identity verification workflow** grounded in Priority Intelligence Requirements (PIRs).
2. Apply **Analysis of Competing Hypotheses (ACH)** to compare Same-Entity ($H_1$), Innocent Collision ($H_0$), and Adversarial Impersonation ($H_2$).
3. Construct an **Independent Corroboration Graph** avoiding circular self-references and secondary aggregator amplification.
4. Determine when to halt an investigation as **Inconclusive / Intelligence Gap** rather than forcing a low-confidence guess.

---

## 1. The Verification Problem: Truth Claims vs. Public Presence
Suppose a compliance team asks: *"Did `morgan.ellis@harbor-freight.example` submit the verified vendor tender, or is `morgan_ellis_consulting` on a public forum an impersonator?"* Verification is NOT the same as discovery:
- **Discovery** maximizes *recall* (finding all possible candidate pages).
- **Verification** maximizes *precision* and *explanatory rigor* (eliminating false leads, impersonators, and stale noise).

---

## 2. Five-Stage Verification Workflow

```
[Stage 1: Freeze & Hash] -> [Stage 2: Axis Inventory] -> [Stage 3: Independence Audit]
                                                                    |
[Stage 5: Calibrated Call] <- [Stage 4: ACH Falsification Matrix] <-+
```

1. **Freeze Initial Claim**: Capture exact verbatim strings, raw `.eml`/JSON/HTML artifacts, UTC timestamps, and `SHA-256` hashes before querying elsewhere.
2. **Partition Evidence by Orthogonal Axis**: Group clues into **Institutional** (company registry/roster), **Technical** (DNS, SPF/DKIM, PGP/SSH keys, code commits), and **Behavioral/Temporal** (creation age, activity horizon, topic consistency). Three copies of the *same* data-broker snippet represent **one** weak source, not three independent ones.
3. **Audit Source Independence**: Reject circular corroboration (Blog B quoting Press Release A, or Aggregator C scraping Profile X). Trace every datum back to its primary publisher.
4. **Build a Competing Hypotheses Matrix (ACH)**:
   Test evidence by how strongly it *falsifies* rather than confirms:

| Evidence Item | $H_1$: Legitimate Staff (`Morgan Ellis`) | $H_0$: Independent Collision | $H_2$: Adversarial Impersonation |
|---|---|---|---|
| Listed on verified `harbor-freight.example/staff` | **Consistent** | **Inconsistent** (if email/photo match) | **Consistent** (attacker copies real staff name!) |
| Public PGP key published in `/.well-known/pgpkey.txt` signs profile | **Consistent** | **Strongly Inconsistent** | **Strongly Inconsistent** (cannot forge without key) |
| Forum account registered 48 hours before tender; uses generic `@tempmail.example` | **Inconsistent** | **Consistent** | **Strongly Consistent** |
| Domain RDAP registered 3 days ago with Cyrillic `o` homoglyph | **Strongly Inconsistent** | **Inconsistent** | **Diagnostic Proof of $H_2$** |

5. **Render a Calibrated Analytical Call**: Report explicitly whether evidence establishes **High Confidence Same Entity**, **High Confidence Impersonation**, **Probable Collision**, or **Unresolved Gap**.

---

## 3. Manual Investigation Before Automation
Before writing Python matchers or launching Maltego transforms, conduct **at least 10 minutes of manual inspection** on 3–5 representative records:
- Notice hidden domain variations (`-support.example` vs `.example`).
- Read raw timestamps (`2026-12-15` registration vs 10-year claimed consultancy).
- Check whether copy-pasted biographies contain formatting artifacts, dead relative links, or mismatched pronouns/locations.
Manual baseline inspection prevents encoding naive assumptions ("always merge identical full names") into batch scripts affecting 100,000 rows!

---

## 4. Knowing When to Stop (Negative Closure)
An investigation succeeds *just as much* when it establishes `"No verifiable link exists in open sources; do not merge"` as when it finds a cryptographic signature. Never pressure yourself—or allow a stakeholder—to invent certainty across an intelligence gap.

---

## 5. Knowledge Check
1. **Why is "listed on verified `company.example/team`" consistent with BOTH $H_1$ (legitimate person) AND $H_2$ (impersonator)?**
   - *Answer*: Impersonators deliberately select real employees from public company directories so casual checks see a "real name". Therefore a directory match fails to falsify $H_2$; you need account-side cryptographic or bidirectional proof.
2. **If three data-broker websites list identical phone numbers for a name, do you have three independent confirmations?**
   - *Answer*: No—commercial brokers routinely ingest and cross-propagate identical upstream public/marketing feeds (circular reporting). Count them as one unverified secondary cluster until validated independently.

---

## 6. Key Takeaways & References
- Separate high-recall discovery from high-precision verification.
- Evaluate evidence by its power to **falsify** $H_0$ and $H_2$ via ACH.
- Treat secondary aggregators as non-independent single claims unless primary provenance is proven.

**References:**
- `M05-REF-13`: Berkeley Protocol Ch. 5–6 (Evaluation & Verification)

**Next Recommended Lesson:** [05-07: Entity Resolution and Record Linkage](05-07-entity-resolution-and-record-linkage.md)
