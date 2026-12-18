# HR-INT Specialization Assessment (Human Rights and Humanitarian Intelligence)

Total verified original practice questions: **30**.
Run interactively via CLI: `.venv/bin/osint-exam --module SPEC-HR-INT --count 10`.

## 1. `SPEC-HR-INT-Q001` (SPEC-HR-INT | beginner)

[HR-INT Foundation #1] What international open-source methodology standardizes digital evidence capture, SHA-256 chain of custody, and witness safety for accountability investigations?

- **A**: OHCHR & UC Berkeley Human Rights Center Berkeley Protocol on Digital Open Source Investigations.
- **B**: FIRST EPSS 30-Day Exploitation Score.
- **C**: RFC 6962 Certificate Transparency Protocol.
- **D**: IEEE 802.11 Beacon Frame Standard.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): OHCHR & UC Berkeley Human Rights Center Berkeley Protocol on Digital Open Source Investigations. [HRINT-01].

    - **Why B is incorrect**: Incorrect: 'FIRST EPSS 30-Day Exploitation Score.' conflicts with HR-INT standards (HRINT-01).
    - **Why C is incorrect**: Incorrect: 'RFC 6962 Certificate Transparency Protocol.' conflicts with HR-INT standards (HRINT-01).
    - **Why D is incorrect**: Incorrect: 'IEEE 802.11 Beacon Frame Standard.' conflicts with HR-INT standards (HRINT-01).

## 2. `SPEC-HR-INT-Q002` (SPEC-HR-INT | beginner)

