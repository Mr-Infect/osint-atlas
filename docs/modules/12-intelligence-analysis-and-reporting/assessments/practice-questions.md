# module-12-questions

Total verified original practice questions: **50**.
Run interactively via CLI: `.venv/bin/osint-exam --module 12-intelligence-analysis-and-reporting --count 10`.

## 1. `M12-Q001` (GOSI-OBJ-01 | beginner)

What distinguishes **Raw Data** from **Intelligence** in the intelligence cycle?

- **A**: Raw data has a PDF border while intelligence is plain JSON.
- **B**: Intelligence is verified, contextualized, analyzed information answering an explicit consumer requirement (`PIR`), whereas raw data is unprocessed bytes/captures.
- **C**: Intelligence always omits sources.
- **D**: Raw data already includes completed executive judgments.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Transformation requires collection, hashing/evidence preservation, normalization, corroboration, and structured interpretation.

    - **Why A is incorrect**: Format does not create analytical value.
    - **Why C is incorrect**: Traceable sourcing is essential.
    - **Why D is incorrect**: Raw data precedes normalization.

## 2. `M12-Q002` (GOSI-OBJ-01 | beginner)

What role do **Essential Elements of Information (`EEIs`)** perform relative to overarching Priority Intelligence Requirements (`PIRs`)?

- **A**: EEIs break broad strategic PIR decisions into granular, answerable collection questions targeting specific telemetry or registries.
- **B**: EEIs replace legal scoping approvals.
- **C**: EEIs encrypt hard drives.
- **D**: EEIs measure FFT bin spacing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    PIRs align to executive decisions; EEIs decompose each PIR into concrete empirical tests.

    - **Why B is incorrect**: Scoping authorization applies across the lifecycle.
    - **Why C is incorrect**: Cryptographic utility unrelated.
    - **Why D is incorrect**: RF DSP metric.

## 3. `M12-Q003` (GOSI-OBJ-01 | beginner)

Under Joint Publication 2-0's **Admiralty System**, why does a high source reliability grade (`A` = Completely Reliable) NOT automatically prevent assigning credibility `5` (`Improbable`) on a specific piece of reporting?

- **A**: Even dependable sources occasionally suffer upstream error, misinterpretation, or deception, so source reliability and item credibility must remain decoupled.
- **B**: `A5` is an illegal Admiralty pair.
- **C**: Source reliability changes every second.
- **D**: `5` means mathematical 50% certainty.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Separating historical track record (`A–F`) from item plausibility (`1–6`) catches errors made by usually trustworthy outlets.

    - **Why B is incorrect**: All `A–F` x `1–6` pairs are valid.
    - **Why C is incorrect**: Reliability tracks historical accuracy over time.
    - **Why D is incorrect**: Admiralty codes are ordinal ratings, never numerical percentages.

## 4. `M12-Q004` (GOSI-OBJ-01 | beginner)

Which statement accurately describes an **intelligence gap**?

- **A**: Deleting raw logs after saving screenshots.
- **B**: Evidence needed to differentiate hypotheses is expired, missing, or beyond lawful collection access—and must be stated explicitly to consumers.
- **C**: A bug in SQLite syntax.
- **D**: Adding extra colors to charts.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Disclosing what was *not* observable protects decision-makers from false certainty.

    - **Why A is incorrect**: Destroys auditability.
    - **Why C is incorrect**: Database syntax issue.
    - **Why D is incorrect**: Formatting choice.

## 5. `M12-Q005` (GOSI-OBJ-01 | beginner)

What fundamental principle separates **Analysis of Competing Hypotheses (`ACH`)** from standard confirmatory research?

- **A**: Collecting strictly evidence that agrees with the primary hypothesis.
- **B**: Attempting systematically to **refute/disprove** each plausible hypothesis so the hypothesis with the fewest inconsistencies wins.
- **C**: Counting total positive tweets.
- **D**: Averaging Admiralty letters alphabetically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    As Richards Heuer emphasized, consistent evidence fails to discriminate if multiple hypotheses explain it equally; *disconfirming* evidence drives truth.

    - **Why A is incorrect**: Describes confirmation bias.
    - **Why C is incorrect**: Raw popularity ignores independence and falsification.
    - **Why D is incorrect**: Letters cannot be arithmetically averaged.

## 6. `M12-Q006` (GOSI-OBJ-01 | beginner)

Which cognitive bias occurs when an analyst latches onto the very first dramatic headline rumor (`'Mega-Breach Today!'`) and fails to adjust sufficiently even after contradictory evidence arrives?

- **A**: Anchoring bias.
- **B**: Survivorship bias.
- **C**: Circular reporting.
- **D**: Hindsight bias.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Early salient numbers or claims act as psychological anchors distorting downstream adjustment.

    - **Why B is incorrect**: Seeing only visible/surviving cases.
    - **Why C is incorrect**: Repeating one root source across mirrors.
    - **Why D is incorrect**: Overestimating predictability retroactively.

## 7. `M12-Q007` (GOSI-OBJ-03 | beginner)

What metric measures **mean squared error calibration** between predicted forecast probabilities ($p_i \in [0,1]$) and actual observed outcomes ($y_i \in \{0,1\}$)?

- **A**: Brier score ($BS = \frac{1}{N}\sum(p_i - y_i)^2$, where `0.0` is perfect calibration).
- **B**: Levenshtein edit distance.
- **C**: Free-Space Path Loss.
- **D**: PageRank damping factor.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Lower Brier scores evaluate honest probability calibration over time, countering hindsight bias.

    - **Why B is incorrect**: String similarity distance.
    - **Why C is incorrect**: RF attenuation math.
    - **Why D is incorrect**: Graph random-walk constant.

