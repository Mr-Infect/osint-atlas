# Lesson A-04: Natural Language Processing for OSINT Pipelines

**Module**: `18-ai-and-llm-foundations` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-A`)

## 1. The NLP Pipeline Before Neural Synthesis

Open-source intelligence texts arrive with dirty OCR artifacts, mixed UTF-8/Windows-1252 encodings, HTML boilerplate, non-Latin scripts, defanged URLs (`hxxps://`), and ambiguous dates (`04/05/2026`). Dumping raw scraped text straight into an LLM invites token waste and subtle misattribution. Robust NLP pipelines structure text through deterministic preprocessing before invoking statistical or neural extractors.

### Essential Preprocessing Stages

1. **Unicode Normalization (NFC / NFKC)**: Eliminates visually identical homoglyphs and decomposed accent combinations so `"Ångström"` or full-width characters (`ｈｔｔｐ`) normalize deterministically before indexing or entity matching.
2. **Encoding Repair & Control-Character Stripping**: Reject or normalize zero-width joiners and bidirectional override characters (`U+202E`) frequently abused in misleading filenames or spoofed indicators.
3. **Sentence Segmentation & Boundary Preservation**: Respect paragraph breaks, tables, and headings rather than splitting mid-IP address (`192.0.2.` | `10`).
4. **Stemming vs. Lemmatization**: Stemming strips suffixes crudely (`"investigating" -> "investig"`), while lemmatization uses morphological dictionaries (`"corporations" -> "corporation"`). In exact technical OSINT search (domains, legal names, CVE IDs), overly aggressive stemming harms precision—always keep unstemmed identifiers alongside normalized FTS5 text!

## 2. Core Analytical NLP Tasks

| Task | Rule / Statistical Approach | Transformer / LLM Approach | OSINT Failure Mode |
| --- | --- | --- | --- |
| **Named Entity Recognition (NER)** | Gazeteers + Regex (`RFC`, `LEI`, `SHA-256`) | BIO-tagged encoder or Schema-constrained LLM | Mistaking common nouns or fictional codenames for real firms |
| **Part-of-Speech & Dependency Parsing** | Rules / HMM / Treebank parsers | Pretrained dependency parsers | Confusing who sanctioned whom in passive-voice legal prose |
| **Topic Modeling & Classification** | TF-IDF + Logistic / LDA | Embedding clustering / Fine-tuned encoder | Correlating boilerplate disclaimers across unrelated sites |
| **Relation Extraction** | Dependency subject-verb-object patterns | Candidate triple extraction (`(S, P, O)`) | Hallucinating ownership links without explicit legal evidence |
| **Multilingual Translation & Cross-Lingual IR** | Bilingual glossaries | Multilingual encoders / Instruct LLMs | Translating technical corporate registry terms inaccurately |

## 3. Comparing Rules vs. Statistical NLP vs. LLMs

Never deploy a multi-billion-parameter model where a 10-line parser is strictly superior:
- **Use deterministic patterns** (`osint_atlas/structured_extractor.py`, `dw_ioc_extractor.py`) for structured hashes, IPv4/IPv6 documentation blocks, ASNs, CVEs, email syntax, and ISO timestamps.
- **Use statistical/embedding models** (`osint_atlas/ai/embeddings/`) for topical similarity ranking, deduplication, and lightweight binary triage.
- **Use decoder LLMs** sparingly when relationships span multi-sentence natural prose ("Despite resigning as secretary in 2023, X retained voting control via Holding B"), always retaining verbatim `source_span` anchors back to `EV-*`.

## 4. Multilingual Pitfalls & Uncertainty in Intelligence

Automated translation introduces subtle distortion risks:
- Honorifics, corporate suffix distinctions (`GmbH`, `S.A.R.L.`, `Oy`, `Pte Ltd`), and legal verbs ("registered agent" vs. "beneficial owner") often collapse ambiguously into generic English phrases.
- Always store the **original untranslated source snippet** alongside any machine-translated gloss in your evidence record, and mark translated extractions as unverified until reviewed against the original script.

## 5. Practical Verification Command (`Local processing`)

Inspect deterministic UTF-8 text extraction and regex/JSON normalization using existing OSINT-ATLAS Phase 3 tooling alongside Phase 7 AI extraction:

```bash
# Local processing: Verify OSINT-ATLAS timestamp normalization on ambiguous strings
.venv/bin/osint-time normalize "2026-04-05T14:30:00+02:00"
```

Expected output reports normalized UTC timestamp `2026-04-05T12:30:00Z` without relying on probabilistic LLM guesses.

## 6. Authoritative References

1. Jurafsky, D., & Martin, J. H. *Speech and Language Processing* (3rd ed. draft). Stanford University. https://web.stanford.edu/~jurafsky/slp3/ (Accessed 2026-12-18).
2. Unicode Consortium. *Unicode Standard Annex #15: Unicode Normalization Forms*. https://unicode.org/reports/tr15/ (Accessed 2026-12-18).
