# Lesson 06-10: Coordinated Inauthentic Behavior (CIB)

**Lesson ID:** `06-10` | **Estimated Duration:** 80 minutes | **Prerequisites:** `06-05`, `06-06`, `06-07`, `06-09`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Define **Coordinated Inauthentic Behavior (CIB)** precisely, separating **coordination** (acting together) from **inauthenticity** (deceptive identity/misleading independence).
2. Triangulate the **ABC Framework** (*Actors*, *Behavior*, *Content*) + **Temporal/Network Convergence** without mistaking grassroots activism or breaking-news spikes for CIB.
3. Measure multi-dimensional convergence indicators (creation cohorts, lockstep $\Delta t$, high cosine copypasta, dense internal reciprocity).
4. Express calibrated uncertainty and distinguish what open-source telemetry *can* establish (synchronized amplification) from what requires platform-internal telemetry (common IP/device).

---

## 1. Coordination $\ne$ Inauthenticity
Union organizers, civic disaster volunteers, political grassroots campaigns, and fandoms routinely coordinate hashtags at scheduled times ("Tweetstorms at 14:00 UTC"). That is **coordinated authentic behavior**: participants transparently act on behalf of a real shared cause!

**Coordinated Inauthentic Behavior (CIB)** requires **both**:
1. **Coordination**: Synchronized timing, shared target URLs/domains, identical phrasing templates, or reciprocal closed-loop boosting well beyond organic baseline odds.
2. **Inauthenticity / Deception**: Falsified/stolen personas, hidden undisclosed commercial or covert operational links pretending to be independent voices, or mass batch-created accounts created synchronously to manufacture false popularity ("astroturfing").

---

## 2. Diagnostic Convergence Matrix (`Coordinated Astroturf` vs `Organic Event`)

| Indicator | Organic Breaking Event / Grassroots Campaign | Coordinated Inauthentic Amplification |
|---|---|---|
| **Account Creation Dates** | Widely distributed across many years (`2014–2026`) | Tight creation cohorts (e.g., 40 accounts registered inside the same 48-hour window) |
| **Account Backstory & Graph** | Diverse ordinary off-topic hobbies, replies, local ties | Single-issue lockstep, low original conversational interaction outside ring |
| **Timing & Sequence** | Surge follows real-world broadcast/news trigger ($t > t_{\text{event}}$) | Burst initiates simultaneously across isolated nodes within `< 60s` *absent* organic catalyst, OR repeats rigidly on non-human schedules |
| **Textual Diversity** | Natural typos, distinct regional slang, diverse commentary (except verified "Share Button" links) | Unattributed high-cosine copypasta (`>= 0.90`) across supposedly strangers, often swapping only synonyms/hashtags |
| **Technical Infrastructure Links** | Diverse mainstream domains | Shared obscure newly registered lookalike domains, identical tracking parameters, or shared GA/AdSense artifacts |

---

## 3. What Open Sources Can—and Cannot—Prove Alone
Public OSINT has zero visibility into private backend platform telemetry (device fingerprints, cookie tokens, phone verification SMS numbers, login IPs). Therefore, even when public clustering shows strong statistical synchronization, disciplined analysts write:
- **Supported**: *"Accounts A–Z exhibited repeated 30-second lockstep repost bursts, 94% identical text templates, and simultaneous creation cohorts linking to a newly registered domain—consistent with coordinated amplification (`Moderate–High Confidence`)."*
- **Overreach (Avoid!)**: *"Public tweets prove Entity X in Country Y operated all 26 accounts from one laptop."*

---

## 4. Knowledge Check
1. **A community neighborhood group schedules 80 volunteers to post `#SaveOakPark` simultaneously at 18:00 UTC with unique personal photos. Is this CIB?**
   - *Answer*: No—it is coordinated **authentic** grassroots advocacy because identities and affiliation are genuine and transparent.
2. **Why can open-source CIB analysis establish *behavioral synchronization* while still leaving *single-operator technical attribution* at Moderate Confidence unless external infrastructure links exist?**
   - *Answer*: Public APIs hide login IPs, device IDs, and registration phone verification telemetry; public synchronization alone cannot distinguish one botnet operator from an unattributed paid micro-tasking crowd without technical/infrastructure ties.

---

## 5. Key Takeaways & References
- Require convergence across Actors (cohorts/authenticity), Behavior (lockstep timing/closed graph loops), and Content (template similarity/shared domains).
- Test organic explanations (`Share` buttons, real catalysts, grassroots mobilization) explicitly before asserting inauthentic coordination.

**References:**
- `M06-REF-09`: Bellingcat Open Source CIB Methodology
- `M06-REF-10`: Berkeley Protocol Ch. 6–7

**Next Recommended Lesson:** [06-11: Disinformation and Source Verification](06-11-disinformation-and-source-verification.md)
