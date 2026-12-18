# Lesson 06-02: Social Platform Data Models

**Lesson ID:** `06-02` | **Estimated Duration:** 75 minutes | **Prerequisites:** `06-01`, Module 04 (`04-04`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Map platform entities (**Accounts**, **Posts**, **Replies**, **Reposts/Boosts**, **Quotes**, **Reactions**, **Hashtags**) into a unified platform-agnostic relational/graph schema.
2. Contrast **immutable IDs** against **mutable handles** inside JSON exports and SQLite schemas.
3. Separate **repost amplification** from **reply disagreement** or **quote-post criticism** in graph edge semantics!
4. Normalize heterogeneous timestamps (`ISO 8601` / epoch) and URL shorteners cleanly before analysis.

---

## 1. Unified SOCMINT Entity-Relationship Model
Real investigations routinely span multiple services (e.g., Mastodon/ActivityPub JSON, forum RSS/Atom, video metadata, public CSV exports). Normalizing every platform into one canonical schema ensures your `osint-graph`, `osint-temporal`, and `osint-narrative` tools work uniformly:

| Canonical Table / Object | Key Fields | Critical Semantic Distinction |
|---|---|---|
| `accounts` | `account_id`, `handle`, `display_name`, `created_utc`, `verified_tier` | Key joins strictly on `account_id`, NOT `handle`, so renames stay tracked |
| `posts` | `post_id`, `author_id`, `created_utc`, `text`, `hashtags`, `reply_to_post_id`, `repost_of_post_id`, `language` | Distinguishes original authoring from pure amplification |
| `interactions` | `src_account`, `dst_account`, `edge_type`, `post_id`, `created_utc` | `edge_type` must separate `repost` (amplification), `mention` (addressing), and `reply` (discussion/criticism)! |

---

## 2. Edge Semantics Matter: Why "Mention == Endorsement" Is Wrong
A classic analytical mistake is feeding *all* mentions, replies, and reposts into one unlabelled undirected graph and claiming `"Account X supports Account Y because they share an edge!"`
- **Repost / Boost (`repost`)**: Usually signals distribution/amplification (though quote-posts may refute the quoted claim!).
- **Reply (`reply`)**: Frequently expresses **criticism, correction, or debate**—fact-checkers replying `"This claim is false"` sit directly connected to disinformers in an unlabeled mention graph!
- **Follower / Following (`follows`)**: Static subscription edge; tells you potential exposure reach, not whether `src` actually read or endorsed `dst`.

Always preserve directed edge attributes (`edge_type`, `weight`, `timestamp_utc`) in JSONL, SQLite, and GraphML exports.

---

## 3. Practical Inspection (`Local processing`)
```bash
# Command Type: Local processing (inspect normalized schema on committed small social dataset)
.venv/bin/python -c '
import json, pathlib
ds = pathlib.Path("06-social-media-intelligence/datasets/synthetic-social-small")
print("Accounts:", len(json.loads((ds / "accounts.json").read_text())))
print("Posts   :", len(json.loads((ds / "posts.json").read_text())))
print("Sample edge:", json.loads((ds / "edges.json").read_text())[0])
'
```

*(Verified immediately once `osint-soc-gen` populates `synthetic-social-small/` in Step 4!)*

---

## 4. Knowledge Check
1. **Why must directed edge types (`repost` vs `reply` vs `mention`) stay separated during graph extraction?**
   - *Answer*: Replies and quote-posts frequently convey refutation or criticism, whereas pure reposts amplify exposure; collapsing them conflates critics with allies.
2. **Why is storing `post_id` alongside `repost_of_post_id` essential for cascade analysis?**
   - *Answer*: It preserves original origin provenance versus secondary amplifiers, enabling accurate tree reconstruction.

---

## 5. Key Takeaways & References
- Normalize diverse platform feeds into canonical `accounts`, `posts`, and typed `interactions` tables keyed on immutable IDs and UTC timestamps.
- Never equate raw mention edges with endorsement.

**References:**
- `M06-REF-01`: NetworkX MultiDiGraph Data Structures (https://networkx.org/documentation/)

**Next Recommended Lesson:** [06-03: Public Content Collection Methodology](06-03-public-content-collection-methodology.md)
