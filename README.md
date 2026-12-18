# OSINT-ATLAS

**Advanced Training, Learning, and Analysis System for Open-Source Intelligence**

OSINT-ATLAS is an independent, free, open-source OSINT education repository built for students, researchers, journalists, and cybersecurity practitioners who want rigorous, practical training without commercial paywalls.

> **Independence Disclaimer**: OSINT-ATLAS is an independent community project. It is **not** affiliated with, sponsored by, or endorsed by the SANS Institute or GIAC. References to SANS SEC497 and GIAC GOSI are solely for descriptive curriculum and certification-objective alignment using publicly available information.

## Core Principles

- **Free & Self-Paced**: Zero paid courses, zero mandatory commercial API subscriptions, reproducible on 4–8 GB RAM laptops.
- **Hands-On & Offline-Reproducible**: Every laboratory ships with local fixtures, synthetic datasets, verification checks, and explicit cleanup steps.
- **Methodology-First**: Teaches analytical thinking, structured analytic techniques, source grading, and evidence provenance before automation.
- **Ethical & Lawful**: Uses synthetic identities, fictional corporations, RFC 2606 reserved domains, and RFC 5737 documentation IP ranges.

## Quick Start

```bash
# 1. Create virtual environment and install package + dev tools
python3 -m venv .venv
.venv/bin/pip install -e ".[dev,docs]"

# 2. Run automated verification suite
.venv/bin/pytest

# 3. Run the local OSINT-ATLAS CLI tools
.venv/bin/osint-atlas --help

# 4. Run the local certification assessment engine
.venv/bin/osint-exam --help

# 5. Build the static documentation website
.venv/bin/mkdocs build --strict
```

## Project Map

- [`BUILD_PLAN.md`](BUILD_PLAN.md) — Phased implementation roadmap (Phases 1–10).
- [`PROGRESS.md`](PROGRESS.md) — Verified build state, completed deliverables, test results, and next task.
- [`CURRICULUM_MAP.md`](CURRICULUM_MAP.md) & [`curriculum-map.json`](curriculum-map.json) — Objective-level alignment against public GOSI objectives and SEC497 syllabus topics.
- [`SOURCES.md`](SOURCES.md) — Verified authoritative references with access dates and licenses.
- [`ETHICS.md`](ETHICS.md) — Ethical investigation boundaries, synthetic-data policy, and responsible disclosure.
- [`00-course-orientation/`](00-course-orientation/README.md) — Orientation, environment setup, and foundational skills.
- [`01-intelligence-fundamentals/`](01-intelligence-fundamentals/README.md) — Intelligence lifecycle, source grading, cognitive biases, and structured analysis.

## Licenses

- **Educational Content & Documentation**: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0) — see [`LICENSE-CONTENT`](LICENSE-CONTENT).
- **Software & Scripts**: MIT License — see [`LICENSE-CODE`](LICENSE-CODE).
