# Case Study 06-01: Public Narrative Verification & Miscaptioned Archival Media

**Case ID:** `CS-06-01` | **Status:** Synthetic Educational Scenario (Zero Real Incidents Fabricated) | **Related Labs:** `06-11`, `06-12`, `LAB-06-05`

---

## 1. Background & Intelligence Requirements
At `08:40 UTC` on December 10, 2026, public emergency watchers reported dozens of social posts carrying hashtag `#GridAudit2026` alleging a sudden `"River Bridge structural closure"` accompanied by an authentic-looking road resurfacing photograph.

- **PIR-01**: Determine whether the River Bridge is closed or compromised, and verify the true origin of the viral claim.

## 2. Investigation Scope & Collection Methodology
- Collected public timestamped post payloads (`posts.json`), repost ancestry (`repost_of_post_id`), municipal infrastructure bulletins (`municipal_archive.json`), and live status telemetry. Preserved raw evidence under SHA-256 chain-of-custody (`manifest.json`).

## 3. Evidence & Chronological Origin Reconstruction
1. **Viral Wave (`08:14Z–14:00Z`)**: Secondary accounts amplify `POST-0000002` (`"Reports circulating everywhere..."`) without independent photos or eyewitness telemetry.
2. **Origin Point (`08:00Z`)**: Backward traversal terminates at `POST-0000001` (`N = 1` single unverified origin account created 24 hours earlier).
3. **Media Hash Verification**: Comparing `photo_sha256` against municipal archival ledger `MUNI-2019-RB-07` confirms an exact match to planned deck resurfacing photography published **July 14, 2019**!
4. **Live Status Check**: Municipal sensors checked at `08:30Z` report `bridge_status: "OPEN"` cleanly; journalist `ACCT-000001` publishes a verifiable reply rebuttal (`POST-0000003`).

## 4. Alternative Hypotheses Evaluated
- *$H_1$ Genuine New Collapse*: Rejected with High Confidence—exact `SHA-256` match to a 2019 municipal archive photo plus live sensor/traffic confirmation of an open bridge falsifies $H_1$.
- *$H_2$ Deepfake / Synthetic AI Fabrication*: Rejected—image pixels match an authentic archival municipal record (`miscaptioned authentic media`, or cheapfake!).
- *$H_3$ Circular Reporting + Deliberate/Accidental Miscaptioning*: Supported (**High Confidence**).

## 5. Lessons Learned & Verification Rules
1. Never equate repost volume (`50+ shares`) with independent corroboration; always reconstruct the chronological `t_0` origin tree.
2. Authentic unedited archival media recycled under new crisis captions bypasses naive AI/tamper detectors—verify media provenance against historical archives and live official status first.

**References:**
- `M06-REF-09`: Bellingcat Chronological Verification Methodology
- `M06-REF-10`: Berkeley Protocol Ch. 6
