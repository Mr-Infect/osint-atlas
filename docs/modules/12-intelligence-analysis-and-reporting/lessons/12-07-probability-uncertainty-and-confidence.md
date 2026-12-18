# Chapter 12-07: Bayesian Reasoning, Classification Metrics, and Uncertainty

- **Alignment**: `GOSI-OBJ-03` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/bayesian-reasoning.svg)



Quantitative probability discipline eliminates **Base-Rate Neglect**. Suppose a dark-web monitoring classifier exhibits `98%` Sensitivity (`TPR = 0.98`) and only `2%` False Positive Rate (`FPR = 0.02`). If real organizational compromise prior base rate is `P(H) = 0.01` (`1%`):

$$P(H \mid E) = \frac{0.98 \times 0.01}{0.98 \times 0.01 + 0.02 \times 0.99} = \frac{0.0098}{0.0098 + 0.0198} \approx 0.331\text{ }(33.1\%)$$

Despite `"98% detection accuracy"`, **two out of every three alerts (`66.9%`) are FALSE POSITIVES**! Compute exact posteriors, confusion matrices (`Precision`, `Recall`, `Specificity`, `F1`), and **Brier calibration scores** ($BS = \frac{1}{N}\sum (p_i - y_i)^2$) cleanly with `.venv/bin/osint-bayes` (`Local processing`). Remember always: never fabricate fake Bayes likelihood ratios from qualitative `Admiralty C3` gossip!

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
