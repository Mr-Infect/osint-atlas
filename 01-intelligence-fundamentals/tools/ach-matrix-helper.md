# Tool Guide: `ach_scorer.py`

- **Tool Name**: `ach_scorer.py` (`01-intelligence-fundamentals/scripts/ach_scorer.py`)
- **Purpose**: Evaluates Analysis of Competing Hypotheses (ACH) matrices encoded as JSON, ranking hypotheses by **lowest inconsistency penalty** and flagging non-diagnostic evidence rows.
- **License**: MIT (`LICENSE-CODE`)
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows (Python >= 3.10)
- **Internal Working Principles**: Applies refutation-first scoring (`C=0`, `N=0`, `I=1`, `II=2` multiplied by evidence weight). If an evidence row holds the identical rating across all hypotheses, it is flagged `NON-DIAGNOSTIC`.
- **Command Syntax (`Local processing` | `Read-only`)**:
  ```bash
  .venv/bin/python 01-intelligence-fundamentals/scripts/ach_scorer.py <matrix.json> [--json]
  ```
- **Limitations & When NOT to Use**: Numeric weights cannot substitute for domain expertise or missing hypotheses. If the true explanation was omitted from `hypotheses`, ACH will merely pick the least-bad wrong option.
- **Free Alternatives**: Pen-and-paper / Markdown tables, LibreOffice Calc, PARC ACH desktop tool.
- **Associated Labs & Objectives**: `lab-01-01` | `GOSI-OBJ-01`.
- **Last Verified Date**: `2026-12-16`
