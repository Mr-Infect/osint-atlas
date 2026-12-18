# Lesson 01-02: Intelligence Requirements, PIRs, Collection Planning & Intelligence Disciplines

- **Lesson ID**: `01-02`
- **Estimated Study Duration**: 90 minutes
- **Prerequisites**: [`01-01`](01-01-data-information-intelligence-and-lifecycle.md)

## 1. Measurable Learning Objectives
By the end of this lesson, you will be able to:
1. Write crisp **Intelligence Requirements (IRs)** and **Priority Intelligence Requirements (PIRs)**.
2. Build a **Collection Plan** mapping each requirement to specific observables, sources, tools, and OPSEC constraints.
3. Differentiate **OSINT** from **HUMINT**, **SIGINT**, and **GEOINT**—and recognize where disciplines overlap cleanly.

## 2. Introduction
"Investigate Company X" is not an intelligence requirement; it is an unbounded wish. Without clear requirements and a collection plan, investigators collect easy-to-find trivia rather than decision-critical evidence.

## 3. Fundamental Concepts (Progressive Levels 1–4)

### Level 1: Beginner Understanding
- **Intelligence Requirement (IR)**: Any question an analyst needs answered.
- **Priority Intelligence Requirement (PIR)**: The subset of critical questions a decision-maker *must* answer on time to make a concrete decision (e.g., *"Are any external domains impersonating our login portal ahead of Monday's merger announcement?"*).

### Level 2: Technical Understanding — Intelligence Disciplines ("INTs")
| Discipline | Primary Source | Lawful Public OSINT Overlap? | Examples |
|---|---|---|---|
| **OSINT** | Publicly available sources | Core discipline | Public registries, CT logs, social posts, news, open satellite imagery |
| **HUMINT** | Interpersonal human contact / interviews | Distinct (active elicitation/sources ≠ passive OSINT) | Interviews, undercover operations, source debriefs |
| **SIGINT** | Intercepted electronic/RF signals | Only unencrypted public broadcasts / authorized RF labs | Intercepting private cellular/encrypted traffic is **NOT** OSINT |
| **GEOINT** | Imagery & geospatial reference data | Commercial/public satellite & terrain data (open GEOINT) | OpenStreetMap, public Sentinel-2 imagery, chronolocation |

### Level 3: Professional Application — Collection Planning Matrix
A Collection Plan links every PIR to **Indicators (Observables)**, **Authoritative Sources**, **Collection Method**, **OPSEC Posture**, and **Fallback Source**:

| PIR | Observable | Primary Source | Method & OPSEC | Fallback |
|---|---|---|---|---|
| Does Vendor A operate `vendor-pay.example`? | Domain registrant org, NS, TLS SANs, corporate filing | RDAP + CT logs + Official Corp Registry | Passive API via research VM | Historical archive / DNS |

### Level 4: Advanced Analysis and Engineering
Strong collection plans balance **collection sensitivity** against **source authority**. Rather than querying a target web server directly (which logs your IP and user agent), check passive third-party registries (CT logs, passive DNS, official corporate filings) first.

## 4. Technical Architecture Diagram

```mermaid
flowchart TD
    DM["Decision-Maker Problem"] --> PIR["Priority Intelligence Requirement (PIR)"]
    PIR --> IND["Specific Observables / Indicators"]
    IND --> CP["Collection Plan Matrix"]
    CP --> S1["Authoritative Registry (Primary)"]
    CP --> S2["Passive Technical Mirror (CT / DNS)"]
    CP --> S3["Corroborating Open GEOINT / Media"]
```
*Caption: Requirement-Driven Collection Planning Hierarchy (original diagram).*

## 5. Realistic Example
During a vendor onboarding review, an executive asks: *"Is Apex Freight (fictional) sanctioned or newly incorporated?"*
- **Bad plan**: Search social media bios for "Apex Freight".
- **Good collection plan**: PIR-1 ("Verify legal incorporation date and officers") → Official national corporate registry. PIR-2 ("Check sanctions exposure") → Official OFAC/EU/UN sanctions consolidated lists. Both are authoritative primary sources; social media is secondary corroboration at best.

## 6. Common Mistakes & Troubleshooting
- **Confusing technical difficulty with authority**: Running complex scrapers against unofficial mirror blogs when a primary government registry PDF exists wastes time and reduces reliability.
- **Treating private interception as "technical OSINT"**: Capturing private communications without authorization is illegal wiretapping/SIGINT, never OSINT.

## 7. Knowledge-Check Questions
1. Why is *"Monitor our brand"* a poor PIR compared to *"Identify newly registered domains containing `harborlight` within the last 30 days"*?
2. When does geospatial imagery analysis qualify as OSINT?
3. Why should passive registries appear before direct server fetches in a Collection Plan?

## 8. Examination-Relevant Concepts (GOSI)
- `GOSI-OBJ-01`: Scoping fact-based investigations using requirements and collection plans before execution.

## 9. Key Takeaways
- Clear PIRs prevent collection sprawl and anchor reporting to decisions.
- Choose authoritative primary sources in your collection plan before convenient aggregators.

## 10. References
1. **Joint Publication 2-0: Joint Intelligence** — US Department of Defense. URL: <https://irp.fas.org/doddir/dod/jp2_0.pdf> (Accessed: 2026-12-16). Topic: PIRs, collection planning, intelligence disciplines. License: US Government public domain.

## 11. Next Recommended Lesson
[`01-03`: Source Evaluation, Admiralty Code, Confidence Levels & Provenance](01-03-source-evaluation-admiralty-code-and-confidence.md)
