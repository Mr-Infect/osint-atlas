# Lesson A-01: Artificial Intelligence Fundamentals for OSINT Engineers

**Module**: `18-ai-and-llm-foundations` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-A`)  
**Official Certification Note**: AI model engineering extends OSINT-ATLAS beyond the publicly documented GIAC GOSI objectives and SANS SEC497 baseline. It is not an official GOSI examination requirement.

![AI, ML, Deep Learning & Intelligence Truth Boundary](../assets/ml-vs-dl-vs-llm.svg)

## 1. Fundamental Concepts: Separating Intelligence From Probability

Artificial intelligence systems in open-source intelligence workflows do not verify facts; they compute probability distributions over representations of text, images, graphs, or structured features. When an intelligence analyst mistakes high token probability or high semantic similarity for verified truth, automation amplifies analytical error rather than reducing investigative workload.

At the broadest level, **Artificial Intelligence (AI)** encompasses deterministic rules, heuristic search, symbolic knowledge representation, statistical **Machine Learning (ML)**, neural **Deep Learning (DL)**, and **Generative AI** such as autoregressive Large Language Models (LLMs). Understanding where each layer ends and where analytical proof begins is the foundational requirement of OSINT intelligence engineering.

- **Discriminative Models**: Estimate $P(y \mid x)$—the conditional probability that input $x$ belongs to class $y$ (e.g., classifying whether a scraped page is an official registry notice vs. a marketing blog).
- **Generative Models**: Estimate $P(x)$ or next-token conditional distribution $P(x_t \mid x_{<t})$ to synthesize plausible text, summaries, or structured extractions conditioned on a prompt context.
- **Supervised Learning**: Learns mappings from labeled pairs $(x_i, y_i)$, such as historical threat reports tagged by source category or verified corporate entity match/non-match pairs.
- **Unsupervised Learning**: Discovers clusters, topics, or anomalies in unlabeled corpora (e.g., clustering 50,000 scraped domain WHOIS/RDAP banners by structural similarity).
- **Self-Supervised Learning**: Masks or shifts unlabeled text tokens so a Transformer learns contextual representations from massive corpora without manual human annotation.
- **Reinforcement Learning & Preference Optimization**: Tunes model outputs toward human preference criteria (helpfulness, format adherence, refusal boundaries), which alters response style rather than expanding verified world facts.

## 2. Technical Architecture Inside an Intelligence Pipeline

An AI component never sits alone in a forensic OSINT architecture. Upstream, deterministic collectors (`osint-pipeline`, `evidence_cas.py`) capture raw artifacts, assign SHA-256 hashes, and record source timestamps and acquisition URLs. Downstream, deterministic validators (`phase7_contracts.py`, `report_engine.py`, `ach_engine.py`) enforce citation existence, entity approval gates, and Admiralty grading. The AI model sits strictly in the **middle triage, extraction, retrieval, and drafting stage**.

```
[Raw Artifact + SHA-256 CAS] -> [Deterministic Parser / Rules]
        -> [Supervised Classifier / Embedder / Local LLM]
        -> [JSON Schema + Citation Verifier] -> [Human Analyst Approval]
