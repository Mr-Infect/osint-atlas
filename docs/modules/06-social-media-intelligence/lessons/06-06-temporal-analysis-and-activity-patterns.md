# Lesson 06-06: Temporal Analysis and Activity Patterns

**Lesson ID:** `06-06` | **Estimated Duration:** 80 minutes | **Prerequisites:** `06-03`, Module 04 (`04-10`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Normalize heterogeneous social timestamps into unified **UTC time bins** (`minute`, `15-min`, `hour`) and compute **diurnal (24-hour) sleep-cycle curves**.
2. Compute **posting inter-arrival times ($\Delta t$)**, rolling averages, and **z-score burst anomalies** ($z_t = \frac{x_t - \mu}{\sigma}$).
3. Detect **cross-account synchronization** (lockstep repost windows within $\Delta t \le 60\text{s}$).
4. Contrast automated cron/bot bursts with **legitimate organic synchronization** (breaking emergencies, scheduled press conferences, automated RSS news syndicators).

---

## 1. Timestamp Hygiene First (Never Plot Unnormalized Local Times!)
Social platforms export mixed time zones (`+00:00`, `-05:00`, Unix epochs, RFC 2822). Comparing an account posting in UTC against another exported in Pacific Time shifts every diurnal trough by 7–8 hours!
Always pass all raw timestamps through `normalize_timestamp_utc()` (`osint-time`) before binning.

---

## 2. Three Core Temporal Signals

### A. Time-Series Volume & Z-Score Burst Detection
Partition posts into uniform windows (`W_t`, e.g., 15-minute bins). Using a historical baseline window with mean $\mu$ and standard deviation $\sigma > 0$:
$$z_t = \frac{x_t - \mu}{\sigma}$$
- $z_t \ge 3.0$: Statistically notable **activity burst** above normal baseline variance.
- **Caveat**: Heavy-tailed social feeds violate Gaussian assumptions! Combine $z$-scores with **Median + MAD** (Median Absolute Deviation) when baselines contain spiky prior events.

### B. Inter-Arrival Distribution ($\Delta t_i = t_{i+1} - t_i$)
For a single account:
- **Human posting**: Variable irregular gaps clustering during waking hours (`~16h` active / `~8h` sleep trough), mixed `1m`–`4h` intervals.
- **Scheduled Cron / RSS Mirror**: Sharp spikes at exact modulo intervals (`:00`, `:15`, `:30`, `:45` minutes, e.g., $\Delta t = 900.0\text{s} \pm 2\text{s}$) running 24/7 with zero sleep gap. *(Warning: legitimate organizational RSS news bots also exhibit clockwork intervals!)*

### C. Cross-Account Synchronization ($\Delta t_{\text{sync}}$)
When 15 accounts amplify the exact same URL or hashtag within `15 seconds` of an origin post:
- Compute pairwise **co-burst counts** and **lag variance**.

---

## 3. Alternative Explanations Before Calling "Bot Burst"
1. **Real-World Breaking Event**: An earthquake, power outage, transit derailment, or live sports goal triggers thousands of genuine citizens to post identical hashtags simultaneously with $z > 8$!
2. **Broadcast / Push Notification Effect**: Major news outlets push mobile alerts (`Breaking News`) causing 10,000 real humans to read and share the exact same URL within `90 seconds`.
3. **Global Team Shift Scheduling**: An official multi-timezone brand support account (`@NorthwindHelp`) stays active 24/7 cleanly because three real shifts hand off in Seattle, London, and Osaka!

---

## 4. Practical Command Preview (`Local processing`)
```bash
# Command Type: Local processing (runs temporal binning & z-score burst audit via osint-temporal)
.venv/bin/osint-temporal \
  06-social-media-intelligence/datasets/synthetic-social-small/posts.json \
  --bin-minutes 60 --z-threshold 2.5 -o /tmp/m06-temporal.json
```

---

## 5. Knowledge Check
1. **Why can a 24-hour flat activity profile (zero sleep gap) belong to a totally legitimate account?**
   - *Answer*: Global enterprise support desks operate rotating regional shifts across time zones, and authorized news/transit alert RSS feeds publish legitimately 24/7.
2. **Two bursts both reach $z = 5.2$. How do you separate an automated lockstep burst from an organic emergency spike?**
   - *Answer*: Inspect external real-world event timelines, check text diversity (`exact copypasta` vs diverse eyewitness phrasing), and check account diversity (`existing active community` vs freshly created single-purpose accounts).

---

## 6. Key Takeaways & References
- Convert every timestamp to UTC before computing diurnal curves, inter-arrival gaps, or z-scores.
- Always compare synchronized spikes against real-world catalysts and legitimate broadcast schedules.

**References:**
- `M06-REF-09`: Bellingcat Temporal & Cron Verification Guides

**Next Recommended Lesson:** [06-07: Hashtag, Topic, and Narrative Analysis](06-07-hashtag-topic-and-narrative-analysis.md)