[HR-INT Foundation #2] Why must analysts apply data minimization and PII/coordinate redaction before publishing human rights incident summaries?

- **A**: Redaction compresses JPEG files to smaller byte sizes.
- **B**: Publishing unredacted phone numbers, precise shelter coordinates, or witness handles risks retaliation against vulnerable sources.
- **C**: Coordinates leak private GnuPG passphrases.
- **D**: OHCHR mandates deleting original SHA-256 manifests.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Publishing unredacted phone numbers, precise shelter coordinates, or witness handles risks retaliation against vulnerable sources. [HRINT-02].

    - **Why A is incorrect**: Incorrect: 'Redaction compresses JPEG files to smaller byte sizes.' conflicts with HR-INT standards (HRINT-02).
    - **Why C is incorrect**: Incorrect: 'Coordinates leak private GnuPG passphrases.' conflicts with HR-INT standards (HRINT-02).
    - **Why D is incorrect**: Incorrect: 'OHCHR mandates deleting original SHA-256 manifests.' conflicts with HR-INT standards (HRINT-02).

## 3. `SPEC-HR-INT-Q003` (SPEC-HR-INT | beginner)

[HR-INT Foundation #3] When a humanitarian incident video surfaces on two social channels with conflicting timestamps, what establishes earliest provenance?

- **A**: Chose whichever repost received more likes.
- **B**: Extract EXIF software field and treat it as judicial proof.
- **C**: Reverse-search publication logs paired with astronomical shadow azimuth, weather archives, and intact container metadata—NOT post labels alone.
- **D**: Run automatic emotion sentiment classification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Reverse-search publication logs paired with astronomical shadow azimuth, weather archives, and intact container metadata—NOT post labels alone. [HRINT-03].

    - **Why A is incorrect**: Incorrect: 'Chose whichever repost received more likes.' conflicts with HR-INT standards (HRINT-03).
    - **Why B is incorrect**: Incorrect: 'Extract EXIF software field and treat it as judicial proof.' conflicts with HR-INT standards (HRINT-03).
    - **Why D is incorrect**: Incorrect: 'Run automatic emotion sentiment classification.' conflicts with HR-INT standards (HRINT-03).

## 4. `SPEC-HR-INT-Q004` (SPEC-HR-INT | beginner)

[HR-INT Foundation #4] What strict operational restriction governs `HR-INT` geospatial imagery analysis inside OSINT-ATLAS?

- **A**: Ban reading public UNOSAT and Copernicus damage reports.
- **B**: Disable coordinate normalization globally.
- **C**: Forbid SHA-256 manifest generation.
- **D**: Historical civilian disaster/infrastructure documentation ONLY; zero live tactical military targeting or shelter coordinate leaks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Historical civilian disaster/infrastructure documentation ONLY; zero live tactical military targeting or shelter coordinate leaks. [HRINT-04].

    - **Why A is incorrect**: Incorrect: 'Ban reading public UNOSAT and Copernicus damage reports.' conflicts with HR-INT standards (HRINT-04).
    - **Why B is incorrect**: Incorrect: 'Disable coordinate normalization globally.' conflicts with HR-INT standards (HRINT-04).
    - **Why C is incorrect**: Incorrect: 'Forbid SHA-256 manifest generation.' conflicts with HR-INT standards (HRINT-04).

## 5. `SPEC-HR-INT-Q005` (SPEC-HR-INT | beginner)

[HR-INT Foundation #5] What does 'informed consent' require when receiving citizen-submitted open-source documentation safely?

- **A**: Explicit explanation of publication scope, irreversible public persistence risks, and safe opt-out/redaction choices.
- **B**: Uploading unblurred witness videos immediately.
- **C**: Auto-translating testimonies without preserving raw originals.
- **D**: Publishing unverified rumors under urgent breaking tags.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Explicit explanation of publication scope, irreversible public persistence risks, and safe opt-out/redaction choices. [HRINT-05].

    - **Why B is incorrect**: Incorrect: 'Uploading unblurred witness videos immediately.' conflicts with HR-INT standards (HRINT-05).
    - **Why C is incorrect**: Incorrect: 'Auto-translating testimonies without preserving raw originals.' conflicts with HR-INT standards (HRINT-05).
    - **Why D is incorrect**: Incorrect: 'Publishing unverified rumors under urgent breaking tags.' conflicts with HR-INT standards (HRINT-05).

## 6. `SPEC-HR-INT-Q006` (SPEC-HR-INT | beginner)

[HR-INT Foundation #6] Why distinguish educational OSINT interpretation from formal legal/IHL findings in humanitarian reports?

- **A**: Reports must exclude timestamped open-source links.
- **B**: Analysts verify technical provenance, time, and location accurately; qualified legal bodies adjudicate legal qualification and accountability.
- **C**: Analytical confidence substitutes for treaty ratification.
- **D**: Berkeley Protocol bans probability language.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Analysts verify technical provenance, time, and location accurately; qualified legal bodies adjudicate legal qualification and accountability. [HRINT-06].

    - **Why A is incorrect**: Incorrect: 'Reports must exclude timestamped open-source links.' conflicts with HR-INT standards (HRINT-06).
    - **Why C is incorrect**: Incorrect: 'Analytical confidence substitutes for treaty ratification.' conflicts with HR-INT standards (HRINT-06).
    - **Why D is incorrect**: Incorrect: 'Berkeley Protocol bans probability language.' conflicts with HR-INT standards (HRINT-06).

## 7. `SPEC-HR-INT-Q007` (SPEC-HR-INT | intermediate)

[HR-INT Technical #7] Analyzing telemetry for `HRINT-02`: which utility masks sensitive phone numbers, email addresses, and high-precision GPS tuples cleanly inside Workbench?

- **A**: `techint_analyze_synthetic_iq`.
- **B**: `dfir_inspect_magic_bytes`.
- **C**: `hrint_redact_sensitive_text` (`workspaces.py`).
- **D**: `cyber_prioritize_vulnerability`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): `hrint_redact_sensitive_text` (`workspaces.py`). [HRINT-02].

    - **Why A is incorrect**: Incorrect: '`techint_analyze_synthetic_iq`.' conflicts with HR-INT standards (HRINT-02).
    - **Why B is incorrect**: Incorrect: '`dfir_inspect_magic_bytes`.' conflicts with HR-INT standards (HRINT-02).
    - **Why D is incorrect**: Incorrect: '`cyber_prioritize_vulnerability`.' conflicts with HR-INT standards (HRINT-02).

## 8. `SPEC-HR-INT-Q008` (SPEC-HR-INT | intermediate)

[HR-INT Technical #8] Analyzing telemetry for `HRINT-03`: what hazard arises when journalists re-upload eyewitness footage after transcoding on messaging apps?

- **A**: Hash verification succeeds against raw camera bytes identically.
- **B**: Optical NDVI reflects concrete structure changes.
- **C**: C2PA certificates auto-sign stripped MP4 streams.
- **D**: Platform re-encoding strips original EXIF camera fields and replaces container creation dates with re-upload UTC.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Platform re-encoding strips original EXIF camera fields and replaces container creation dates with re-upload UTC. [HRINT-03].

    - **Why A is incorrect**: Incorrect: 'Hash verification succeeds against raw camera bytes identically.' conflicts with HR-INT standards (HRINT-03).
    - **Why B is incorrect**: Incorrect: 'Optical NDVI reflects concrete structure changes.' conflicts with HR-INT standards (HRINT-03).
    - **Why C is incorrect**: Incorrect: 'C2PA certificates auto-sign stripped MP4 streams.' conflicts with HR-INT standards (HRINT-03).

## 9. `SPEC-HR-INT-Q009` (SPEC-HR-INT | intermediate)

[HR-INT Technical #9] Analyzing telemetry for `HRINT-05`: when analysts uncover acute trauma-inducing or severe danger material exceeding internal scope, what step takes precedence?

- **A**: Follow referral escalation to qualified specialist investigators and apply trauma-informed data-handling limits.
- **B**: Distribute raw unblurred copies widely for crowdsourcing.
- **C**: Feed private citizen interviews directly to remote SaaS APIs.
- **D**: Ignore consent records to preserve velocity.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Follow referral escalation to qualified specialist investigators and apply trauma-informed data-handling limits. [HRINT-05].

    - **Why B is incorrect**: Incorrect: 'Distribute raw unblurred copies widely for crowdsourcing.' conflicts with HR-INT standards (HRINT-05).
    - **Why C is incorrect**: Incorrect: 'Feed private citizen interviews directly to remote SaaS APIs.' conflicts with HR-INT standards (HRINT-05).
    - **Why D is incorrect**: Incorrect: 'Ignore consent records to preserve velocity.' conflicts with HR-INT standards (HRINT-05).

## 10. `SPEC-HR-INT-Q010` (SPEC-HR-INT | intermediate)

[HR-INT Technical #10] Analyzing telemetry for `HRINT-04`: why combine historical UNOSAT damage layers with multiple public pre/post optical views cleanly?

- **A**: Sentinel-2 measures building occupancy counts accurately.
- **B**: Cloud cover, viewing angle parallax, and post-event debris shadows cause misinterpretation in isolated single frames.
- **C**: Historical imagery automatically predicts future floods.
- **D**: ODbL vector tiles bypass geodetic datum conversion.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Cloud cover, viewing angle parallax, and post-event debris shadows cause misinterpretation in isolated single frames. [HRINT-04].

    - **Why A is incorrect**: Incorrect: 'Sentinel-2 measures building occupancy counts accurately.' conflicts with HR-INT standards (HRINT-04).
    - **Why C is incorrect**: Incorrect: 'Historical imagery automatically predicts future floods.' conflicts with HR-INT standards (HRINT-04).
    - **Why D is incorrect**: Incorrect: 'ODbL vector tiles bypass geodetic datum conversion.' conflicts with HR-INT standards (HRINT-04).

## 11. `SPEC-HR-INT-Q011` (SPEC-HR-INT | intermediate)

[HR-INT Technical #11] Analyzing telemetry for `HRINT-01`: what international open-source methodology standardizes digital evidence capture, SHA-256 chain of custody, and witness safety for accountability investigations?

- **A**: FIRST EPSS 30-Day Exploitation Score.
- **B**: RFC 6962 Certificate Transparency Protocol.
- **C**: OHCHR & UC Berkeley Human Rights Center Berkeley Protocol on Digital Open Source Investigations.
- **D**: IEEE 802.11 Beacon Frame Standard.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): OHCHR & UC Berkeley Human Rights Center Berkeley Protocol on Digital Open Source Investigations. [HRINT-01].

    - **Why A is incorrect**: Incorrect: 'FIRST EPSS 30-Day Exploitation Score.' conflicts with HR-INT standards (HRINT-01).
    - **Why B is incorrect**: Incorrect: 'RFC 6962 Certificate Transparency Protocol.' conflicts with HR-INT standards (HRINT-01).
    - **Why D is incorrect**: Incorrect: 'IEEE 802.11 Beacon Frame Standard.' conflicts with HR-INT standards (HRINT-01).

## 12. `SPEC-HR-INT-Q012` (SPEC-HR-INT | intermediate)

[HR-INT Technical #12] Analyzing telemetry for `HRINT-02`: why must analysts apply data minimization and PII/coordinate redaction before publishing human rights incident summaries?

- **A**: Redaction compresses JPEG files to smaller byte sizes.
- **B**: Coordinates leak private GnuPG passphrases.
- **C**: OHCHR mandates deleting original SHA-256 manifests.
- **D**: Publishing unredacted phone numbers, precise shelter coordinates, or witness handles risks retaliation against vulnerable sources.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Publishing unredacted phone numbers, precise shelter coordinates, or witness handles risks retaliation against vulnerable sources. [HRINT-02].

    - **Why A is incorrect**: Incorrect: 'Redaction compresses JPEG files to smaller byte sizes.' conflicts with HR-INT standards (HRINT-02).
    - **Why B is incorrect**: Incorrect: 'Coordinates leak private GnuPG passphrases.' conflicts with HR-INT standards (HRINT-02).
    - **Why C is incorrect**: Incorrect: 'OHCHR mandates deleting original SHA-256 manifests.' conflicts with HR-INT standards (HRINT-02).

## 13. `SPEC-HR-INT-Q013` (SPEC-HR-INT | intermediate)

[HR-INT Technical #13] Analyzing telemetry for `HRINT-03`: when a humanitarian incident video surfaces on two social channels with conflicting timestamps, what establishes earliest provenance?

- **A**: Reverse-search publication logs paired with astronomical shadow azimuth, weather archives, and intact container metadata—NOT post labels alone.
- **B**: Chose whichever repost received more likes.
- **C**: Extract EXIF software field and treat it as judicial proof.
- **D**: Run automatic emotion sentiment classification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Reverse-search publication logs paired with astronomical shadow azimuth, weather archives, and intact container metadata—NOT post labels alone. [HRINT-03].

    - **Why B is incorrect**: Incorrect: 'Chose whichever repost received more likes.' conflicts with HR-INT standards (HRINT-03).
    - **Why C is incorrect**: Incorrect: 'Extract EXIF software field and treat it as judicial proof.' conflicts with HR-INT standards (HRINT-03).
    - **Why D is incorrect**: Incorrect: 'Run automatic emotion sentiment classification.' conflicts with HR-INT standards (HRINT-03).

## 14. `SPEC-HR-INT-Q014` (SPEC-HR-INT | intermediate)

[HR-INT Technical #14] Analyzing telemetry for `HRINT-04`: what strict operational restriction governs `HR-INT` geospatial imagery analysis inside OSINT-ATLAS?

- **A**: Ban reading public UNOSAT and Copernicus damage reports.
- **B**: Historical civilian disaster/infrastructure documentation ONLY; zero live tactical military targeting or shelter coordinate leaks.
- **C**: Disable coordinate normalization globally.
- **D**: Forbid SHA-256 manifest generation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Historical civilian disaster/infrastructure documentation ONLY; zero live tactical military targeting or shelter coordinate leaks. [HRINT-04].

    - **Why A is incorrect**: Incorrect: 'Ban reading public UNOSAT and Copernicus damage reports.' conflicts with HR-INT standards (HRINT-04).
    - **Why C is incorrect**: Incorrect: 'Disable coordinate normalization globally.' conflicts with HR-INT standards (HRINT-04).
    - **Why D is incorrect**: Incorrect: 'Forbid SHA-256 manifest generation.' conflicts with HR-INT standards (HRINT-04).

## 15. `SPEC-HR-INT-Q015` (SPEC-HR-INT | intermediate)

[HR-INT Technical #15] Analyzing telemetry for `HRINT-05`: what does 'informed consent' require when receiving citizen-submitted open-source documentation safely?

- **A**: Uploading unblurred witness videos immediately.
- **B**: Auto-translating testimonies without preserving raw originals.
- **C**: Explicit explanation of publication scope, irreversible public persistence risks, and safe opt-out/redaction choices.
- **D**: Publishing unverified rumors under urgent breaking tags.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Explicit explanation of publication scope, irreversible public persistence risks, and safe opt-out/redaction choices. [HRINT-05].

    - **Why A is incorrect**: Incorrect: 'Uploading unblurred witness videos immediately.' conflicts with HR-INT standards (HRINT-05).
    - **Why B is incorrect**: Incorrect: 'Auto-translating testimonies without preserving raw originals.' conflicts with HR-INT standards (HRINT-05).
    - **Why D is incorrect**: Incorrect: 'Publishing unverified rumors under urgent breaking tags.' conflicts with HR-INT standards (HRINT-05).

## 16. `SPEC-HR-INT-Q016` (SPEC-HR-INT | intermediate)

[HR-INT Case Scenario #16] During a live fictional audit referencing `HRINT-06`: why distinguish educational OSINT interpretation from formal legal/IHL findings in humanitarian reports?

- **A**: Reports must exclude timestamped open-source links.
- **B**: Analytical confidence substitutes for treaty ratification.
- **C**: Berkeley Protocol bans probability language.
- **D**: Analysts verify technical provenance, time, and location accurately; qualified legal bodies adjudicate legal qualification and accountability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Analysts verify technical provenance, time, and location accurately; qualified legal bodies adjudicate legal qualification and accountability. [HRINT-06].

    - **Why A is incorrect**: Incorrect: 'Reports must exclude timestamped open-source links.' conflicts with HR-INT standards (HRINT-06).
    - **Why B is incorrect**: Incorrect: 'Analytical confidence substitutes for treaty ratification.' conflicts with HR-INT standards (HRINT-06).
    - **Why C is incorrect**: Incorrect: 'Berkeley Protocol bans probability language.' conflicts with HR-INT standards (HRINT-06).

## 17. `SPEC-HR-INT-Q017` (SPEC-HR-INT | intermediate)

[HR-INT Case Scenario #17] During a live fictional audit referencing `HRINT-02`: which utility masks sensitive phone numbers, email addresses, and high-precision GPS tuples cleanly inside Workbench?

- **A**: `hrint_redact_sensitive_text` (`workspaces.py`).
- **B**: `techint_analyze_synthetic_iq`.
- **C**: `dfir_inspect_magic_bytes`.
- **D**: `cyber_prioritize_vulnerability`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): `hrint_redact_sensitive_text` (`workspaces.py`). [HRINT-02].

    - **Why B is incorrect**: Incorrect: '`techint_analyze_synthetic_iq`.' conflicts with HR-INT standards (HRINT-02).
    - **Why C is incorrect**: Incorrect: '`dfir_inspect_magic_bytes`.' conflicts with HR-INT standards (HRINT-02).
    - **Why D is incorrect**: Incorrect: '`cyber_prioritize_vulnerability`.' conflicts with HR-INT standards (HRINT-02).

## 18. `SPEC-HR-INT-Q018` (SPEC-HR-INT | intermediate)

[HR-INT Case Scenario #18] During a live fictional audit referencing `HRINT-03`: what hazard arises when journalists re-upload eyewitness footage after transcoding on messaging apps?

- **A**: Hash verification succeeds against raw camera bytes identically.
- **B**: Platform re-encoding strips original EXIF camera fields and replaces container creation dates with re-upload UTC.
- **C**: Optical NDVI reflects concrete structure changes.
- **D**: C2PA certificates auto-sign stripped MP4 streams.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Platform re-encoding strips original EXIF camera fields and replaces container creation dates with re-upload UTC. [HRINT-03].

    - **Why A is incorrect**: Incorrect: 'Hash verification succeeds against raw camera bytes identically.' conflicts with HR-INT standards (HRINT-03).
    - **Why C is incorrect**: Incorrect: 'Optical NDVI reflects concrete structure changes.' conflicts with HR-INT standards (HRINT-03).
    - **Why D is incorrect**: Incorrect: 'C2PA certificates auto-sign stripped MP4 streams.' conflicts with HR-INT standards (HRINT-03).

## 19. `SPEC-HR-INT-Q019` (SPEC-HR-INT | intermediate)

[HR-INT Case Scenario #19] During a live fictional audit referencing `HRINT-05`: when analysts uncover acute trauma-inducing or severe danger material exceeding internal scope, what step takes precedence?

- **A**: Distribute raw unblurred copies widely for crowdsourcing.
- **B**: Feed private citizen interviews directly to remote SaaS APIs.
- **C**: Follow referral escalation to qualified specialist investigators and apply trauma-informed data-handling limits.
- **D**: Ignore consent records to preserve velocity.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Follow referral escalation to qualified specialist investigators and apply trauma-informed data-handling limits. [HRINT-05].

    - **Why A is incorrect**: Incorrect: 'Distribute raw unblurred copies widely for crowdsourcing.' conflicts with HR-INT standards (HRINT-05).
    - **Why B is incorrect**: Incorrect: 'Feed private citizen interviews directly to remote SaaS APIs.' conflicts with HR-INT standards (HRINT-05).
    - **Why D is incorrect**: Incorrect: 'Ignore consent records to preserve velocity.' conflicts with HR-INT standards (HRINT-05).

## 20. `SPEC-HR-INT-Q020` (SPEC-HR-INT | intermediate)

[HR-INT Case Scenario #20] During a live fictional audit referencing `HRINT-04`: why combine historical UNOSAT damage layers with multiple public pre/post optical views cleanly?

- **A**: Sentinel-2 measures building occupancy counts accurately.
- **B**: Historical imagery automatically predicts future floods.
- **C**: ODbL vector tiles bypass geodetic datum conversion.
- **D**: Cloud cover, viewing angle parallax, and post-event debris shadows cause misinterpretation in isolated single frames.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Cloud cover, viewing angle parallax, and post-event debris shadows cause misinterpretation in isolated single frames. [HRINT-04].

    - **Why A is incorrect**: Incorrect: 'Sentinel-2 measures building occupancy counts accurately.' conflicts with HR-INT standards (HRINT-04).
    - **Why B is incorrect**: Incorrect: 'Historical imagery automatically predicts future floods.' conflicts with HR-INT standards (HRINT-04).
    - **Why C is incorrect**: Incorrect: 'ODbL vector tiles bypass geodetic datum conversion.' conflicts with HR-INT standards (HRINT-04).

## 21. `SPEC-HR-INT-Q021` (SPEC-HR-INT | intermediate)

[HR-INT Case Scenario #21] During a live fictional audit referencing `HRINT-01`: what international open-source methodology standardizes digital evidence capture, SHA-256 chain of custody, and witness safety for accountability investigations?

- **A**: OHCHR & UC Berkeley Human Rights Center Berkeley Protocol on Digital Open Source Investigations.
- **B**: FIRST EPSS 30-Day Exploitation Score.
- **C**: RFC 6962 Certificate Transparency Protocol.
- **D**: IEEE 802.11 Beacon Frame Standard.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): OHCHR & UC Berkeley Human Rights Center Berkeley Protocol on Digital Open Source Investigations. [HRINT-01].

    - **Why B is incorrect**: Incorrect: 'FIRST EPSS 30-Day Exploitation Score.' conflicts with HR-INT standards (HRINT-01).
    - **Why C is incorrect**: Incorrect: 'RFC 6962 Certificate Transparency Protocol.' conflicts with HR-INT standards (HRINT-01).
    - **Why D is incorrect**: Incorrect: 'IEEE 802.11 Beacon Frame Standard.' conflicts with HR-INT standards (HRINT-01).

## 22. `SPEC-HR-INT-Q022` (SPEC-HR-INT | intermediate)

[HR-INT Case Scenario #22] During a live fictional audit referencing `HRINT-02`: why must analysts apply data minimization and PII/coordinate redaction before publishing human rights incident summaries?

- **A**: Redaction compresses JPEG files to smaller byte sizes.
- **B**: Publishing unredacted phone numbers, precise shelter coordinates, or witness handles risks retaliation against vulnerable sources.
- **C**: Coordinates leak private GnuPG passphrases.
- **D**: OHCHR mandates deleting original SHA-256 manifests.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Publishing unredacted phone numbers, precise shelter coordinates, or witness handles risks retaliation against vulnerable sources. [HRINT-02].

    - **Why A is incorrect**: Incorrect: 'Redaction compresses JPEG files to smaller byte sizes.' conflicts with HR-INT standards (HRINT-02).
    - **Why C is incorrect**: Incorrect: 'Coordinates leak private GnuPG passphrases.' conflicts with HR-INT standards (HRINT-02).
    - **Why D is incorrect**: Incorrect: 'OHCHR mandates deleting original SHA-256 manifests.' conflicts with HR-INT standards (HRINT-02).

## 23. `SPEC-HR-INT-Q023` (SPEC-HR-INT | intermediate)

[HR-INT Case Scenario #23] During a live fictional audit referencing `HRINT-03`: when a humanitarian incident video surfaces on two social channels with conflicting timestamps, what establishes earliest provenance?

- **A**: Chose whichever repost received more likes.
- **B**: Extract EXIF software field and treat it as judicial proof.
- **C**: Reverse-search publication logs paired with astronomical shadow azimuth, weather archives, and intact container metadata—NOT post labels alone.
- **D**: Run automatic emotion sentiment classification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Reverse-search publication logs paired with astronomical shadow azimuth, weather archives, and intact container metadata—NOT post labels alone. [HRINT-03].

    - **Why A is incorrect**: Incorrect: 'Chose whichever repost received more likes.' conflicts with HR-INT standards (HRINT-03).
    - **Why B is incorrect**: Incorrect: 'Extract EXIF software field and treat it as judicial proof.' conflicts with HR-INT standards (HRINT-03).
    - **Why D is incorrect**: Incorrect: 'Run automatic emotion sentiment classification.' conflicts with HR-INT standards (HRINT-03).

## 24. `SPEC-HR-INT-Q024` (SPEC-HR-INT | intermediate)

[HR-INT Case Scenario #24] During a live fictional audit referencing `HRINT-04`: what strict operational restriction governs `HR-INT` geospatial imagery analysis inside OSINT-ATLAS?

- **A**: Ban reading public UNOSAT and Copernicus damage reports.
- **B**: Disable coordinate normalization globally.
- **C**: Forbid SHA-256 manifest generation.
- **D**: Historical civilian disaster/infrastructure documentation ONLY; zero live tactical military targeting or shelter coordinate leaks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Historical civilian disaster/infrastructure documentation ONLY; zero live tactical military targeting or shelter coordinate leaks. [HRINT-04].

    - **Why A is incorrect**: Incorrect: 'Ban reading public UNOSAT and Copernicus damage reports.' conflicts with HR-INT standards (HRINT-04).
    - **Why B is incorrect**: Incorrect: 'Disable coordinate normalization globally.' conflicts with HR-INT standards (HRINT-04).
    - **Why C is incorrect**: Incorrect: 'Forbid SHA-256 manifest generation.' conflicts with HR-INT standards (HRINT-04).

## 25. `SPEC-HR-INT-Q025` (SPEC-HR-INT | advanced)

[HR-INT Advanced Judgment #25] Resolving ambiguous evidence under `HRINT-05`: what does 'informed consent' require when receiving citizen-submitted open-source documentation safely?

- **A**: Explicit explanation of publication scope, irreversible public persistence risks, and safe opt-out/redaction choices.
- **B**: Uploading unblurred witness videos immediately.
- **C**: Auto-translating testimonies without preserving raw originals.
- **D**: Publishing unverified rumors under urgent breaking tags.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Explicit explanation of publication scope, irreversible public persistence risks, and safe opt-out/redaction choices. [HRINT-05].

    - **Why B is incorrect**: Incorrect: 'Uploading unblurred witness videos immediately.' conflicts with HR-INT standards (HRINT-05).
    - **Why C is incorrect**: Incorrect: 'Auto-translating testimonies without preserving raw originals.' conflicts with HR-INT standards (HRINT-05).
    - **Why D is incorrect**: Incorrect: 'Publishing unverified rumors under urgent breaking tags.' conflicts with HR-INT standards (HRINT-05).

## 26. `SPEC-HR-INT-Q026` (SPEC-HR-INT | advanced)

[HR-INT Advanced Judgment #26] Resolving ambiguous evidence under `HRINT-06`: why distinguish educational OSINT interpretation from formal legal/IHL findings in humanitarian reports?

- **A**: Reports must exclude timestamped open-source links.
- **B**: Analysts verify technical provenance, time, and location accurately; qualified legal bodies adjudicate legal qualification and accountability.
- **C**: Analytical confidence substitutes for treaty ratification.
- **D**: Berkeley Protocol bans probability language.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Analysts verify technical provenance, time, and location accurately; qualified legal bodies adjudicate legal qualification and accountability. [HRINT-06].

    - **Why A is incorrect**: Incorrect: 'Reports must exclude timestamped open-source links.' conflicts with HR-INT standards (HRINT-06).
    - **Why C is incorrect**: Incorrect: 'Analytical confidence substitutes for treaty ratification.' conflicts with HR-INT standards (HRINT-06).
    - **Why D is incorrect**: Incorrect: 'Berkeley Protocol bans probability language.' conflicts with HR-INT standards (HRINT-06).

## 27. `SPEC-HR-INT-Q027` (SPEC-HR-INT | advanced)

[HR-INT Advanced Judgment #27] Resolving ambiguous evidence under `HRINT-02`: which utility masks sensitive phone numbers, email addresses, and high-precision GPS tuples cleanly inside Workbench?

- **A**: `techint_analyze_synthetic_iq`.
- **B**: `dfir_inspect_magic_bytes`.
- **C**: `hrint_redact_sensitive_text` (`workspaces.py`).
- **D**: `cyber_prioritize_vulnerability`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): `hrint_redact_sensitive_text` (`workspaces.py`). [HRINT-02].

    - **Why A is incorrect**: Incorrect: '`techint_analyze_synthetic_iq`.' conflicts with HR-INT standards (HRINT-02).
    - **Why B is incorrect**: Incorrect: '`dfir_inspect_magic_bytes`.' conflicts with HR-INT standards (HRINT-02).
    - **Why D is incorrect**: Incorrect: '`cyber_prioritize_vulnerability`.' conflicts with HR-INT standards (HRINT-02).

## 28. `SPEC-HR-INT-Q028` (SPEC-HR-INT | advanced)

[HR-INT Advanced Judgment #28] Resolving ambiguous evidence under `HRINT-03`: what hazard arises when journalists re-upload eyewitness footage after transcoding on messaging apps?

- **A**: Hash verification succeeds against raw camera bytes identically.
- **B**: Optical NDVI reflects concrete structure changes.
- **C**: C2PA certificates auto-sign stripped MP4 streams.
- **D**: Platform re-encoding strips original EXIF camera fields and replaces container creation dates with re-upload UTC.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Platform re-encoding strips original EXIF camera fields and replaces container creation dates with re-upload UTC. [HRINT-03].

    - **Why A is incorrect**: Incorrect: 'Hash verification succeeds against raw camera bytes identically.' conflicts with HR-INT standards (HRINT-03).
    - **Why B is incorrect**: Incorrect: 'Optical NDVI reflects concrete structure changes.' conflicts with HR-INT standards (HRINT-03).
    - **Why C is incorrect**: Incorrect: 'C2PA certificates auto-sign stripped MP4 streams.' conflicts with HR-INT standards (HRINT-03).

## 29. `SPEC-HR-INT-Q029` (SPEC-HR-INT | advanced)

[HR-INT Advanced Judgment #29] Resolving ambiguous evidence under `HRINT-05`: when analysts uncover acute trauma-inducing or severe danger material exceeding internal scope, what step takes precedence?

- **A**: Follow referral escalation to qualified specialist investigators and apply trauma-informed data-handling limits.
- **B**: Distribute raw unblurred copies widely for crowdsourcing.
- **C**: Feed private citizen interviews directly to remote SaaS APIs.
- **D**: Ignore consent records to preserve velocity.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Follow referral escalation to qualified specialist investigators and apply trauma-informed data-handling limits. [HRINT-05].

    - **Why B is incorrect**: Incorrect: 'Distribute raw unblurred copies widely for crowdsourcing.' conflicts with HR-INT standards (HRINT-05).
    - **Why C is incorrect**: Incorrect: 'Feed private citizen interviews directly to remote SaaS APIs.' conflicts with HR-INT standards (HRINT-05).
    - **Why D is incorrect**: Incorrect: 'Ignore consent records to preserve velocity.' conflicts with HR-INT standards (HRINT-05).

## 30. `SPEC-HR-INT-Q030` (SPEC-HR-INT | advanced)

[HR-INT Advanced Judgment #30] Resolving ambiguous evidence under `HRINT-04`: why combine historical UNOSAT damage layers with multiple public pre/post optical views cleanly?

- **A**: Sentinel-2 measures building occupancy counts accurately.
- **B**: Cloud cover, viewing angle parallax, and post-event debris shadows cause misinterpretation in isolated single frames.
- **C**: Historical imagery automatically predicts future floods.
- **D**: ODbL vector tiles bypass geodetic datum conversion.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Cloud cover, viewing angle parallax, and post-event debris shadows cause misinterpretation in isolated single frames. [HRINT-04].

    - **Why A is incorrect**: Incorrect: 'Sentinel-2 measures building occupancy counts accurately.' conflicts with HR-INT standards (HRINT-04).
    - **Why C is incorrect**: Incorrect: 'Historical imagery automatically predicts future floods.' conflicts with HR-INT standards (HRINT-04).
    - **Why D is incorrect**: Incorrect: 'ODbL vector tiles bypass geodetic datum conversion.' conflicts with HR-INT standards (HRINT-04).

