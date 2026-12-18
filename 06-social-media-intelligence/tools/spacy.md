# Tool Guide: spaCy

- **Official Documentation:** https://spacy.io/
- **License:** MIT License | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-07`, `06-08`), Module 14 (`NER` & AI pipelines)

## 1. Purpose & Architecture
spaCy is a fast Cython-backed industrial NLP framework providing tokenization, POS tagging, dependency parsing, morphological **lemmatization**, and **Named Entity Recognition (NER)** (`ORG`, `PERSON`, `GPE`, `DATE`) via downloadable language models (`en_core_web_sm`).

## 2. Analytical Limitations on Social Media Text
- **Noisy Microblog Accuracy Drop**: Standard models trained on formal newswire (`OntoNotes`) miss uncapitalized handles, hashtag compounds (`#NorthwindStrike`), and sarcastic emojis—expect significant recall/precision gaps vs formal press releases unless domain-fine-tuned.
- **CPU/RAM Tip**: Disable unused pipeline components (`nlp(text, disable=["parser", "tagger"])` when running pure NER) to double throughput cleanly on 4–8 GB laptops.
- **When NOT to use**: Simple keyword frequency or TF-IDF template clustering doesn't require loading 500 MB neural pipelines—use `osint-narrative` or `scikit-learn`.
