# Lesson 06-01: SOCMINT Fundamentals and Architecture

**Lesson ID:** `06-01` | **Estimated Duration:** 75 minutes | **Prerequisites:** Module 01, Module 04 (`04-05`), Module 05 (`05-01`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Define **Social Media Intelligence (SOCMINT)** as the structured collection, graph/temporal/narrative analysis, and verification of publicly shared online interactions.
2. Distinguish **publicly broadcast discourse** from **restricted/private visibility tiers** and platform moderation boundaries.
3. Diagnose **API sampling bias**, **algorithmic recommendation distortion**, and **post-deletion archival gaps**.
4. Apply strict non-interference, non-harassment, and privacy guardrails across SOCMINT workflows.

---

## 1. What SOCMINT Is—and What It Is Not
Social Media Intelligence (**SOCMINT**) focuses on user-generated posts, replies, reposts, hashtags, multimedia attachments, and interaction networks across microblogs, forums, video/image platforms, and federated networks (`ActivityPub`). Unlike traditional static corporate document checks, SOCMINT observes **dynamic, high-velocity human and automated communication streams**.

Crucially, SOCMINT is **not** mass surveillance, sentiment dashboard clickbait, or "calling any active account a bot". A public feed is a noisy, algorithmically filtered window through which small, unrepresentative samples of online activity become visible.

---

## 2. Platform Architecture & Algorithmic Distortion
Every major social platform sits atop four interacting layers:

```
  [Identity & Account Layer] (Handle, immutable ID, bio, creation_utc, verification badges)
              |
  [Content Object Layer]     (Posts, replies, quotes, media attachments, timestamps, hashtags)
              |
  [Interaction Graph Layer]  (Followers, mentions, reposts, reply chains — Directed/Weighted)
              |
  [Visibility & Ranking Layer] (Feeds, search indexes, shadow-throttling, moderation, API caps)
```

### Why Raw Social Data Is Never Neutral
1. **Recommendation System Amplification**: Trending tabs and "For You" feeds inject algorithmic selection bias—high-emotion or synchronized engagement bursts appear far more widespread than true base-rate population opinion.
2. **Sampling Bias (`Streaming` vs `Search` APIs)**: A free keyword search endpoint may return at most 1%–10% of matching posts, ordered by proprietary "relevance" scores rather than chronological completeness. Drawing population statistics ("72% of citizens oppose policy X") from an uncalibrated hashtag stream is a fundamental methodological failure!
3. **Missing Data & Deletions**: Moderators suspend accounts, users delete embarrassing claims, and platforms purge historical archives asynchronously. Absence of older posts can reflect normal account cleanup rather than cover-up—and archival snapshots only freeze partial slices.

---

## 3. Ethical & Legal Boundaries in SOCMINT
- **Public Visibility Only**: Operate strictly on publicly accessible spaces authorized by scope; never bypass authentication walls, fake accounts ("sockpuppets" without lawful mandate), scrape private groups, or deploy bot amplification.
- **No Harassment or Vigilante Labeling**: Never publish accusations declaring real private individuals "foreign agents" or "bots" based on automated classifier probabilities. Report observable behavioral/topological indicators alongside benign alternative hypotheses.

---

## 4. Knowledge Check
1. **Why can a keyword query on a public social platform API not be used directly as a polling substitute for general public opinion?**
   - *Answer*: Social media users skew demographically, vocal posters dominate threads, recommendation algorithms amplify outrage, and API endpoints impose unverified sampling limits and moderation gaps.
2. **What distinguishes Account Layer data from Interaction Graph Layer data?**
   - *Answer*: Account layer stores static profile metadata (`account_id`, creation date, bio), whereas interaction graphs capture relational edges (`A -> reposted -> B`, `A -> replied_to -> C`) evolving over time.

---

## 5. Key Takeaways & References
- Separate observable platform snapshots from true population baselines due to recommendation & sampling bias.
- Keep strict authorization and privacy boundaries over user content.

**References:**
- `M06-REF-10`: Berkeley Protocol Ch. 5–6 (Social Content Collection & Verification)

**Next Recommended Lesson:** [06-02: Social Platform Data Models](06-02-social-platform-data-models.md)
