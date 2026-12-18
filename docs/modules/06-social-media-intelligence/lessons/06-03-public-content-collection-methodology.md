# Lesson 06-03: Public Content Collection Methodology

**Lesson ID:** `06-03` | **Estimated Duration:** 70 minutes | **Prerequisites:** `06-02`, Module 04 (`04-01`, `04-05`, `04-12`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Select between **official public/research APIs**, **RSS/ActivityPub feeds**, **manual archival capture**, and **offline exported fixtures** based on PIR needs and platform rules.
2. Design **reproducible collection manifests** tracking search query parameters, exact collection window (`start_utc`–`end_utc`), API cursor truncation, and `SHA-256` hashes.
3. Account for **survivorship bias** when collecting post-hoc after platform moderation or account deletion.
4. Uphold strict terms-of-service, rate-limit, and non-login scraping boundaries.

---

## 1. Collection Hierarchy: Precision & Authorization First
Before touching HTTP code for social data collection:
1. **Define Collection Scope Precisely**: Narrow by exact time window, specific public community/hashtag, or authorized brand account rather than vacuuming unrelated users.
2. **Prefer Structured Public Endpoints**: Official APIs (e.g., Reddit/Wikimedia/Mastodon public endpoints, Bluesky public ATProto endpoints, GitHub/GitLab APIs), `RSS/Atom` feeds (`osint-rss`), and officially released public research corpora provide structured JSON with explicit pagination and clear licensing.
3. **Preserve Immediately**: Because social posts vanish rapidly through edits, deletions, or bans, capture raw JSON + rendered HTML/screenshots + `SHA-256` (`osint-manifest`) in one atomic pass (`04-12`).

---

## 2. Documenting Collection Bias & Completeness
Always attach a **Collection Metadata Header** to every dataset collected:
- **Query String & Filters**: Exact keywords/hashtags used (notice keyword blind spots—slang, typos, misspellings, and non-English transliterations vanish from exact queries!).
- **Collection Method & Rate Cap**: Whether API returned full chronological stream or algorithmically truncated "Top" subset (`HTTP 429` gaps logged).
- **Timestamp Window (`from_utc`, `to_utc`)**: Distinguishes retrospective archive pulls (survivorship bias: deleted posts missing!) from near-real-time monitoring.

---

## 3. Knowledge Check
1. **What is survivorship bias in retrospective social media collection?**
   - *Answer*: Gathering posts days or weeks after an event omits deleted, hidden, or suspended spam/bot posts, leaving an incomplete record biased toward surviving content.
2. **Why must every keyword query log missing spelling variants and multilingual equivalents as a known limitation?**
   - *Answer*: Exact keyword searches silently miss coded phrasing, regional spellings, and foreign-language posts on the exact same topic.

---

## 4. Key Takeaways & References
- Match collection mechanism to platform policy (`official API > RSS > manual/authorized archive`).
- Preserve raw payloads + hashes immediately alongside explicit query/truncation disclosures.

**References:**
- `M06-REF-10`: Berkeley Protocol Ch. 5 (Online Evidence Collection & Preservation)

**Next Recommended Lesson:** [06-04: Social Graph Theory](06-04-social-graph-theory.md)
