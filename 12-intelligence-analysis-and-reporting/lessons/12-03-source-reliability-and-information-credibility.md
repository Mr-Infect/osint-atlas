# Chapter 12-03: Source Reliability, Credibility, and Circular Reporting

- **Alignment**: `GOSI-OBJ-01` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/source-reliability-admiralty.svg)



Joint Publication 2-0 and NATO intelligence doctrine separate **who delivered the report (`Reliability A–F`)** from **how plausible the specific factual claim is (`Credibility 1–6`)**. Critically, those letters and numbers are **ordinal categories—never convert `B2` into "85% probability"**!

### Five Real-World Failure Patterns Taught in `osint-source-eval`
1. **Reliable source publishing wrong info (`A5`/`B4`)**: Even reputable vendor threat advisories occasionally confuse shared CDN IPs with dedicated C2s due to upstream misattribution.
2. **Unreliable source publishing accurate info (`D2`/`E1`)**: An anonymous leak forum post can occasionally drop authentic leaked configuration keys later verified independently inside internal logs.
3. **Multiple outlets descending from one root (`Circular Reporting`)**: Blog X, Telegram Channel Y, and Aggregator Z all paraphrase Anonymous Post W—meaning independent source count remains **1**, NOT 4!
4. **Information laundering**: One unverified claim passes into a niche trade blog and is cited back into formal reports to manufacture unearned institutional credibility.
5. **Unverifiable claim despite repetition (`F6` / `E5`)**: Repeating an assertion ten times adds zero corroboration until primary independent evidence surfaces.

Run `.venv/bin/osint-source-eval sources.json --markdown worksheet.md` (`Local processing`) to automate root-origin grouping cleanly.

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
