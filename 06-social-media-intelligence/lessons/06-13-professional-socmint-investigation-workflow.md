# Lesson 06-13: Professional SOCMINT Investigation Workflow

**Lesson ID:** `06-13` | **Estimated Duration:** 70 minutes | **Prerequisites:** `06-01`–`06-12`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Execute a repeatable **end-to-end SOCMINT pipeline** integrating Collection -> Normalization -> Graph/Temporal/Narrative Triangulation -> Source Verification -> Redacted Reporting.
2. Combine outputs of `osint-graph`, `osint-temporal`, and `osint-narrative` while honoring platform, legal, and epistemic boundaries.
3. Communicate confidence levels, sampling gaps, and alternative benign hypotheses clearly to non-technical decision-makers.

---

## 1. End-to-End SOCMINT Analytical Pipeline

```
[1. Define PIR & Platform Scope]
        |
[2. Collect & Preserve Public JSON/HTML + SHA-256 + Query Window Log]
        |
[3. Canonicalize UTC Timestamps + Deduplicate + Preserve Edge Semantics]
        |
        +--------------------+--------------------+
        |                    |                    |
[4a. Graph Topology]  [4b. Temporal Z-Scores]  [4c. TF-IDF & Narratives]
  (osint-graph)          (osint-temporal)        (osint-narrative)
        |                    |                    |
        +--------------------+--------------------+
                             |
[5. Convergence & Competing Hypotheses Audit (Organic vs CIB / Collision)]
                             |
[6. Origin Chain & Media Verification + Bystander Redaction -> Report]
```

### Non-Negotiable Quality Gates Before Sign-Off
1. **Did I respect edge semantics?** (`repost` vs `reply` critics kept distinct).
2. **Did I normalize timestamps to UTC?** (zero timezone shift illusions).
3. **Did I spot-check qualitative text?** (never trusted raw VADER/TF-IDF numbers without reading actual sample posts for sarcasm or language mismatch!).
4. **Did I evaluate organic synchronization alternatives?** (breaking news, official RSS/broadcast triggers, `"Share this post"` buttons).
5. **Did I protect non-target privacy & disclose sampling gaps?** (bystanders redacted; API coverage limits stated honestly).

---

## 2. Knowledge Check
1. **When presenting SOCMINT findings to executives, which section must always accompany centrality and burst charts?**
   - *Answer*: Explicit disclosures of collection window, API sampling limits, alternative benign explanations evaluated, and analytical confidence bounds.

---

## 3. Key Takeaways & References
- Combine **graph structure**, **UTC time-series anomalies**, and **narrative similarity** rather than trusting any single automated score.
- Verify human origin chains manually and apply strict data minimization before sharing reports.

**References:**
- `M06-REF-09`: Bellingcat Investigations Toolkit
- `M06-REF-10`: Berkeley Protocol on Digital Open Source Investigations

**Next Recommended Step:** [Module 06 Tool Comparison Matrices & Tool Guides](../tools/tool-comparison-matrices.md) and [LAB-06-01](../labs/lab-06-01-social-network-graph-analysis/README.md)
