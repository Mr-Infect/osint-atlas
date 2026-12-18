# Portfolio Project: ATLAS Corporate Intelligence Workbench

## 1–5. Scenario, Problem, PIRs & Authorized Scope
Build **ATLAS Corporate Intelligence Workbench** combining statutory records, ratios, ownership graphs, false-positive sanctions clearance, and citation-verified due diligence reports.

## 6–10. Technical Architecture, Implementation, Dataset, Deliverables & Tests
Built directly atop `tools/osint_atlas/specializations/workspaces.py`, `workbench_server.py`, and `skill_passport.py`. Reproducible cleanly from git checkout via `.venv`.

## 11–16. 100-Point Assessment Rubric, Example Solution, Alternatives & Presentation
- Intelligence planning: `10` | Technical methodology: `15` | Tool selection: `10` | Evidence integrity: `10`
- Implementation quality: `15` | Analytical reasoning: `15` | Validation & uncertainty: `10` | Professional reporting: `10` | Reproducibility: `5` (**Total = 100**).
- Performance bands (internal only): `0-49` Insufficient, `50-69` Developing, `70-84` Practitioner, `85-94` Advanced, `95-100` Exceptional.

Verify end-to-end build:
```bash
.venv/bin/python specializations/FININT/portfolio-project/verify.py
```
