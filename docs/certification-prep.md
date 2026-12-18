# Certification Preparation Guide

OSINT-ATLAS includes an offline CLI assessment engine (`osint-exam`) containing **`1,206` verified original multiple-choice items**, cleanly partitioned so students preparing for GOSI objectives do not accidentally mix in advanced supplementary tracks.

## Question Bank Separation (`osint-exam`)

- **Core GOSI Objective Practice (`756` Questions)**: Mapped across `GOSI-OBJ-01` (`96`), `GOSI-OBJ-02` (`111`), `GOSI-OBJ-03` (`244`), `GOSI-OBJ-04` (`60`), `GOSI-OBJ-05` (`178`), and `GOSI-OBJ-06` (`67`).
- **Supplementary AI Specialization (`150` Questions)**: `SUPP-AI-A` (`50`), `SUPP-AI-B` (`60`), `SUPP-AI-C` (`40`).
- **Ten Domain Specializations (`300` Questions)**: `30` questions per track (`SPEC-CTI`, `SPEC-DARKINT`, `SPEC-GEOINT`, `SPEC-FININT`, `SPEC-DFIR-OSINT`, `SPEC-CYBER-INT`, `SPEC-HR-INT`, `SPEC-AI-INT`, `SPEC-INFO-INT`, `SPEC-TECH-INT`).

> **Independence Notice**: These banks are 100% original educational items; they do not reproduce proprietary exam questions and do not guarantee certification exam performance.

## Running Timed Practice Quizzes Locally

```bash
# View full breakdown across all 1,206 validated items
.venv/bin/osint-exam --list-stats

# Run a 75-question, 120-minute GOSI-scoped practice drill (excludes SUPP-AI and SPEC tracks)
.venv/bin/osint-exam --gosi-only --count 75 --time-limit 120 --export lab-work/gosi-drill.json --format json

# Practice a specific Domain Specialization
.venv/bin/osint-exam --module SPEC-CTI --count 30
```
