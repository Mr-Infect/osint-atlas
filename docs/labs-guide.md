# Practical Laboratories Guide

OSINT-ATLAS includes **`148` offline-reproducible practical laboratories**, **`7` integrated capstones**, and **`10` specialization portfolio projects**, all running inside `.venv` on `4–8 GB` RAM hardware without paid services.

## Summary by Educational Tier

- **Core Curriculum (`Modules 00–14`) — `88` Labs**: Covers hashing, threat modeling, browser/DNS/WebRTC exposure, search operators, HTTP/APIs/SQLite 100k ETL, entity ambiguity, SOCMINT graphs, EXIF/pHash/NDVI/GEOINT, DNS/RDAP/CT/BGP/X.509/EML, corporate graphs, isolated dark-web Cyber Range, SigMF/802.11, SAT/ACH/Bayes/Graph/Timeline, CAS/Workbench, and report generation.
- **Integrated Capstones (`16-capstone-investigations/`) — `7` Capstones**: `CAP-P3-01`, `CAP-P4-01`, `CAP-P5-01`, `CAP-P5-02`, `CAP-P5-03`, `CAP-P6-01`, and `CAP-P7-01`.
- **Supplementary AI Specialization (`Modules 18–20`) — `20` Labs**: `LAB-AI-01` through `LAB-AI-20` covering ML math, attention, BPE, contradiction traps, RRF RAG, GraphRAG approval gates, 12 typed tools, MCP isolation, 8-agent budgets, injection defense, and `ATLAS-INTEL-BENCH`.
- **Ten Domain Specializations (`specializations/`) — `40` Labs + `10` Portfolios**: Four verified labs + one 100-pt reproducible portfolio project (`verify.py`) per specialization (`CTI`, `DARKINT`, `GEOINT`, `FININT`, `DFIR-OSINT`, `CYBER-INT`, `HR-INT`, `AI-INT`, `INFO-INT`, `TECH-INT`).

## Automated Verification Example

```bash
# Run core unit + lab regression suite
.venv/bin/pytest

# Run any specialization portfolio verifier directly
.venv/bin/python specializations/CTI/portfolio-project/verify.py
```
