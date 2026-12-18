# Case Study 06-02: Coordinated Activity vs. Organic Synchronization

**Case ID:** `CS-06-02` | **Status:** Synthetic Educational Scenario | **Related Labs:** `06-05`, `06-06`, `06-10`, `LAB-06-04`

---

## 1. Background & Intelligence Requirements
An initial automated alert flagged **two** severe z-score temporal bursts (`z >= 2.5`) on December 11, 2026 in `synthetic-social-small`:
- **Spike A (`14:00 UTC`)**: `#GridAudit2026` claiming imminent regional blackout.
- **Spike B (`22:00 UTC`)**: `#TransitUpdate` reporting commuter rail delays near Oakridge Station.

- **PIR-01**: Assess whether Spike A and Spike B reflect coordinated inauthentic behavior (CIB), benign automation, or organic human synchronization.

## 2. Analytical Dimensions & Observed Metrics
| Indicator | Spike A (`#GridAudit2026`) | Spike B (`#TransitUpdate`) | Diagnostic Meaning |
|---|---|---|---|
| **Account Creation Span** | `<= 3 days` (tight cohort) | `> 1,800 days` (multi-year history) | Batch account provisioning strongly distinguishes Spike A from Spike B |
| **Temporal Synchronization** | Tight `< 45s` bursts every 4 hours | Spread over `35` minutes post-event | Lockstep clockwork repetition vs sustained natural reaction |
| **Text Diversity & Language** | Low (`< 0.15` diversity; exact 2-template copypasta) | Higher diversity + multilingual (`en`, `es`, `fr`) + sarcastic commentary (`"world-class!"`) | Machine template amplification vs spontaneous commuter discourse |
| **Graph Edges & VADER Note** | Dense internal boosting ring; `modularity_q = 0.57` overall | Replies + reposts centering official journalist desk (`ACCT-000001`) | Do not mark `#TransitUpdate` positive simply from `"world-class"` sarcasm! |

## 3. Alternative Hypotheses & Calibrated Findings
- **Finding 1 — `#GridAudit2026` (`Coordinated Amplification Indicators, Moderate–High Confidence`)**: Converging tight creation cohorts, 45-second lockstep timing, internal boost modularity, and template repetition exceed organic coincidence baselines. *Uncertainty note*: Open sources observe synchronized behavior, not private login IPs or billing records proving a single external operator.
- **Finding 2 — `#TransitUpdate` (`Organic Breaking-Event Synchronization, High Confidence`)**: Multi-year local commuter accounts, multilingual variance, critical replies, and real service interruption explain the temporal burst naturally—avoiding a costly false-positive suppression against real commuters!

## 4. Lessons Learned
- Temporal burst z-scores flag **when** activity surges, never **why**—always combine temporal analysis with account cohort distributions, template cosine similarity, edge semantics, and qualitative reading.

**References:**
- `M06-REF-04`: TF-IDF Text Similarity
- `M06-REF-05`: VADER Sentiment & Sarcasm Limits
- `M06-REF-09`: Bellingcat CIB Analysis Guidelines
