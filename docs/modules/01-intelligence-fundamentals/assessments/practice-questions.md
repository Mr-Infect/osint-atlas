# Module 01: Intelligence Fundamentals Assessment

Total verified original practice questions: **8**.
Run interactively via CLI: `.venv/bin/osint-exam --module 01 --count 10`.

## 1. `M01-Q001` (GOSI-OBJ-01 | beginner)

An analyst translates a foreign-language corporate filing into English and converts all dates into ISO 8601 UTC format. Which stage of the intelligence lifecycle is being executed?

- **A**: Planning and Direction
- **B**: Processing and Exploitation
- **C**: Dissemination and Integration
- **D**: Feedback and Reassessment

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Processing and Exploitation transforms raw collected data into usable, normalized formats (translation, parsing, UTC normalization, deduplication) prior to analysis.

    - **Why A is incorrect**: Planning and Direction defines intelligence requirements and collection scope before acquisition.
    - **Why C is incorrect**: Dissemination delivers finished intelligence products to consumers.
    - **Why D is incorrect**: Feedback and Reassessment evaluates consumer impact and identifies gaps after dissemination.

## 2. `M01-Q002` (GOSI-OBJ-01 | intermediate)

An anonymous social media account with zero prior posting history publishes a photograph of a public bridge flood. Satellite imagery and local municipal weather feeds corroborate the exact time and location. How should the initial social source claim be graded under the Admiralty Code?

- **A**: A1 — Completely reliable source, confirmed information.
- **B**: F2 — Source reliability cannot be judged, information probably true.
- **C**: E5 — Unreliable source, improbable information.
- **D**: B6 — Usually reliable source, truth cannot be judged.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    The Admiralty Code separates source track record (F: unknown reliability because it is a brand-new anonymous account) from claim credibility (2: probably true due to independent satellite and weather corroboration).

    - **Why A is incorrect**: An unknown anonymous account with zero track record cannot be graded A (completely reliable).
    - **Why C is incorrect**: Corroborated satellite and weather records contradict classifying the claim as improbable (5).
    - **Why D is incorrect**: Neither does the account have a 'usually reliable' history (B) nor is the claim unjudgeable (6).

## 3. `M01-Q003` (GOSI-OBJ-01 | intermediate)

Four public threat intelligence blogs all list IP 198.51.100.77 as belonging to the same threat group. On inspection, Blogs 2, 3, and 4 all cite Blog 1 as their sole reference. Which analytical error occurs if an analyst treats this as four independent confirmations?

- **A**: Circular reporting
- **B**: Survivorship bias
- **C**: Data minimization
- **D**: Cryptographic collision

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Circular reporting occurs when multiple secondary sources derive from a single unverified origin, creating a false illusion of independent corroboration.

    - **Why B is incorrect**: Survivorship bias focuses only on visible surviving samples while missing silent failures.
    - **Why C is incorrect**: Data minimization is a privacy practice of collecting only necessary attributes.
    - **Why D is incorrect**: Cryptographic collision occurs when two distinct inputs produce the same hash digest.

## 4. `M01-Q004` (GOSI-OBJ-01 | intermediate)

In Analysis of Competing Hypotheses (ACH), how should an analyst select the strongest surviving hypothesis?

- **A**: Select the hypothesis with the highest total count of Consistent (C) evidence cells.
- **B**: Select the hypothesis with the fewest Inconsistent (I) refutations against reliable evidence.
- **C**: Discard benign hypotheses first so only threat-actor hypotheses remain.
- **D**: Choose whichever hypothesis was proposed earliest in the investigation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    ACH relies on refutation: consistent evidence often fits many hypotheses simultaneously, whereas reliable inconsistent evidence eliminates invalid explanations.

    - **Why A is incorrect**: Counting Consistent (C) matches favors non-diagnostic evidence and reinforces confirmation bias.
    - **Why C is incorrect**: Omitting benign explanations violates ACH and inflates false attribution risk.
    - **Why D is incorrect**: Preferring the earliest hypothesis is anchoring bias.

## 5. `M01-Q005` (GOSI-OBJ-01 | beginner)

Which statement represents an observed FACT rather than an analytical INFERENCE?

- **A**: The registrant intentionally concealed their identity to run a fraud campaign.
- **B**: The domain's public RDAP record shows a registration date of 2026-02-11T08:00:00Z.
- **C**: Both websites were definitely built by the same developer.
- **D**: The hosting provider will ignore abuse notifications.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    An RDAP registration timestamp is directly observable and verifiable in a preserved record, whereas intent, common authorship, and future provider behavior are inferences.

    - **Why A is incorrect**: Inferring intent behind privacy redaction goes beyond direct observation.
    - **Why C is incorrect**: Claiming shared authorship requires inference across indicators and may have alternative explanations.
    - **Why D is incorrect**: Predicting future third-party behavior is an assessment/inference, not a directly observed fact.

## 6. `M01-Q006` (GOSI-OBJ-01 | intermediate)

Running `ach_scorer.py` outputs `[A1] E-02 (NON-DIAGNOSTIC): Both domains use Let's Encrypt TLS certificates`. Why is E-02 marked NON-DIAGNOSTIC?

- **A**: Let's Encrypt certificates are encrypted and cannot be read.
- **B**: The evidence received the same rating across every hypothesis in the matrix, so it cannot distinguish between them.
- **C**: Admiralty rating A1 means the evidence is invalid.
- **D**: The certificate expired before collection.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Evidence that is equally consistent with all competing hypotheses (common free CA usage across benign and malicious sites) provides zero diagnostic power to differentiate them.

    - **Why A is incorrect**: X.509 certificate metadata is public and readable in CT logs.
    - **Why C is incorrect**: A1 denotes completely reliable, confirmed evidence—high reliability does not automatically confer diagnosticity.
    - **Why D is incorrect**: Expiration status does not determine diagnosticity in an ACH matrix.

## 7. `M01-Q007` (GOSI-OBJ-01 | beginner)

Which intelligence discipline focuses specifically on imagery, terrain, and geographically referenced physical features?

- **A**: HUMINT
- **B**: SIGINT
- **C**: GEOINT
- **D**: MASINT

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    GEOINT (Geospatial Intelligence) analyzes imagery and geospatial reference data; public satellite imagery and OpenStreetMap analysis represent open-source overlaps.

    - **Why A is incorrect**: HUMINT derives intelligence from human interpersonal sources.
    - **Why B is incorrect**: SIGINT derives intelligence from electronic signals interception.
    - **Why D is incorrect**: MASINT involves technical measurement and signature phenomena (radar, acoustic, nuclear).

## 8. `M01-Q008` (GOSI-OBJ-01 | intermediate)

After seeing one dramatic ransomware news headline that morning, an analyst immediately attributes an unrelated vendor outage to that ransomware group before checking status pages or DNS records. Which cognitive bias is illustrated?

- **A**: Availability bias
- **B**: Circular reporting
- **C**: Collection sprawl
- **D**: Data minimization

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Availability bias causes analysts to overweight vivid, recently recalled events when estimating likelihood instead of evaluating base rates and primary evidence.

    - **Why B is incorrect**: Circular reporting involves multiple secondary outlets echoing one unverified origin.
    - **Why C is incorrect**: Collection sprawl is collecting excessive unrelated data due to weak scoping.
    - **Why D is incorrect**: Data minimization is deliberately restricting collection to necessary attributes.