## 8. `M12-Q008` (GOSI-OBJ-05 | beginner)

Why does `osint-intel-graph` require every edge dictionary to carry a non-empty `evidence_ref` string?

- **A**: To enforce **relationship provenance**, ensuring every visual link on an intelligence graph traces back to auditable collection evidence.
- **B**: Because Python dictionaries forbid fewer than 4 keys.
- **C**: To auto-generate TLS certificates.
- **D**: To convert GraphML into PNG.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Unreferenced edges breed phantom links during briefings.

    - **Why B is incorrect**: Technical constraint would not exist without design discipline.
    - **Why C is incorrect**: Unrelated to PKI.
    - **Why D is incorrect**: GraphML is XML markup.

## 9. `M12-Q009` (GOSI-OBJ-05 | beginner)

Why must `osint-timeline` preserve BOTH normalized `ISO 8601 UTC ('Z')` timestamps AND verbatim `original_timestamp` strings?

- **A**: Preserving verbatim strings catches parsing/timezone mistakes and preserves original forensic provenance while UTC enables deterministic chronological ordering.
- **B**: Because UTC lacks daylight saving.
- **C**: Because browsers crash on UTC.
- **D**: To shrink SQLite database size.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Non-destructive transformation guarantees analysts can always audit timezone offsets or local formatting quirks.

    - **Why B is incorrect**: UTC is standard *because* it lacks DST shifts.
    - **Why C is incorrect**: Browsers support ISO UTC cleanly.
    - **Why D is incorrect**: Retaining both slightly increases record width for audit fidelity.

## 10. `M12-Q010` (GOSI-OBJ-01 | beginner)

Which Structured Analytic Technique helps a team uncover fatal blind spots by imagining their assessment failed catastrophically six months later and brainstorming how it went wrong?

- **A**: Premortem Analysis.
- **B**: Linear regression.
- **C**: Exact string blocking.
- **D**: Beacon interval sniffing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Premortem Analysis reframes team dissent as helpful foresight rather than disloyalty.

    - **Why B is incorrect**: Numerical fitting.
    - **Why C is incorrect**: Entity matching optimization.
    - **Why D is incorrect**: Wireless packet step.

## 11. `M12-Q011` (GOSI-OBJ-01 | intermediate)

If three independent-looking news blogs publish identical breach details originating from one unverified anonymous post (`anon_paste_W`), how does `osint-source-eval` prevent over-counting?

- **A**: It groups all items sharing the same `root_origin_id` inside `circular_reporting_clusters` and reports `independent_root_count = 1` for that claim.
- **B**: It converts `D4` x `3` = `A1` automatically.
- **C**: It deletes all blogs permanently.
- **D**: It sends HTTP PUT updates to bloggers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Independence tracks distinct root origination chains, not reprint volume.

    - **Why B is incorrect**: Circular echoing never upgrades credibility.
    - **Why C is incorrect**: Audit trails keep provenance records intact.
    - **Why D is incorrect**: Strictly local read-only evaluation.

## 12. `M12-Q012` (GOSI-OBJ-01 | intermediate)

Why is converting Admiralty `B2` silently into `'85% probability'` inside a Python pipeline bad analytical practice?

- **A**: Ordinal letter-digit codes express provenance reliability and plausibility without empirically calibrated likelihood ratios; inventing false decimal percentages misleads quantitative models and Bayes updates.
- **B**: Python floats fail above `0.85`.
- **C**: B2 means 20% probability.
- **D**: Only PDF readers understand B2.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    ICD 203 distinguishes qualitative source quality cleanly from quantitative empirical frequencies.

    - **Why B is incorrect**: Technical non-issue.
    - **Why C is incorrect**: Incorrect ordinal interpretation.
    - **Why D is incorrect**: Any format displays grades cleanly.

## 13. `M12-Q013` (GOSI-OBJ-01 | intermediate)

What cognitive bias describes drawing global ransomware victim rate conclusions strictly from organizations whose names appeared publicly on `.onion` extortion leak blogs?

- **A**: Survivorship / visibility bias (ignoring organizations that recovered quietly or negotiated privately without public listing).
- **B**: Anchoring on port 443.
- **C**: Automation bias.
- **D**: Authority bias.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Missing denominator cases warp trend baselines unless caveats explicitly state leak-portal selection bias.

    - **Why B is incorrect**: Unrelated.
    - **Why C is incorrect**: Over-trusting software metrics.
    - **Why D is incorrect**: Deferring to prestigious titles.

## 14. `M12-Q014` (GOSI-OBJ-01 | intermediate)

