# Example Finished Report — CAP-P5-02: Riverwatch Water Authority Assessment

## 1. Executive Summary (BLUF)
- **Verdict**: Uncorroborated December 2026 extortion announcement (`Admiralty D4 / Low-Moderate Confidence`).
- **Key Findings**: Sample metadata (`legacy_fax_pager`, `DOC-2021-04`) matches documented 2021 contractor legacy leaks, while the forged PGP extortion note failed cryptographic verification against the organization's trusted canary key. Simultaneously, genuine external infrastructure indicators (`198[.]51[.]100[.]44`, `c2-mirror[.]test`, `CVE-2024-99999`, `T1486`) warrant urgent edge patching verification.

## 2. Analytical Discipline & Attribution Guardrails
- **Graph Separation**: `osint-dw-actors` correctly separated `VortexVault-Affiliate` from `Unrelated-Commodity-Spammer` by suppressing commodity `T1059` and shared `cdn-edge.test`.
- **Financial Trace Boundaries**: `osint-dw-chain` cut co-spend clustering cleanly at `tx_coinjoin_round` and terminated deterministic tracing upon hitting custodial deposit `VASP_Exch_1` (lawful subpoena boundary).
- **STIX 2.1 Delivery**: Exported validated `TLP:GREEN` STIX bundle to `cap_p5_02_stix.sqlite` (`100%` machine-readable SOC handoff).
