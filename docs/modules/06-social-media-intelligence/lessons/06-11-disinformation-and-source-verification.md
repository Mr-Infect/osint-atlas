# Lesson 06-11: Disinformation and Source Verification

**Lesson ID:** `06-11` | **Estimated Duration:** 75 minutes | **Prerequisites:** `06-03`, `06-10`, Module 03 (`03-12`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Distinguish **misinformation** (unintentional falsehood), **disinformation** (deliberately deceptive), and **malinformation** (out-of-context genuine facts deployed to harm).
2. Reconstruct **claim propagation chains** backward chronologically (`timestamp`, `repost_of_post_id`, `cited URL`) to expose circular reporting.
3. Verify **context & authenticity** across four verification pillars: **Provenance**, **Source**, **Date/Location**, and **Motivation**.
4. Detect **recycled authentic media** falsely re-captioned as a breaking event ("cheapfake / miscaptioned media").

---

## 1. Deconstructing the Propagation Chain
When viral claims surge across social platforms, dozens of prominent accounts often quote secondary rumors, creating the false impression that "everyone is reporting it". Your primary weapon is **Chronological Provenance Tracing**:

```
  [12:40Z] 120 Viral Amplifiers post: "Major bridge collapse at Harbor Sector!"
                 | (All cite Secondary Blog B or Repost C)
  [12:12Z] Secondary Blog B embeds cropped photo without geolocation check
                 | (Copied from Forum Thread F)
  [11:55Z] Original Post F: 2019 archival construction photo posted with ambiguous caption!
```

*Finding*: Only **one** ambiguous archival source exists (`N = 1` independent witness, `Admiralty D4` / falsified!). Every downstream share is non-independent repetition (`Circular Reporting`).

---

## 2. Four Verification Pillars on Every Viral Social Post
Before elevating any social post into intelligence or journalism reporting:
1. **Originality / Earliest Appearance**: Is this account the eyewitness creator, or reposting someone else's screenshot/clip? Sort search/archive snapshots oldest-first!
2. **Account Track Record**: Has this account posted verified eyewitness updates from that city previously, or did it suddenly appear sharing viral outrage?
3. **Environmental & Chronological Consistency**: Cross-check visible landmarks, signage, weather, sun angle (`Module 07`), and official transit/utility telemetry (`Example: Northwind Power Grid Outage feed`).
4. **Miscaptioned Authentic Media Check ("Cheapfakes")**: Notice most real-world disinformation uses **genuine unedited photos or videos from a past year or different country**, merely slapped with a false date or location caption!

---

## 3. Knowledge Check
1. **What makes "miscaptioned old footage" harder for naïve metadata or AI-deepfake scanners to catch?**
   - *Answer*: The video pixels themselves are completely authentic (zero AI generation or Photoshop tampering!), so authenticity depends on verifying date/location context via chronological archives and landmark clues rather than tamper detectors.
2. **Thirty verified blue-check accounts share an identical dramatic rumor traced back to one anonymous imageboard upload. How many independent sources confirm the claim?**
   - *Answer*: Only **one** unverified origin (`N = 1`)—downstream repetition without independent field verification constitutes circular reporting.

---

## 4. Key Takeaways & References
- Always trace viral claims backward to earliest timestamp and primary witness rather than counting retweets.
- Test for genuine-but-miscaptioned media before invoking exotic deepfake hypotheses.

**References:**
- `M06-REF-09`: Bellingcat Source Verification Guides
- `M06-REF-10`: Berkeley Protocol Ch. 6

**Next Recommended Lesson:** [06-12: AI-Generated Content and Provenance](06-12-ai-generated-content-and-provenance.md)