In `osint-ach`, why does `E3` (an organization's logo appearing inside an extortion flyer) get flagged `LOW (non-discriminating)` when rated `C` across ALL hypotheses (`H1`, `H2`, `H3`)?

- **A**: Evidence equally consistent with every hypothesis adds zero diagnostic value to separate competing explanations.
- **B**: Logos are illegal under Tor.
- **C**: `osint-ach` drops every odd-numbered row.
- **D**: `C` means contradiction.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Diagnosticity measures variance across hypothesis columns; uniform support provides zero separation.

    - **Why B is incorrect**: Graphic assets carry no legal ban here.
    - **Why C is incorrect**: Row index has no effect.
    - **Why D is incorrect**: `C` stands for Consistent; `I`/`II` mark Inconsistent.

## 15. `M12-Q015` (GOSI-OBJ-01 | intermediate)

What purpose does a **leave-one-out sensitivity check** (`sensitivity_flips` in `osint-ach`) serve during adversarial attribution review?

- **A**: Reveals whether dropping a single disputed evidence piece reverses which hypothesis ranks first, exposing fragile assessments.
- **B**: Randomizes hypothesis names.
- **C**: Doubles all inconsistency penalties.
- **D**: Deletes SQLite tables.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    If one questionable report flips the conclusion, analysts know exactly which EEI demands urgent re-verification.

    - **Why B is incorrect**: Deterministic calculation.
    - **Why C is incorrect**: Sensitivity tests single removal, not scaling.
    - **Why D is incorrect**: Read-only computation.

## 16. `M12-Q016` (GOSI-OBJ-03 | intermediate)

Why do high **recall (`98%`)** and low **false positive rate (`2%`)** on a binary classifier STILL produce mostly false-positive alerts (`67% FP`) when screening for a rare event occurring at `1%` prior base rate?

- **A**: Because the `99%` non-threat background population multiplied by `2% FPR` generates nearly twice as many false hits (`0.0198`) as the `1%` true threats generate true hits (`0.0098`).
- **B**: Because recall only counts Linux hosts.
- **C**: Because Bayes theorem reverses denominators when prior < 0.5.
- **D**: Because F1 score ignores precision.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Ignoring background prevalence (`P(~H) = 0.99`) is the classic **Base-Rate Fallacy** quantified cleanly by `osint-bayes`.

    - **Why B is incorrect**: Platform-agnostic math.
    - **Why C is incorrect**: Formula remains `P(E|H)P(H) / [P(E|H)P(H) + P(E|~H)P(~H)]`.
    - **Why D is incorrect**: `F1 = 2PR / (P+R)` directly uses precision.

## 17. `M12-Q017` (GOSI-OBJ-04 | intermediate)

In entity resolution (`osint-resolve`), why must automated similarity scores NEVER execute irreversible silent record merges without human audit logs?

- **A**: High string similarity (`Acme Corp` vs `Acme Services`) frequently collides across distinct legal entities or father-son namesakes, requiring human approval and clean rollback.
- **B**: Levenshtein distance breaks Unicode UTF-8.
- **C**: SQLite cannot update two tables.
- **D**: Entity splitting violates CC BY-SA.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Maintaining reversible merge history and conflict penalties preserves accuracy under imperfect public data.

    - **Why B is incorrect**: Supports Unicode text cleanly after normalization.
    - **Why C is incorrect**: ACID transactions update multiple tables atomically.
    - **Why D is incorrect**: Licensing governs distribution, not audit trails.

## 18. `M12-Q018` (GOSI-OBJ-05 | intermediate)

Which graph centrality metric in `osint-intel-graph` calculates the proportion of all shortest paths between other nodes passing through node `v` (computed via Brandes' algorithm)?

- **A**: Betweenness centrality.
- **B**: Out-degree.
- **C**: Cluster diameter.
- **D**: Hash preimage.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    High betweenness marks topological bridges/brokers—though analysts must check whether the bridge is merely a benign CDN/registrar.

    - **Why B is incorrect**: Counts direct outgoing links only.
    - **Why C is incorrect**: Maximum shortest path across entire graph.
    - **Why D is incorrect**: Cryptographic concept.

## 19. `M12-Q019` (GOSI-OBJ-05 | intermediate)

Why can `PageRank` or `Betweenness Centrality` point to `Cloudflare CDN` or `GoDaddy Registrar` inside an infrastructure OSINT graph without implicating either company in wrongdoing?

- **A**: Shared commercial infrastructure naturally concentrates high edge counts across unrelated customers ('hub bias'); structure never proves conspiracy or fault without behavioral/ownership evidence.
- **B**: Because PageRank counts alphabetical node names.
- **C**: Because Brandes excludes HTTPS servers.
- **D**: Because bipartite graphs contain zero centrality.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Structural topology requires domain context and non-commodity filtering to avoid false guilt-by-association.

    - **Why B is incorrect**: Walk probabilities depend on link graph topology.
    - **Why C is incorrect**: Algorithm treats abstract graph vertices generically.
    - **Why D is incorrect**: Bipartite hubs naturally exhibit strong centrality.

## 20. `M12-Q020` (GOSI-OBJ-06 | intermediate)

In Indications & Warning (`I&W`) analysis, what differentiates a **leading indicator / signpost** from a **lagging indicator**?

- **A**: Leading signposts track pre-incident observable preparations (newly staged lookalike auth portal + TLS cert), whereas lagging indicators measure post-breach damage (published victim dump).
- **B**: Lagging indicators always run over Python 2.
- **C**: Leading indicators replace incident response completely.
- **D**: Only lagging indicators use UTC timestamps.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Monitoring credible leading signposts enables early defensive friction before full exploitation impact.

    - **Why B is incorrect**: Irrelevant.
    - **Why C is incorrect**: Support early defensive readiness rather than replacing IR.
    - **Why D is incorrect**: Both require strict UTC normalization.

## 21. `M12-Q021` (GOSI-OBJ-01 | intermediate)

What is **Devil's Advocacy** designed to neutralize inside an experienced OSINT analytical team?

- **A**: Groupthink and premature consensus—assigning an analyst deliberately to assemble the strongest evidence-backed critique against the team's prevailing judgment.
- **B**: Converting CSV files to GraphML.
- **C**: Running active vulnerability exploits.
- **D**: Deleting opposing evidence rows from ACH.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Formalized critique surfaces unstated assumptions before leadership commits resources.

    - **Why B is incorrect**: Data transformation task.
    - **Why C is incorrect**: Strictly non-exploitative analytical method.
    - **Why D is incorrect**: Opposite of ACH falsification.

## 22. `M12-Q022` (GOSI-OBJ-01 | intermediate)

What failure happens when an intelligence pipeline relies purely on automated keyword sentiment/risk alerts without human review (`Automation Bias`)?

- **A**: Satirical blogs, common corporate namesakes, and recycled advisories trigger escalated warnings while nuanced contextual contradictions pass unnoticed.
- **B**: Python raises a `SyntaxError`.
- **C**: Jaro-Winkler jumps to negative infinity.
- **D**: Browser cookies turn read-only.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Automation accelerates triage and normalization; human judgment must adjudicate ambiguity and context.

    - **Why B is incorrect**: Syntactically valid code still makes bad contextual leaps.
    - **Why C is incorrect**: Bounded strictly to `[0.0, 1.0]`.
    - **Why D is incorrect**: Unrelated.

## 23. `M12-Q023` (GOSI-OBJ-01 | intermediate)

In `Key Assumptions Check`, why should an analyst list operational assumptions like `'Targeted vendor relies primarily on single-region SaaS email'` explicitly on paper?

- **A**: So if evidence later contradicts the assumption (e.g., vendor migrated on-prem), the team immediately detects that downstream inferences must be recomputed.
- **B**: So assumptions can be passed off as verified facts.
- **C**: To bypass data retention limits.
- **D**: To replace SHA-256 verification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Tracking assumptions as fragile dependencies turns silent cognitive leaps into auditable reassessment triggers.

    - **Why B is incorrect**: ICD 203 sharply distinguishes assumptions from observed facts.
    - **Why C is incorrect**: Unrelated.
    - **Why D is incorrect**: Evidence integrity remains separate.

## 24. `M12-Q024` (GOSI-OBJ-05 | intermediate)

Why can two events occurring within 4 minutes of each other across different logs appear reversed chronologically unless **clock drift (`uncertainty_seconds`)** and timezones are modeled explicitly?

- **A**: Un-synchronized host NTP clocks and implicit local timestamps (`.e.g., -0500` vs `Z`) can swap apparent before/after sequence within drift windows.
- **B**: Because `datetime.fromisoformat` alters Unix permissions.
- **C**: Because UTC runs backwards on leap years.
- **D**: Because Tor randomizes local wall clocks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Recording drift tolerance windows keeps causal reasoning realistic around close timestamps.

    - **Why B is incorrect**: Pure read-only parsing.
    - **Why C is incorrect**: UTC advances monotonically.
    - **Why D is incorrect**: Tor does not change host OS clocks.

## 25. `M12-Q025` (GOSI-OBJ-01 | intermediate)

How does `False Equivalence` degrade all-source intelligence briefings?

- **A**: Presenting one unverified anonymous rumor screenshot side-by-side with primary DNS/CT forensic logs as if both represent `'two sides of equal credibility'`.
- **B**: Using equal column widths in Markdown tables.
- **C**: Converting JPEG timestamps to UTC.
- **D**: Checking two distinct registrars.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Analysts must weight findings explicitly by source provenance and corroboration quality.

    - **Why B is incorrect**: Visual formatting does not affect weight if grades are shown.
    - **Why C is incorrect**: Good hygiene.
    - **Why D is incorrect**: Independent cross-checking improves rigor.

## 26. `M12-Q026` (GOSI-OBJ-03 | intermediate)

Suppose rare insider exfiltration occurs at prior `P(H) = 0.02` (`2%`). A DLP classifier flags it with Sensitivity `0.90` and False Positive Rate `0.05`. Using Bayes' theorem, what is `P(H|Flag)`?

- **A**: `~26.9%` (`0.018 / (0.018 + 0.049) = 0.2687`).
- **B**: `90.0%`.
- **C**: `95.0%`.
- **D**: `5.0%`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `0.90*0.02 = 0.018`; `0.05*0.98 = 0.049`; `0.018 / 0.067 = 0.2687` — showing why alerts require human triage!

    - **Why B is incorrect**: Confuses `P(Flag|H)` sensitivity with posterior `P(H|Flag)`.
    - **Why C is incorrect**: Spurious `1 - FPR` specificity confusion.
    - **Why D is incorrect**: Spurious FPR repetition.

## 27. `M12-Q027` (GOSI-OBJ-03 | intermediate)

Given `TP = 8`, `FP = 2`, `FN = 2`, `TN = 88` from a synthetic classification run, what are **Precision**, **Recall**, and **F1**?

- **A**: `Precision = 0.80`, `Recall = 0.80`, `F1 = 0.80`.
- **B**: `Precision = 0.90`, `Recall = 0.90`, `F1 = 0.90`.
- **C**: `Precision = 0.50`, `Recall = 0.80`, `F1 = 0.62`.
- **D**: `Precision = 0.88`, `Recall = 0.98`, `F1 = 0.93`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `Precision = 8/(8+2) = 0.80`; `Recall = 8/(8+2) = 0.80`; `F1 = 2*0.8*0.8/(0.8+0.8) = 0.80`.

    - **Why B is incorrect**: Arithmetic overestimates fraction.
    - **Why C is incorrect**: Misuses denominator.
    - **Why D is incorrect**: Confuses accuracy `(TP+TN)/N` with precision/recall.

## 28. `M12-Q028` (GOSI-OBJ-01 | intermediate)

In `LAB-12-03` (`osint-ach`), `H1` accumulates `0.0` weighted inconsistency while `H2` accumulates `4.5` (disconfirmed by E1 hash mismatch & E2 clean telemetry). What happens if someone duplicates E1 via circular blog post `E4` (`dependency_group: legacy_hash_dup`)?

- **A**: `osint-ach` sets `dependency_discounted: True` on `E4`, adding zero extra penalty so duplicated copies cannot artificially inflate ACH margins.
- **B**: `H2` penalty doubles to `9.0` silently.
- **C**: `osint-ach` rejects the file with error.
- **D**: `E3` turns into high reliability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Explicit dependency grouping keeps ACH immune to circular copy counting.

    - **Why B is incorrect**: Ignoring dependencies double-counts duplicate evidence.
    - **Why C is incorrect**: Handles `dependency_group` cleanly without crashing.
    - **Why D is incorrect**: Unrelated.

## 29. `M12-Q029` (GOSI-OBJ-05 | intermediate)

In `LAB-12-06`, Event `EVT-01` (`2026-12-01 14:30:00` assumed UTC) claims `precedes_event_id: EVT-02`, whose raw string reads `'Thu, 01 Dec 2026 09:00:00 -0500'`. What does `osint-timeline` reveal?

- **A**: `EVT-02` normalizes to `2026-12-01T14:00:00Z`, 30 minutes *before* `EVT-01`, triggering `contradictions_detected`!
- **B**: `09:00 -0500` converts to `04:00Z`.
- **C**: `EVT-01` always stays ahead because it came first in JSON.
- **D**: Timezones cannot be compared across RFC 2822 and ISO.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `09:00` Eastern (`UTC-5`) equals `14:00Z`, exposing a timezone-masked ordering contradiction automatically.

    - **Why B is incorrect**: Subtracted 5 hours instead of adding 5 hours to convert `-0500` -> `UTC`!
    - **Why C is incorrect**: Chronological reconstruction sorts normalized UTC instants, not input array position.
    - **Why D is incorrect**: Both parse cleanly into UTC.

## 30. `M12-Q030` (GOSI-OBJ-05 | intermediate)

Inspecting `LAB-12-05` (`osint-intel-graph`), `cdn-edge.test` connects `Northbridge_Tech` and `c2-mirror.test`, obtaining positive betweenness centrality (`> 0`). Which inference is **analytically UNJUSTIFIED**?

- **A**: Noting that `cdn-edge.test` links both entities structurally in collected logs.
- **B**: Concluding that `Northbridge_Tech` secretly operates `c2-mirror.test` solely from shared CDN path centrality.
- **C**: Exporting the provenance-backed subgraph for domain-specific CDN tenant checks.
- **D**: Recording `EV-M12-01` on every edge.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Commercial reverse proxies and CDNs sit on shortest paths across millions of unrelated tenants.

    - **Why A is incorrect**: Observed graph topology.
    - **Why C is incorrect**: Constructive next audit step.
    - **Why D is incorrect**: Good provenance hygiene.

## 31. `M12-Q031` (GOSI-OBJ-01 | intermediate)

A SOC receives two independent signals on Monday: a reliable enterprise firewall (`A`) alerts on unusual outbound traffic matching an improbable benign update signature (`5`), AND an unreliable gossip channel (`E`) posts valid configuration hashes corroborated by internal Git (`1`). How are these graded in Admiralty notation?

- **A**: Both equal `C3`.
- **B**: Firewall = `A5`; Forum post = `E1` — keeping historical source quality distinct from specific claim verification!
- **C**: Firewall = `E1`; Forum = `A5`.
- **D**: Disallow `E1` because E sources cannot ever report accurate info.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    `osint-source-eval` explicitly emits caveats explaining both `A4/5` and `D/E1–2` edge cases cleanly.

    - **Why A is incorrect**: Conceals decisive provenance differences.
    - **Why C is incorrect**: Grades reversed.
    - **Why D is incorrect**: Even poor historical sources occasionally publish corroborated truth.

## 32. `M12-Q032` (GOSI-OBJ-03 | intermediate)

Suppose Analyst A issues forecast probability `0.80` (`y = 1` happened) and `0.70` (`y = 0` did not happen). What is Analyst A's two-item mean **Brier score**?

- **A**: `0.265` (`((0.8-1)^2 + (0.7-0)^2) / 2 = (0.04 + 0.49)/2`).
- **B**: `0.040`.
- **C**: `0.750`.
- **D**: `0.100`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `(0.2^2 + 0.7^2) / 2 = 0.53 / 2 = 0.265`. Overconfident wrong forecasts incur steep quadratic penalties.

    - **Why B is incorrect**: Only counts squared error of item 1.
    - **Why C is incorrect**: Averages predictions without scoring ground truth.
    - **Why D is incorrect**: Incorrect arithmetic.

## 33. `M12-Q033` (GOSI-OBJ-01 | intermediate)

A financial M&A researcher examines `Horizon Energy Logistics` vs `Horizon Energy Partners`, noting a strong token Jaccard similarity (`0.67`), yet distinct state incorporation numbers (`DE-901` vs `TX-442`) and non-overlapping directors. In `osint-resolve`, what should happen?

- **A**: Penalty from distinct registration IDs prevents auto-merging; send to rejected or manual review rather than merging companies blindly.
- **B**: Force merge immediately because `0.67 > 0.5`.
- **C**: Delete `TX-442` from records.
- **D**: Assign 100% UBO ownership.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Asymmetric negative conflict penalties protect against corporate identity collisions.

    - **Why B is incorrect**: Token overlap alone fails corporate disambiguation.
    - **Why C is incorrect**: Violates non-destructive integrity.
    - **Why D is incorrect**: Namesake overlap implies zero equity tie.

## 34. `M12-Q034` (GOSI-OBJ-01 | intermediate)

Mid-investigation into a phishing cluster, senior leadership remarks `'Everyone already knows APT-Synth did this'` before ACH or telemetry checks finish. Which two biases threaten the team most immediately?

- **A**: Authority bias and Groupthink causing premature closure.
- **B**: Selection bias and clock drift.
- **C**: Precision vs recall conflict.
- **D**: UTF-8 normalization fallacy.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Senior assertions suppress skeptical counter-evidence unless neutralized by blind ACH reviews or Devil's Advocacy.

    - **Why B is incorrect**: Unrelated technical concepts.
    - **Why C is incorrect**: Classification tradeoff.
    - **Why D is incorrect**: Text encoding issue.

## 35. `M12-Q035` (GOSI-OBJ-01 | intermediate)

An analyst runs `.venv/bin/osint-ach case.json --markdown out.md` and sees `H2` lost on 1 inconsistent indicator (`I`) while `H1` has `0` inconsistencies. How should the analyst write the judgment?

- **A**: 'H1 is 100.0% mathematically proven.'
- **B**: 'Under current evidence, H1 is the least-disproven explanation; however, because H2 rests on a narrow sensitivity margin (1 indicator), targeted collection on EEI-04 is recommended to stabilize confidence.'
- **C**: 'Throw away the inconsistent evidence so H2 ties.'
- **D**: 'ACH score = 0 means zero probability.'

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Report least-disproven logic honestly along with single-evidence fragility and follow-up collection.

    - **Why A is incorrect**: False mathematical certainty.
    - **Why C is incorrect**: Manipulates evidence.
    - **Why D is incorrect**: `0` inconsistency score denotes zero *refutation*, NOT zero probability!

## 36. `M12-Q036` (GOSI-OBJ-01 | intermediate)

Two analysts investigate an identical raw file (`bad-update.zip` hash + domain `upd-example.test`). One produces a vendor patch recommendation (`IT Ops`) while the other produces an extortion hoax advisory (`Legal`). What drove the divergence?

- **A**: Different **Priority Intelligence Requirements (`PIRs`)** and consumer decisions tailored from the same factual foundation.
- **B**: One computed SHA-1 instead of SHA-256.
- **C**: Timezone drift reversed their spreadsheets.
- **D**: One bypassed SSL verification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Requirements dictate analytical framing, metrics, and recommendations even when raw source evidence overlaps.

    - **Why B is incorrect**: Same artifact identity.
    - **Why C is incorrect**: Unrelated.
    - **Why D is incorrect**: No bearing on product tailoring.

## 37. `M12-Q037` (GOSI-OBJ-06 | intermediate)

An organization sees a newly registered lookalike domain (`corp-sso-login.test`), a freshly issued Let's Encrypt certificate matching its name, and an identical cloned favicon within 2 hours. In I&W framing, what tier has triggered?

- **A**: Unrelated raw internet noise.
- **B**: High-priority **Warning Indicator (`Signpost cluster`)** demanding proactive brand/takedown notification and defensive auth hardening before broad phishing delivery.
- **C**: Confirmed physical office break-in.
- **D**: Stale 2017 archive telemetry.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Converging staged infrastructure signals cross defensive escalation thresholds ahead of widespread victim logins.

    - **Why A is incorrect**: Convergence across name + cert + favicon exceeds random collision.
    - **Why C is incorrect**: Digital infrastructure preparation, not physical intrusion.
    - **Why D is incorrect**: 2-hour registration timeline is active.

## 38. `M12-Q038` (GOSI-OBJ-03 | intermediate)

Running `.venv/bin/osint-bayes update --prior 0.05 --sensitivity 0.90 --fpr 0.01`, how does the positive **Likelihood Ratio (`LR+ = TPR / FPR`)** characterize the diagnostic strength of the test?

- **A**: `LR+ = 90.0` (strong positive diagnostic multiplier upgrading `0.05` prior odds sharply).
- **B**: `LR+ = 0.05`.
- **C**: `LR+ = 1.0` (zero diagnostic value).
- **D**: `LR+ = -0.89`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `0.90 / 0.01 = 90.0`; likelihood ratios measure diagnostic evidential multiplier cleanly independent of prior prevalence.

    - **Why B is incorrect**: Repeats prior instead of `TPR/FPR`.
    - **Why C is incorrect**: `LR=1` means `TPR == FPR` (useless coin flip).
    - **Why D is incorrect**: Likelihood ratios are strictly non-negative.

## 39. `M12-Q039` (GOSI-OBJ-01 | intermediate)

Why should analysts document **alternative explanations** (e.g., `'misconfigured contractor staging server'` vs `'hostile impersonation'`) when reviewing suspicious new subdomain `dev-portal-tmp.example.test`?

- **A**: Presenting competing benign and adversarial explanations reduces Confirmation & Attribution Bias and avoids alarming executives over routine DevOps tests.
- **B**: It disables ACH rankings.
- **C**: It deletes subdomain logs.
- **D**: It converts `C1` into `F6`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Benign administrative/contractor explanations frequently account for strange anomalies cleanly.

    - **Why B is incorrect**: Supports ACH hypothesis diversity cleanly.
    - **Why C is incorrect**: Audit records stay intact.
    - **Why D is incorrect**: Unrelated.

## 40. `M12-Q040` (GOSI-OBJ-05 | intermediate)

A social post shows an outdoor protest photo without EXIF metadata, captioned `'Happening Now — Dec 2026'`, yet shadows fall tightly under noon June greenery and trees bear full green leaves during a snowy December freeze. Which analytical domain catches this mismatch?

- **A**: Cross-domain temporal & environmental contradiction analysis (Module 07 + Module 12 timeline reconstruction).
- **B**: Only Brier calibration.
- **C**: CoinJoin UTXO clustering.
- **D**: PageRank damping adjustment.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correlating sun/season clues against claimed timestamps enforces cross-discipline verification.

    - **Why B is incorrect**: Forecast calibration metric.
    - **Why C is incorrect**: Blockchain heuristic.
    - **Why D is incorrect**: Graph metric.

## 41. `M12-Q041` (GOSI-OBJ-01 | advanced)

During an enterprise `Team A / Team B` SAT exercise over whether a data leak resulted from an insider or external API bug, why must both teams work from the **same verified frozen evidence bundle** before briefing decision-makers?

- **A**: Isolating competing interpretations on identical evidence ensures disagreements stem cleanly from differing causal weightings and assumptions rather than cherry-picked private datasets.
- **B**: Because SQLite crashes if two analysts query the same database file.
- **C**: Because ACH forbids more than 2 hypotheses.
- **D**: To force equal Brier scores.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Shared evidence ground-truth keeps debate intellectually honest and transparent.

    - **Why B is incorrect**: SQLite WAL handles concurrent readers effortlessly.
    - **Why C is incorrect**: ACH handles arbitrarily many mutually exclusive hypotheses.
    - **Why D is incorrect**: Independent judgment calibration varies.

## 42. `M12-Q042` (GOSI-OBJ-03 | advanced)

What fallacy arises when an analyst multiplies likelihood ratios `LR_1 * LR_2 * LR_3` sequentially across three evidence alerts that all trace back to the same underlying noisy vendor signature (**naive independence violation**)?

- **A**: Exponentially overconfident posterior probabilities driven by counting correlated dependent echoes as statistically independent updates.
- **B**: Exact conditional Bayesian convergence.
- **C**: Jaro-Winkler truncation.
- **D**: Proper edge-provenance weighting.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Conditional independence holds ONLY when separate sensors observe distinct causal artifacts; dependent circular alerts violate Naive Bayes updates catastrophically!

    - **Why B is incorrect**: Dependent duplication invalidates unadjusted multiplication.
    - **Why C is incorrect**: Unrelated.
    - **Why D is incorrect**: Proper weighting requires collapsing dependencies first.

## 43. `M12-Q043` (GOSI-OBJ-05 | advanced)

Why do unweighted undirected shortest paths fail to distinguish a high-confidence private certificate pin link (`Confidence: High`) from a tenuous domain-cohosting link (`Confidence: Low`) unless edge weights/types are queried carefully?

- **A**: Unweighted BFS treats every hop identically (`weight = 1`), masking weak transitive hops unless analysts filter/weight edges by relationship type and evidence confidence.
- **B**: BFS ignores directed edges in directed graphs too cleanly.
- **C**: Brandes betweenness only runs on trees.
- **D**: GraphML forbids confidence attributes.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Long chains passing through low-confidence shared hubs attenuate real-world transitive inference sharply.

    - **Why B is incorrect**: Out-adjacency respects direction when queried explicitly.
    - **Why C is incorrect**: Brandes runs cleanly on general connected/disconnected graphs.
    - **Why D is incorrect**: GraphML supports custom typed attributes cleanly.

## 44. `M12-Q044` (GOSI-OBJ-01 | advanced)

How does `osint-ach` handle an evidence row rated `II` (`Strongly Inconsistent`, high reliability) against Hypothesis `H2` versus two mild `C` matches on `H2`?

- **A**: High-reliability `II` adds `2.0 * 1.5 = 3.0` penalty against `H2`, prioritizing genuine falsification rather than rewarding speculative circumstantial `C` tallying.
- **B**: `C` matches cancel out `II` completely to `0`.
- **C**: ACH discards `II` rows automatically.
- **D**: Both sum into raw percentage probability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Because one firm physical/cryptographic contradiction refutes a narrative whereas ten coincidences never confirm it, inconsistency penalty summation prevents confirmatory illusion.

    - **Why B is incorrect**: Positive support never erases concrete refutation in ACH.
    - **Why C is incorrect**: Retains discriminating inconsistencies cleanly.
    - **Why D is incorrect**: Outputs ranked falsification penalty scores.

## 45. `M12-Q045` (GOSI-OBJ-04 | advanced)

During corporate entity resolution with `osint-resolve`, which algorithmic advantage does **multi-pass blocking** provide over all-pairs pairwise comparison as repositories grow from `100` to `100,000` records?

- **A**: Reduces candidate comparisons from intractable `O(N^2)` (`~5 billion pairs`) toward scalable `O(N log N)` / linear-bucketed lookups cleanly on a 4–8 GB laptop.
- **B**: Eliminates need for lowercase normalization.
- **C**: Forces Jaro-Winkler to equal exact equality.
- **D**: Auto-approves merges safely without human review.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Blocking keys (`exact email`, `domain`, `soundex/token prefix`) focus fuzzy scoring strictly inside plausible candidate buckets.

    - **Why B is incorrect**: Normalization remains essential prior to blocking.
    - **Why C is incorrect**: Fuzzy similarity stays soft inside buckets.
    - **Why D is incorrect**: Three-zone adjudication still preserves human approval.

## 46. `M12-Q046` (GOSI-OBJ-01 | advanced)

In `Narrative Fallacy` failure reviews, investigators weave disconnected coincidences—an employee attending a conference in City X, a vendor using CDN IP Y, and a Tuesday outage—into an elaborate espionage plot. What disciplined SAT immediately tests and dismantles this?

- **A**: Building an ACH matrix explicitly including Hypothesis `H_Null: Unrelated coincidental technical/operational events explained independently` tested against disconfirming evidence.
- **B**: Drawing thicker colored arrows on an unverified diagram.
- **C**: Lowering confidence to `'Probably Almost Possibly'`.
- **D**: Increasing monitor brightness.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Forcing explicit null/mundane hypotheses alongside sensational plots protects analytical objectivity.

    - **Why B is incorrect**: Visual bias reinforces weak stories.
    - **Why C is incorrect**: Uncalibrated jargon adds confusion.
    - **Why D is incorrect**: Irrelevant.

## 47. `M12-Q047` (GOSI-OBJ-06 | advanced)

A corporate CISO asks an OSINT lead to produce **quantitative financial loss probabilities** strictly from three qualitative `D5` forum screenshots claiming future attacks. What is the accurate response?

- **A**: Refuse to fabricate unsupported numerical certainty from poor qualitative gossip; report low-credibility uncorroborated claims (`D5`), outline internal defensive checks (`EEIs`), and frame uncertainties transparently.
- **B**: Guess `74.3%` loss risk using `osint-bayes` with invented sensitivity `0.99`.
- **C**: Treat `D5` = `D * 5 = 20%` probability.
- **D**: Recommend halting all company operations globally.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Refusing bogus math preserves leadership trust under ICD 203 standards.

    - **Why B is incorrect**: Garbage-in fabricated parameters yield deceptive numbers.
    - **Why C is incorrect**: Invalid ordinal-to-number fabrication.
    - **Why D is incorrect**: Disproportionate panic without validation.

## 48. `M12-Q048` (GOSI-OBJ-05 | advanced)

How does `Closeness Centrality` differ structurally from `Degree Centrality` when comparing nodes across disconnected components vs inside one connected component?

- **A**: Degree counts strictly immediate neighbors (`k`), whereas Closeness sums shortest path distances across reachable peers (`normalized by component reachability`), spotting nodes rapidly reaching wide subgraphs cleanly without failing on disconnected islands.
- **B**: Closeness only counts isolated zero-edge nodes.
- **C**: Degree requires Python NumPy.
- **D**: They are mathematically identical on all graphs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Notice our normalized Closeness formula handles disconnected OSINT components cleanly using Wasserman-Faust reachability scaling!

    - **Why B is incorrect**: Isolated nodes obtain 0.0 closeness.
    - **Why C is incorrect**: Runs in pure stdlib.
    - **Why D is incorrect**: Distinct local vs global reach metrics.

## 49. `M12-Q049` (GOSI-OBJ-01 | advanced)

Why should **Analytical Confidence** remain conceptually separate from **Likelihood/Probability** (`I assess with LOW confidence that an attack is EVEN-CHANCE / 50%`)?

- **A**: Because an analyst can have *High Confidence* in a *Low Probability* judgment (e.g., dense verified logs prove rare compromise unlikely) OR *Low Confidence* in a coin-flip uncertainty when intelligence gaps block visibility.
- **B**: Because both words mean identical concepts in dictionaries.
- **C**: To double report page counts.
- **D**: ICD 203 forbids discussing uncertainty.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Probability describes likelihood of an external world outcome; Confidence reflects weight, quality, and completeness of underlying intelligence.

    - **Why B is incorrect**: Distinct epistemological dimensions.
    - **Why C is incorrect**: Promotes conciseness and clarity.
    - **Why D is incorrect**: ICD 203 explicitly mandates transparent uncertainty communication.

## 50. `M12-Q050` (GOSI-OBJ-01 | advanced)

In a continuous all-source investigation loop (`12-12`), why does updating ACH evidence ratings after new internal telemetry arrives exemplify proper intelligence **Feedback & Reassessment**?

- **A**: Assessments stay living hypotheses tied dynamically to fresh evidence rather than frozen dogmas—when disconfirming evidence flips the leading hypothesis, intelligence adapts honestly.
- **B**: It erases audit history.
- **C**: It proves the original team cheated.
- **D**: It bypasses chain-of-custody hashing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Documented reassessment trails demonstrate disciplined scientific integrity across evolving incidents.

    - **Why B is incorrect**: Audit logs record revisions chronologically cleanly.
    - **Why C is incorrect**: Revising judgments upon new facts is a mark of excellence, not failure.
    - **Why D is incorrect**: Hashes preserve every snapshot cleanly.