```

### Generalization, Overfitting, Underfitting, and Distribution Shift

Three core statistical failure modes break OSINT automation in production:

1. **Underfitting**: A model is too constrained (too few features or linear boundaries on nonlinear structure) and fails to capture legitimate signal on training data itself.
2. **Overfitting**: A model memorizes quirks of synthetic or regional training data (such as memorizing a single registrar's template phrasing rather than genuine ownership signals) and collapses on unseen sources.
3. **Distribution Shift**: Real-world open-source environments constantly mutate. A classifier trained on 2022 English ransomware leak blogs suffers sharp recall drops when actors change forum templates, obfuscate domains, or switch to multilingual posts. Continuous evaluation on timestamped holdout splits detects shift before silent degradation corrupts an investigation.

## 3. Professional Intelligence Applications

- **Document Triage**: Prioritizing thousands of scraped regulatory PDFs into `high_priority_filing`, `duplicate_boilerplate`, or `irrelevant`.
- **Threat Report Processing**: Extracting candidate ATT&CK techniques, technical indicators, and timelines into typed JSON structures for analyst review.
- **Entity Resolution Assistance**: Generating similarity scores and human-reviewable candidate pairs without autonomous entity merging.
- **Duplicate Detection & Clustering**: Identifying syndicated or circularly reported articles using dense document embeddings combined with MinHash/exact checksum deduplication.
- **Evidence-Grounded Drafting**: Producing structured section drafts strictly bound to retrieved `EV-*` chunks.

## 4. Manual Investigative Methodology vs. Automated Triage

Before writing any ML classifier or LLM extraction prompt, an investigator establishes a **baseline without AI**:
1. Define exact Priority Intelligence Requirements (PIRs) and inclusion/exclusion rules.
2. Manually inspect a stratified random sample (e.g., 50 documents) to measure base rates, encoding edge cases, and ambiguous boundary cases.
3. Implement deterministic regex/parser rules first (domain syntax, ASN numbers, ISO dates, hash formats).
4. Introduce supervised ML or neural inference only where deterministic parsers leave documented recall gaps.

## 5. Tool Selection Matrix

| Task | Recommended Mechanism | Why Not Use a Generative LLM? |
| --- | --- | --- |
| Exact IOC / Hash / ASN extraction | Regex + RFC validation + parser | Zero latency, 100% deterministic, zero hallucination |
| Bulk topic triage (100k docs) | Logistic / TF-IDF / Encoder classifier | 100x–1000x faster on CPU, calibrated class probabilities |
| Bilingual narrative synthesis | Local 7B–8B Instruct LLM + RAG | Flexible syntactic compression with explicit citations |
| Similarity clustering | Dedicated normalized embedding model | Deterministic cosine geometry inside bounded vector store |

## 6. Commands, Outputs, and Local Processing

All OSINT-ATLAS AI foundations execute reproducibly inside `.venv`:

```bash
# Local processing: Verify Python AI foundations CLI environment
.venv/bin/python -m osint_atlas.ai.foundations_cli attention --causal
```

Expected JSON output (truncated):
```json
{
  "raw_scores": [[1.0, 0.0, 0.8], [0.5, 0.5, 0.7], [0.0, 1.0, 0.6]],
  "attention_weights": [[1.0, 0.0, 0.0], [0.5, 0.5, 0.0], ...]
}
```

Interpret `attention_weights` row by row: under `--causal`, token 0 allocates 100% of its weight to position 0 (`1.0, 0.0, 0.0`) because positions 1 and 2 are masked before softmax.

## 7. Common Mistakes, Limitations, and Troubleshooting

- **Mistake: Treating model confidence as analytical confidence**. A logistic classifier outputting `0.97` probability on out-of-distribution text is merely reporting distance from its learned hyperplane, NOT historical source reliability (Admiralty `A–F`).
- **Mistake: Evaluating on training data**. Always hold out unseen test documents grouped by domain or time window so cross-source generalization is measured honestly.
- **Troubleshooting slow CPU execution**: Check vector dimensions and batch sizes; prefer pure-Python integer hashing or lightweight quantized runtimes for Profile 1 (4–8 GB RAM) environments.

## 8. Evidence Validation, Legal & Ethical Boundaries

Under the **Berkeley Protocol on Digital Open Source Investigations**, analytical transformations must remain reproducible and auditable. Never train classifiers on unlawfully acquired private personal data, leaked credentials, or biometric profiles of non-public individuals. All datasets created for OSINT-ATLAS labs (`datasets/`) use fictional entities, reserved RFC 2606 domains (`example.org`, `*.test`), and RFC 5737 documentation IP blocks (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`).

## 9. Practical Exercises (`LAB-AI-01`)

Proceed to [LAB-AI-01](../labs/lab-ai-01-ml-math-and-classification/README.md) to train an offline binary logistic triage classifier over synthetic OSINT intelligence summaries, inspect training vs. unseen evaluation loss, and analyze false positives caused by distribution shift.

## 10. Authoritative References

1. National Institute of Standards and Technology (NIST). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)* (NIST AI 100-1), Jan 2023. https://doi.org/10.6028/NIST.AI.100-1 (Accessed 2026-12-18).
2. Goodfellow, I., Bengio, Y., & Courville, A. *Deep Learning*. MIT Press, 2016. https://www.deeplearningbook.org/ (Accessed 2026-12-18).
3. OHCHR & UC Berkeley Human Rights Center. *Berkeley Protocol on Digital Open Source Investigations*, UN Publication, 2022. https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source-investigations (Accessed 2026-12-18).
