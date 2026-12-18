# Chapter 12-04: Cognitive Biases and Analytical Fallacies

- **Alignment**: `GOSI-OBJ-01` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/cognitive-bias-mitigation.svg)



Richards Heuer Jr. demonstrated that intelligence failures rarely trace back to missing documents—they trace back to unchallenged mental models. Analysts must actively counter **17 documented analytical hazards** across structured checklists:

1. **Confirmation Bias**: Seeking supportive indicators while ignoring disconfirming logs -> *Counter with ACH falsification*.
2. **Anchoring Bias**: Over-relying on the first dramatic rumor headline -> *Counter by re-evaluating baseline evidence blind to initial scores*.
3. **Availability Heuristic**: Overweighting vivid recent headline ransomware names -> *Check statistical base rates*.
4. **Recency Bias**: Assuming this month's latest exploit explains a 3-year-old compromise -> *Enforce timeline checks*.
5. **Survivorship Bias**: Studying only publicly shamed ransomware leak portals while ignoring quiet recoveries -> *Document denominator gaps*.
6. **Selection Bias**: Drawing trend conclusions solely from free API endpoints -> *Report sampling skew*.
7. **Attribution Bias (Fundamental Error)**: Attributing malicious intent to accidental CDN routing or shared cloud hosting -> *Apply infrastructure base-rate hygiene*.
8. **Automation Bias**: Blindly trusting automated scoring outputs (`osint-resolve`, black-box ML) -> *Mandate human adjudication gates*.
9. **Authority Bias**: Deferring to loud vendor branding over primary timestamps -> *Grade primary provenance anonymously*.
10. **Groupthink**: Suppressing dissent to finish a crisis brief quickly -> *Assign mandatory Devil's Advocacy*.
11. **Hindsight Bias**: Claiming obvious inevitability only after an incident occurs -> *Archive time-stamped forecasts via Brier scoring*.
12. **Base-Rate Neglect**: Panicking on a `98%` accurate detector over rare `1%` true threat priors -> *Compute exact Bayes theorem (`osint-bayes`)*.
13. **Narrative Fallacy**: Forcing disconnected coincidences into a cohesive plotline -> *Test null/coincidence hypotheses*.
14. **Correlation vs Causation**: Confusing simultaneous Tuesday traffic spikes -> *Check confounding events (`cron`/`Patch Tuesday`)*.
15. **False Equivalence**: Treating one verified forensic SHA-256 log equally alongside three unverified social screenshots -> *Weight by Admiralty provenance*.
16. **Premature Closure**: Stopping investigation at the very first plausible explanation -> *Require Key Assumptions Checks*.
17. **Overconfidence**: Writing `"100% certain"` with partial open telemetry -> *Separate probability from analytical confidence explicitly*.

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
