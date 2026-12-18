# Lesson 06-07: Hashtag, Topic, and Narrative Analysis

**Lesson ID:** `06-07` | **Estimated Duration:** 85 minutes | **Prerequisites:** `06-06`, Module 04 (`04-09`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Execute clean social text preprocessing: **URL/mention stripping**, **case folding**, **tokenization**, **stopword removal** (knowing when *not* to drop pronouns/negations), **stemming vs lemmatization**, and **character/word n-grams**.
2. Compute **TF-IDF weights** manually and measure **cosine similarity** between social posts to spot exact/near-duplicate narrative templates.
3. Track **hashtag co-occurrence** and **narrative framing drift** across longitudinal windows (`narrative_analyzer`).
4. Distinguish **shared press-release boilerplate** from **covert astroturfing copypasta**.

---

## 1. Text Preprocessing Pipeline for Noisy Social Feeds
Raw posts contain URLs, `@handles`, emojis, hashtags, and inconsistent casing (`"#NorthwindTransit!! Delay at Station 4 https://t.example/abc"`). Before vectorizing:
1. **Normalize Unicode (NFKC)** and strip tracking URLs/boilerplate into separate metadata columns (`domains_shared`, `mentions`)—don't discard URLs blindly because shared malicious links are prime narrative clues!
2. **Stopword Nuance**: Removing `"the"`, `"and"`, `"of"` shrinks noisy TF-IDF vectors, **but** removing `"not"`, `"never"`, `"no"` destroys negation meaning if you later measure stance or sentiment!
3. **Stemming vs. Lemmatization**:
   - *Stemming* (Porter/Snowball): Fast heuristic suffix chopping (`"auditing" -> "audit"`, `"better" -> "better"`), occasionally merges unrelated roots (`"university" / "universe" -> "univers"`).
   - *Lemmatization* (`spaCy`): Vocabulary + POS-aware morphological normalization (`"better" -> "good"`, `"auditing" -> "audit"`).
4. **Word & Character N-Grams**: Word bigrams (`"transit_delay"`, `"emergency_contract"`) preserve multi-word concepts that single bag-of-words tokens shatter; character n-grams (`3`–`5` chars) survive deliberate typo obfuscation (`"n0rthwind"`).

---

## 2. TF-IDF & Cosine Similarity — Manually Worked
Consider 3 tiny social posts ($N = 3$):
- $D_1$: `"civic transit delay audit"`
- $D_2$: `"civic transit delay contract"`
- $D_3$: `"harbor bridge repair notice"`

Compute smoothed IDF: $\text{idf}(t) = \log\left(\frac{N + 1}{\text{df}(t) + 1}\right) + 1$:
- `"transit"` appears in $2$ of $3$ posts ($\text{df}=2$): $\text{idf} = \ln(4/3) + 1 \approx 1.288$.
- `"harbor"` appears in $1$ of $3$ posts ($\text{df}=1$): $\text{idf} = \ln(4/2) + 1 \approx 1.693$.
- Rare narrative keywords (`harbor`, `audit`, `contract`) carry higher weight than common domain vocabulary (`civic`, `transit`).

Cosine similarity compares orientation of TF-IDF vectors $\mathbf{a}, \mathbf{b}$ independently of post length:
$$\cos(\mathbf{a}, \mathbf{b}) = \frac{\sum_k a_k b_k}{\sqrt{\sum_k a_k^2} \sqrt{\sum_k b_k^2}}$$
Two posts sharing identical phrasing with one swapped hashtag yield $\cos \approx 0.85$–$0.95$, whereas unrelated posts score near `0.0`.

---

## 3. Copypasta vs. Legitimate Boilerplate
Finding 40 accounts posting `"Urgent: Read the civic audit report before Friday's vote"` with cosine similarity `>= 0.90` proves **shared text origin**—NOT automatically covert manipulation!
- **Legitimate Alternative**: A standard press-release "Share on Social" button, union petition template, or official emergency bulletin auto-populates pre-written tweet text for real supporters!
- **Diagnostic Question**: Are accounts copying boilerplate *disclosing* their affiliation transparently, or masquerading as disconnected grassroots commentators across freshly spun-up accounts?

---

## 4. Knowledge Check
1. **Why should negation tokens (`not`, `never`) be retained when analyzing narrative stance or sentiment, even if standard stopword lists delete them?**
   - *Answer*: Dropping `"not"` flips `"Transit audit did not fail"` into `"Transit audit fail"`, completely inverting meaning.
2. **If 30 unrelated citizen accounts post word-for-word identical text (`cosine = 0.96`) with a shared link, what benign cause must be tested first?**
   - *Answer*: Check whether an official campaign website or petition portal hosts a pre-filled `"Share this post"` button that organically pre-populates identical text for users.

---

## 5. Key Takeaways & References
- Preserve extracted URLs/mentions separately before vectorizing post body text.
- Use TF-IDF + cosine similarity (`osint-narrative`) to cluster shared messaging templates and examine benign boilerplate hypotheses alongside suspicious coordination.

**References:**
- `M06-REF-04`: scikit-learn Feature Extraction & TF-IDF (https://scikit-learn.org/stable/modules/feature_extraction.html)

**Next Recommended Lesson:** [06-08: Sentiment Analysis and Language Processing](06-08-sentiment-analysis-and-language-processing.md)
