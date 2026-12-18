# Tool Guide: SQLite for Record Linkage & Blocking

- **Official Documentation:** https://www.sqlite.org/docs.html | **Cross-Reference:** Core installation & query mechanics covered in [Module 04 SQLite Guide](../../04-data-collection-and-processing/tools/sqlite.md)
- **License:** Public Domain
- **Maintenance Status:** Actively maintained (Last verified: `2026-12-17`)
- **Associated Module & Labs:** Module 05 (`05-07`, `05-08`), `LAB-05-02`

## 1. Purpose in Identity Resolution
Before Python touches pairwise fuzzy string math, SQLite handles **deterministic canonical indexing, blocking key generation, self-joins across 10,000–100,000 rows, and FTS5 trigram/prefix lookup** in milliseconds using sub-50 MB RAM—vital on 4–8 GB RAM student machines!

## 2. Indexed Blocking Pattern (`Local processing`)
Instead of $O(n^2)$ nested loops, generate indexed `block_key` columns in SQLite and execute a self-join constrained by `a.record_id < b.record_id`:

```sql
-- Command Type: Local processing (runs inside sqlite3 on osint-id-gen SQLite DB)
CREATE INDEX IF NOT EXISTS idx_handle_stem ON records(handle_stem);
CREATE INDEX IF NOT EXISTS idx_email_canon ON records(email_canonical);

-- Multi-pass candidate pair extraction (strictly upper triangle a.record_id < b.record_id):
SELECT DISTINCT a.record_id AS left_id, b.record_id AS right_id
FROM records a
JOIN records b ON a.handle_stem = b.handle_stem AND a.record_id < b.record_id
UNION
SELECT DISTINCT a.record_id, b.record_id
FROM records a
JOIN records b ON a.email_canonical = b.email_canonical
 AND a.email_canonical != '' AND a.record_id < b.record_id;
```

## 3. Limitations & When NOT to Use
- SQLite `LIKE '%term%'` scans without `FTS5` trigram indexes degrade linearly on giant tables; compute normalized prefix/stem columns explicitly at ingestion time.
- Keep **Zone A raw strings** and **Zone B ground-truth labels** strictly decoupled from production blind scoring queries so ground-truth cluster IDs never leak into features!
