# Tool Guide: NLTK (Natural Language Toolkit)

- **Official Documentation:** https://www.nltk.org/
- **License:** Apache License 2.0 | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-07`, `06-08`)

## 1. Purpose & Investigative Applications
NLTK provides classic transparent linguistic building blocks: `RegexpTokenizer` / `TweetTokenizer` (keeps `@mentions`, `#hashtags`, and repeated punctuation intact!), `ngrams()`, Porter/Snowball stemmers, and WordNet lemmatization—ideal for understanding exact tokenization rules step by step.

## 2. Offline Limitations & Watchouts
- NLTK separates code from external corpora (`nltk.download('stopwords')`); in air-gapped labs, never depend on surprise runtime internet corpus fetches—bundle explicit frozen stopword sets (`osint-narrative`).
- Standard `word_tokenize()` splits `#Northwind` into `#` and `Northwind`, whereas `TweetTokenizer` preserves hashtags cleanly.
- **When NOT to use**: Large-scale modern multilingual NER or embeddings (`spaCy` / `Module 14` local models).
