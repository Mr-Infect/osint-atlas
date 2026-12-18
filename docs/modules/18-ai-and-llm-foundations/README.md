# Module 18: Artificial Intelligence and LLM Foundations

**Specialization Track**: Phase 7 — Artificial Intelligence, Agentic OSINT, RAG & AI Engineering  
**Classification**: Advanced Supplementary Specialization (`SUPP-AI-A`) — *Not an official GIAC GOSI or SANS SEC497 requirement.*

## Module Overview

Module 18 establishes the mathematical, algorithmic, architectural, and operational foundations required to build, deploy, and evaluate AI-assisted Open-Source Intelligence (OSINT) systems without treating language models as opaque black boxes. Every concept—from dot products and logistic regression to Byte-Pair Encoding, scaled dot-product attention, quantization memory budgets, and schema-enforced prompting—is paired with pure-Python executable code in `tools/osint_atlas/ai/` so students on 4–8 GB RAM laptops can verify every intermediate calculation offline.

## Module Structure

- Core guidance: [LEARNING_OBJECTIVES.md](LEARNING_OBJECTIVES.md), [PREREQUISITES.md](PREREQUISITES.md), [STUDY_GUIDE.md](STUDY_GUIDE.md), [GLOSSARY.md](GLOSSARY.md), [MODULE_REVIEW.md](MODULE_REVIEW.md)
- Lessons (`lessons/`): 10 engineering chapters (`A-01` through `A-10`)
- Methodologies (`methodologies/`): Hardware Deployment Profiles (Profiles 1–5), Model Selection Decision Tree, Evidence-Grounded Prompting
- Prompt Templates (`templates/`): 10 reusable intelligence extraction & analysis templates
- Tool Guides (`tools/`): Ollama, llama.cpp, Hugging Face Transformers, PyTorch & Safetensors, LM Studio & vLLM
- Diagrams (`assets/`): 8 architectural & mathematical SVGs
- Practical Laboratories (`labs/`): `LAB-AI-01` through `LAB-AI-04`
- Assessment Bank (`assessments/module-18-questions.json`): 50 original engineering questions (`AI-A-Q001`–`AI-A-Q050`)

## Quick CLI Verification

All core examples work offline using `.venv`:

```bash
# Local processing: Inspect BPE subword tokenization
.venv/bin/python -m osint_atlas.ai.foundations_cli tokenize \
  --corpus "osint evidence manifest evidence validation" \
  --text "evidence validation"

# Local processing: Inspect scaled dot-product attention weights
.venv/bin/python -m osint_atlas.ai.foundations_cli attention --causal
```
