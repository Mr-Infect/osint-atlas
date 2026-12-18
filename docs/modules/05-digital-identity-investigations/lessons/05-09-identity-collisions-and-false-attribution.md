# Lesson 05-09: Identity Collisions and False Attribution

**Lesson ID:** `05-09` | **Estimated Duration:** 75 minutes | **Prerequisites:** `05-06`, `05-08`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Categorize the five primary mechanisms producing **identity collisions** (name homonymy, handle reuse, recycled resources, shared infrastructure/role accounts, and algorithmic over-merging).
2. Calculate collision likelihood intuitions using **prior base rates** (the Base-Rate Fallacy).
3. Detect **contradictory temporal, geographic, and technical signals** that veto automated similarity scores.
4. Document **negative linkage findings** rigorously so false attribution never propagates downstream.

---

## 1. Anatomy of an Identity Collision
An **identity collision** occurs when two genuinely separate people, organizations, or automated accounts happen to share one or more observable strings. Collisions are *statistically guaranteed* at internet scale:

| Collision Mechanism | Synthetic Illustration | Why Analysts Miss It |
|---|---|---|
| **Name Homonymy** | Two `David Chen` software engineers both based in Vancouver | Anchoring on the matching city + job sector while ignoring incompatible employers/degrees |
| **Handle Reuse Across Namespaces** | `red_kestrel` on a gaming board (created 2014) vs `red_kestrel` on a civic forum (created 2023) | Running a single handle-search tool and assuming every green square belongs to one human |
| **Recycled Numbers & Domains** | Expired domain `civic-audit-old.example` re-registered by an unrelated marketing firm | Using stale archive snapshots alongside live WHOIS/RDAP records without checking gap dates |
| **Shared Team / Family Infrastructure** | Spouse or coworker sharing a residential Wi-Fi endpoint or corporate `press@` email | Treating a shared organization/role attribute as an individual signature |
| **Transitive Graph Collapse** | Record A (`alex`, same org) -> Record B (`alex_m`, no org) -> Record C (`alex_m`, different city/birthday) | Blindly computing connected components over pairwise matches (`A~B`, `B~C` merges `A=C`) |

---

## 2. The Base-Rate Fallacy in Identity Attribution
Consider a fictional country of 10 million internet users where 2,500 people share the name `Morgan Ellis` and have roughly 1-in-500 chance of also listing `"Systems Architect"` in their profile bio. Even if a match looks "rare" intuitively (`1/500`), across 2,500 homonyms you expect $2,500 \times (1/500) = 5$ completely innocent people sharing *both* the exact name and exact role! Without a unique technical selector (verified corporate domain email, PGP key, bidirectional URL), **matching low-entropy attributes across large search spaces guarantees false attribution**.

---

## 3. Contradiction-First Veto Protocol
Whenever your resolution engine scores two candidate profiles high on handle/name similarity, actively search for **hard contradiction signals** before accepting any link:
1. **Incompatible Chronology**: Account A earned a university degree in 2024 while Account B published senior engineering architecture posts in 2012.
2. **Incompatible Verified Employers / Domains**: Record A verifies `@northwind-civic.example`, while Record B actively commits code under a verified non-overlapping competitor domain `@bluejay-harbor.example` during the exact same quarter (excluding explicitly documented dual affiliations).
3. **Linguistic / Script Divergence**: Sudden unrelated primary language switches inconsistent with an individual's background (check for stolen/repurposed handles vs true bilingualism!).
4. **Mutual Non-Overlap of Cryptographic Material**: Two public developer profiles sharing a name and handle publish completely distinct SSH/PGP keys simultaneously.

---

## 4. Analytical Documentation of Collisions
Never quietly delete colliding profiles from your notebook—an external reviewer or future investigator will just rediscover them and waste time (or make the mistake you avoided). Record a clean **Exclusion Table**:

| Candidate Record | Shared Token | Veto / Disproving Evidence | Status |
|---|---|---|---|
| `REC-042` (`m_ellis_sec` on Radio Forum) | Name + Handle stem | Created 2018-09 in UK radio hobbyist cluster; no link to `northwind-civic.example`; distinct non-overlapping timezone activity | **Excluded (Innocent Collision)** |

---

## 5. Knowledge Check
1. **Why is transitive closure (`A=B` and `B=C` => `A=C`) hazardous in automated entity resolution?**
   - *Answer*: Bridges with weak overlap (`B`) can connect two records (`A` and `C`) that directly contradict each other on hard attributes like date of birth or verified employer domain.
2. **Why should excluded collision accounts remain documented in your case notes?**
   - *Answer*: Documenting the exclusion reason and falsifying evidence creates an audit trail preventing later analysts or automated tools from re-introducing the false link.

---

## 6. Key Takeaways & References
- Collisions are the statistical norm across common names, short handles, and recycled numbers.
- Enforce **contradiction-first veto rules** (chronology, verified domain divergence, distinct crypto keys).
- Preserve exclusion tables in analytical workbooks.

**References:**
- `M05-REF-12`: Fellegi-Sunter Record Linkage Theory (conflict penalties & clerical adjudication)
- `M05-REF-13`: Berkeley Protocol Ch. 6 (Verification & Corroboration)

**Next Recommended Lesson:** [05-10: Account Authenticity and Fraud Indicators](05-10-account-authenticity-and-fraud-indicators.md)
