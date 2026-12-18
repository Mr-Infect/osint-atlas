# Chapter 12-11: Indications & Warning (I&W) and Defensive Risk Assessment

- **Alignment**: `GOSI-OBJ-06` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/bayesian-reasoning.svg)



Effective defensive intelligence distinguishes three escalating signal tiers:
1. **Observation / Baseline Anomaly**: Single unusual event or newly registered lookalike domain (`C3`, track passively).
2. **Warning Indicator (`Signpost`)**: Leading multi-source cluster crossing explicit pre-agreed escalation thresholds (`e.g., lookalike domain acquires TLS certificate + spoofed login HTML + CISA KEV unpatched edge perimeter`).
3. **Confirmed Incident**: Telemetry-corroborated unauthorized activity (`A1`, active IR containment & legal counsel engagement).

Risk matrices map Likelihood (`rare`..`almost certain`) against Business Impact (`minimal`..`severe`) to prioritize defensive patching and acceptance strictly on defensive resilience—never offensive targeting or combat decision support.

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
