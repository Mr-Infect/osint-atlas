# Lesson 01-03: Source Evaluation, Admiralty Code, Confidence Levels & Provenance

- **Lesson ID**: `01-03`
- **Estimated Study Duration**: 105 minutes
- **Prerequisites**: [`01-02`](01-02-requirements-collection-planning-and-disciplines.md)

## 1. Measurable Learning Objectives
By the end of this lesson, you will be able to:
1. Distinguish **primary** from **secondary** sources and trace **circular reporting**.
2. Apply the two-axis **Admiralty Code** (`A–F` source reliability and `1–6` information credibility) accurately.
3. Separate **evidence provenance** from **analytic confidence levels** (Low, Moderate, High).

## 2. Introduction
Two different social media accounts repeating the same claim do **not** equal independent corroboration if both copied the same anonymous blog post. Likewise, a highly reliable official registry (`A`) can still publish a self-reported mistake (`3`), while an anonymous unverified account (`F`) might leak an authentic photograph corroborated by satellite imagery (`2`). Evaluating **who provided the source** separately from **how credible the claim is** prevents catastrophic analytical errors.

## 3. Fundamental Concepts (Progressive Levels 1–4)

### Level 1: Beginner Understanding
- **Primary Source**: Original record created directly at the time or by the authoritative entity (e.g., raw DNS response, signed corporate filing, original camera image).
- **Secondary Source**: Commentary, summary, news article, or aggregator reposting what a primary source said.
- **Circular Reporting**: Source B quotes Source A, Source C quotes Source B, and an analyst mistakes C and A for two independent witnesses!

### Level 2: Technical Understanding — The Admiralty Code (Source Reliability + Information Credibility)

| Source Reliability (`A`–`F`) | Meaning | Information Credibility (`1`–`6`) | Meaning |
|---|---|---|---|
| **A — Completely Reliable** | No doubt of authenticity/competence; long history of accuracy | **1 — Confirmed** | Logical, consistent, corroborated by independent sources |
| **B — Usually Reliable** | Minor doubts; history of mostly valid reporting | **2 — Probably True** | Logical, consistent with known facts, limited corroboration |
| **C — Fairly Reliable** | Doubts exist; valid information most of the time | **3 — Possibly True** | Plausible, not contradicted, lacks independent confirmation |
| **D — Not Usually Reliable** | Significant doubts; historically mixed or inaccurate | **4 — Doubtful** | Unlikely or uncorroborated, though not strictly impossible |
| **E — Unreliable** | History of fabrication, deception, or incompetence | **5 — Improbable** | Illogical or contradicted by verified evidence |
| **F — Reliability Cannot Be Judged** | Insufficient track record to assess reliability | **6 — Truth Cannot Be Judged** | No basis exists to evaluate validity |

**Critical Rule**: Never collapse the two axes. An unknown first-time whistleblower posting a photo that matches verifiable weather and landmarks is graded **`F2`** (source reliability unknown, information probably true)—not automatically discarded!

### Level 3: Professional Application — Analytic Confidence Levels (ICD 203)
- **High Confidence**: Judgments rest on high-quality, corroborated primary sources and little ambiguity—though *never* 100% certainty.
- **Moderate Confidence**: Credible information supports the judgment, but gaps or alternative interpretations remain.
- **Low Confidence**: Information is fragmented, uncorroborated (`C3`/`F3`), or faces credible alternative hypotheses; requires explicit caveat and collection follow-up.

### Level 4: Advanced Analysis and Engineering — Evidence Provenance
Provenance tracks the **full chain from origin to report**: original URL/capture time → raw SHA-256 → whether intermediary aggregators transformed fields (e.g., WHOIS parsers stripping registrant remarks or social platforms stripping EXIF metadata).

## 4. Technical Architecture Diagram

```mermaid
flowchart LR
    P["Primary Source (Authoritative Registry / Raw Capture)"] -->|"Direct Quote"| S1["Secondary Blog 1"]
    P -->|"Direct Quote"| S2["Secondary Aggregator 2"]
    S1 -->|"Re-quoted"| S3["Forum Post 3"]
    S2 -.->|"Illusion of Independent Corroboration!"| X["Circular Reporting Trap"]
    S3 -.-> X
```
*Caption: Circular Reporting Detection — Tracing Secondary Sources Back to One Primary Origin (original diagram).*

## 5. Realistic Example
1. An official national court docket PDF shows Company X was fined in 2025 (**`A1`** — authoritative primary source, confirmed).
2. A newly created anonymous social account posts a screenshot claiming Company X filed for bankruptcy, but official court and corporate registries show active status and no filing (**`F5`** — unknown source, contradicted/improbable).
3. A reputable trade journal reports merger talks citing unnamed executives (**`B3`** — usually reliable outlet, possibly true pending primary regulatory filing).

## 6. Common Mistakes & Troubleshooting
- **Assuming `A` automatically means `1`**: Even reputable news agencies (`B`) or registries (`A`) occasionally publish typos or outdated self-reported addresses (`B4` / `A3`). Grade each claim separately!
- **Equating high confidence with "100% proof"**: Intelligence deals in probability under incomplete information; always disclose intelligence gaps.

## 7. Knowledge-Check Questions
1. What does an Admiralty rating of `F2` signify?
2. Why does quoting three news blogs that all cite the same single tweet fail to establish independent corroboration?
3. What distinguishes **confidence level** from **source reliability**?

## 8. Examination-Relevant Concepts (GOSI)
- `GOSI-OBJ-01`: Fact-based validation, source grading, and avoiding uncorroborated single-source attribution.

## 9. Key Takeaways
- Separate **who said it** (`A–F`) from **how well corroborated the claim is** (`1–6`).
- Always trace secondary aggregators back to primary records to defeat circular reporting.

## 10. References
1. **Joint Publication 2-0: Joint Intelligence** — US DoD. URL: <https://irp.fas.org/doddir/dod/jp2_0.pdf> (Accessed: 2026-12-16). Topic: Admiralty Source Reliability & Information Credibility Matrix. License: US Government public domain.
2. **ICD 203: Analytic Standards** — ODNI. URL: <https://www.dni.gov/files/documents/ICD/ICD_203_Analytic_Standards.pdf> (Accessed: 2026-12-16). Topic: Confidence levels and sourcing transparency. License: US Government public domain.

## 11. Next Recommended Lesson
[`01-04`: Cognitive Biases, Fact vs. Inference, ACH & Intelligence Dissemination](01-04-cognitive-biases-ach-and-analytic-tradecraft.md)
