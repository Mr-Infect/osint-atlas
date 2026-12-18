# Lesson 06-08: Sentiment Analysis and Language Processing

**Lesson ID:** `06-08` | **Estimated Duration:** 75 minutes | **Prerequisites:** `06-07`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Contrast **lexicon/rule-based sentiment models** (`VADER`) with **supervised/transformer classifiers** (`scikit-learn` / local NLP models).
2. Explain **four core NLP failure modes** in OSINT social text: sarcasm/irony, domain jargon, multilingual code-switching, and target ambiguity (*sentiment toward whom?*).
3. Apply local lexicon scoring (`osint-narrative`) safely with explicit confidence disclaimers and manual spot-check validation.

---

## 1. How Sentiment Engines Actually Work (No Magic Inside)
### Rule/Lexicon Models (`VADER`)
**VADER** (*Valence Aware Dictionary and sEntiment Reasoner*, MIT) maps ~7,500 English lexical features to polarity intensity (`-4` extremely negative to `+4` extremely positive), adjusted by 5 deterministic syntactic heuristics:
1. Punctuation emphasis (`"Great!!!"`)
2. ALL-CAPS emphasis (`"BROKEN"`)
3. Degree modifiers (`"extremely good"`, `"barely working"`)
4. Contrastive conjunction `"but"` (upweights trailing clause!)
5. Preceding trigram negation (`"not really good"` flips polarity!).
Outputs normalized `compound` score in `[-1.0, +1.0]`.

### Why Automated Sentiment Fails Routinely in Investigations
| Failure Mode | Synthetic Example | What VADER/Classifier Gets Wrong |
|---|---|---|
| **Sarcasm / Irony** | `"Oh fantastic, another 2-hour bus breakdown—truly world-class management!"` | Scores `+0.72` (**Strongly Positive**) due to `"fantastic"` and `"world-class"`! |
| **Security / Incident Domain Jargon** | `"CRITICAL vulnerability patched; zero active exploitation confirmed."` | Scores **Negative** due to `"vulnerability"`, `"exploitation"` even though the news is reassuring! |
| **Target Ambiguity** | `"So glad the fraudulent contractor got suspended today!"` | Positive mood (`"glad"`), negative verdict toward `"contractor"`—aggregate mood misses *who* is targeted! |
| **Multilingual / Slang Drift** | Code-switched posts mixing French/Arabic/Spanish or regional irony | English lexicons ignore non-English words entirely, returning `0.0` (`Neutral`!) instead of `Untranslated`! |

---

## 2. Best-Practice NLP Verification Workflow
1. **Separate Language Identification (`lang`) First**: Never feed Spanish or Japanese text into an English lexicon (`0.0` neutrality artifact!).
2. **Audit Random Stratified Samples**: Manually inspect 30–50 posts across `positive`, `neutral`, and `negative` buckets before trusting aggregate charts.
3. **Never Claim "Public Sentiment Was 68% Negative"** without documenting: (a) API sampling coverage, (b) lexicon error rate observed in manual spot checks, and (c) sarcasm prevalence.

---

## 3. Knowledge Check
1. **Why do English cybersecurity incident feeds routinely look "overwhelmingly negative" to generic social sentiment tools like VADER?**
   - *Answer*: Words like `attack`, `breach`, `malware`, `fraud`, and `vulnerability` carry strong negative lexical valence even in neutral advisories or positive remediation updates.
2. **Why is returning `compound = 0.0` (`Neutral`) on a sarcastic or non-English post dangerous in aggregate analytics?**
   - *Answer*: Treating unscorable non-English text or canceling sarcasm as `"Neutral"` corrupts sentiment distributions instead of flagging `"Unsupported language / ambiguous"`.

---

## 4. Key Takeaways & References
- Sentiment scores measure *surface lexical tone*, not ground-truth stance, sarcasm, or real-world approval.
- Stratified human spot-checking is mandatory whenever NLP metrics appear in an intelligence report.

**References:**
- `M06-REF-05`: VADER Sentiment Paper & Repository (https://pypi.org/project/vaderSentiment/)
- `M06-REF-06`: spaCy NLP Architecture (https://spacy.io/)

**Next Recommended Lesson:** [06-09: Account Authenticity and Bot Indicators](06-09-account-authenticity-and-bot-indicators.md)
