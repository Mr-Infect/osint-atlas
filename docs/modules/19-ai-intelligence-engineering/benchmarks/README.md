# ATLAS-INTEL-BENCH (300 Original Evaluation Tasks)

Stored separately from `assessments/` so certification practice quiz banks remain strictly clean.

- **Total Tasks**: `300` (`150` dev split + `150` held-out test split)
- **Categories**: Retrieval (50), Extraction (50), Citation Verification (40), Contradiction Detection (40), Timeline Reconstruction (30), Relationship Extraction (30), Selective Abstention (30), Prompt Injection Robustness (30)

Run deterministically on CPU:
```bash
.venv/bin/python -m osint_atlas.ai.evaluation.bench --split all
```
