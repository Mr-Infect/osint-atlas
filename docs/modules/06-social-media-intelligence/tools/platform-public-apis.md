# Tool Guide: Platform-Approved Public APIs (Bluesky ATProto, Mastodon, Wikimedia, GitHub)

- **Reference Patterns:** Official REST / ActivityPub / ATProto documentation (`2026-12-17`)
- **Associated Module & Labs:** Module 06 (`06-01`, `06-02`, `06-03`), `LAB-06-03`, `LAB-06-05`

## 1. Purpose & Sanctioned Collection Design
Rather than scraping brittle HTML or violating platform terms via headless login automation, professional analysts rely first on documented public APIs with explicit quotas, pagination cursors, and clear developer licenses:
- **ActivityPub / Mastodon Public Timelines**: `GET /api/v1/timelines/tag/{hashtag}?limit=40` (note per-instance federation visibility bias: an instance only sees posts federated to *that* server!).
- **Wikimedia EventStreams / MediaWiki API**: High-integrity public edit-history & revision timelines.
- **GitHub / GitLab Public API**: Timestamped commits, issues, and org memberships (`X-RateLimit-Remaining`, `ETag`).

## 2. Visibility, Rate & Policy Guardrails
- Always send a transparent, descriptive `User-Agent`, obey `Retry-After` (`osint-collect`), and cache raw JSON + SHA-256 hashes immediately (`04-12`).
- Account explicitly for **Federation / Index Gaps** (an unauthenticated public Mastodon query omits followers-only posts and unfederated instances!).
- **When NOT to use**: Never use leaked session cookies or unauthorized internal GraphQL tokens to query private content.
