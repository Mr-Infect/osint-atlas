# Case Study CS-10-04: Ransomware Rebranding and Attribution Uncertainty

**Case ID:** `CS-10-04` | **Status:** Public CTI Research Pattern + Synthetic Correlation | **Related Lessons:** `10-18`, `10-21`, `10-22`

## 1. Background & Intelligence Requirements
Following major disruptions or internal disputes (`10-18`), ransomware collectives routinely splinter into successor brands—inheriting legacy codebases, negotiation templates, or overlapping affiliate lists while attracting opportunistic copycats who deploy leaked payload builders independently.
- **PIR**: Determine whether newly observed extortion group **"VortexVault (Synthetic Group B)"** reflects genuine core rebranding of defunct **"IronCipher (Group A)"** or independent third-party builder reuse.

## 2. Analytical Methodology & Competing Hypotheses (`ACH`)
- **H1 (Direct Core Rebrand)**: Core administrators preserved infrastructure keys (`OpenPGP` signature migration signed by Group A master key) alongside proprietary source evolution and overlapping victim negotiations.
- **H2 (Builder Leak / Copycat / Multi-Homed Affiliate)**: Unrelated actor(s) compiled publicly leaked payload builders (`T1486` behavior overlap) using unrelated extortion wallets, new unlinked PGP keys, and commodity IAB access.

## 3. Findings & Attribution Calibration
Shared compiled binary syntax or overlapping target sectors alone is **insufficient for H1** when builders circulate publicly. Without cryptographic PGP transition continuity (`10-16`) or rare exclusive non-commodity C2 infrastructure overlap (`08-17`), rate attribution **`Low Confidence / Unconfirmed Continuity`** while equipping SOC defenders identically for overlapping ATT&CK TTP detections.
- **References**: CISA `#StopRansomware` Public Group Taxonomy Notes & `SOP-DW-09`.
