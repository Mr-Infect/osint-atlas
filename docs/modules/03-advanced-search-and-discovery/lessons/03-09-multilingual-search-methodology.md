# Lesson 03-09: Multilingual Search Methodology

- **Lesson ID**: `03-09`
- **Estimated Study Duration**: 105 minutes
- **Prerequisites**: [`03-08`](03-08-web-archives-and-common-crawl.md)

## 1. Why English-Only Searching Misses Primary Evidence

A majority of corporate registries, municipal notices, court filings, local journalism, and regional infrastructure portals are published **exclusively in local languages**. Searching for a German, Japanese, Spanish, or Arabic entity using only English keywords limits you to translated secondary commentary and misses authoritative primary documents entirely.

## 2. Internal Working Principles & Cross-Lingual Challenges

1. **Literal Translation vs. Legal/Domain Terminology**: Machine translation of *"corporate registry"* into another language may produce a generic dictionary phrase rather than the exact statutory term used by that jurisdiction (e.g., *Handelsregister* in German, *Registro Mercantil* in Spanish, *Registre du Commerce et des Sociétés* in French).
2. **Script & Transliteration Variants**: Non-Latin names (Cyrillic, Arabic, Chinese, Korean) often map to multiple Latin spellings (e.g., `Aleksandr` / `Alexander` / `Oleksandr`), causing English searches to split across spellings unless queried in the **native script**!
3. **Diacritics & Unicode Homoglyphs**: While search engines often fold ASCII accents (`ü` → `u`), exact-quoted strings or registry portals sometimes require exact diacritics or Cyrillic vs. Latin codepoint checks.
4. **Machine Translation Limitations**: Neural MT systems occasionally invert negations (`"not affiliated"`), hallucinate fluent-sounding names for untranslated acronyms, or drop critical caveats inside OCR'd tables. **Always retain the original untranslated text alongside any translation** (`evidence/raw/`) and **back-translate** key sentences with a second independent tool or human speaker before citing high-stakes claims!

```mermaid
flowchart LR
    EN["English Requirement"] --> GLOSS["Identify Exact Local Legal / Technical Terms"]
    GLOSS --> NAT["Query Native-Script Keywords + Regional TLD (site:.de / site:.jp)"]
    NAT --> PRES["Preserve Untranslated Primary Source + Hash"]
    PRES --> VER["Machine Translate + Back-Translate / Cross-Check Numbers & Dates"]
```
*Caption: Multilingual Search and Translation Verification Workflow (original diagram).*

## 3. Manual Methodology & Verification Rules

1. **Pivot on Universal Anchors First**: Registration numbers, tax IDs, SWIFT/LEI codes, domain names, and ISO dates bridge language barriers cleanly.
2. **Verify Numbers, Units, and Dates Manually**: Machine translators frequently misread European comma decimals (`1.250,50` vs `1,250.50`) or `DD/MM/YYYY` vs `MM/DD/YYYY` formats!
3. **Never Transmit Sensitive Collected Evidence to Unvetted External MT APIs**: If a document contains sensitive non-public data (outside normal public OSINT), use offline local translation models (Module 14) or approved enterprise tools (`ETHICS.md`).

## 4. Practical Laboratory & Knowledge Checks

Complete [`LAB-03-05`: Multilingual Information Verification](../labs/lab-03-05-multilingual-information-verification/README.md) to verify translated vs. primary-language claims in a synthetic multi-language corpus.

- **GOSI Alignment**: `GOSI-OBJ-03`, `SEC497-S2-06` (Translation).
- **Questions**:
  1. Why should an analyst preserve the original untranslated primary text alongside its English translation?
  2. Why are registration IDs and exact statutory terms more reliable than literal English keyword translations?
- **References**:
  1. Berkeley Protocol on Digital Open Source Investigations (<https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source>, accessed 2026-12-16; Multilingual verification standards).

**Next Lesson**: [`03-10`: Research Pivoting and Source Discovery](03-10-research-pivoting-and-source-discovery.md)
