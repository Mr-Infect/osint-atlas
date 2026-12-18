# CTI Specialization Assessment (Cyber Threat Intelligence)

Total verified original practice questions: **30**.
Run interactively via CLI: `.venv/bin/osint-exam --module SPEC-CTI --count 10`.

## 1. `SPEC-CTI-Q001` (SPEC-CTI | beginner)

[CTI Foundation #1] Why must tactical IOC feeds carry explicit Time-To-Live (TTL) expiration and sighting context?

- **A**: Transient cloud/CDN IPs rotate rapidly; expired indicators cause escalating SOC false positives.
- **B**: STIX 2.1 requires deleting indicators older than 24 hours.
- **C**: Indicator TTL automatically patches NVD vulnerabilities.
- **D**: MISP blocks expired SHA-256 checksums globally.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Transient cloud/CDN IPs rotate rapidly; expired indicators cause escalating SOC false positives. [CTI-01].

    - **Why B is incorrect**: Incorrect: 'STIX 2.1 requires deleting indicators older than 24 hours.' conflicts with CTI standards (CTI-01).
    - **Why C is incorrect**: Incorrect: 'Indicator TTL automatically patches NVD vulnerabilities.' conflicts with CTI standards (CTI-01).
    - **Why D is incorrect**: Incorrect: 'MISP blocks expired SHA-256 checksums globally.' conflicts with CTI standards (CTI-01).

## 2. `SPEC-CTI-Q002` (SPEC-CTI | beginner)

[CTI Foundation #2] Why does shared IP or ASN hosting NEVER suffice as standalone proof of threat-actor attribution?

- **A**: ASNs always belong exclusively to one organization worldwide.
- **B**: Unrelated legitimate and adversarial tenants routinely share VPS, CDN, and bulletproof hosting ranges.
- **C**: Diamond Model prohibits documenting infrastructure vertices.
- **D**: MITRE ATT&CK classifies shared IPs as Tier-1 attribution proof.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Unrelated legitimate and adversarial tenants routinely share VPS, CDN, and bulletproof hosting ranges. [CTI-02].

    - **Why A is incorrect**: Incorrect: 'ASNs always belong exclusively to one organization worldwide.' conflicts with CTI standards (CTI-02).
    - **Why C is incorrect**: Incorrect: 'Diamond Model prohibits documenting infrastructure vertices.' conflicts with CTI standards (CTI-02).
    - **Why D is incorrect**: Incorrect: 'MITRE ATT&CK classifies shared IPs as Tier-1 attribution proof.' conflicts with CTI standards (CTI-02).

## 3. `SPEC-CTI-Q003` (SPEC-CTI | beginner)

[CTI Foundation #3] What distinguishes an Initial Access Broker (IAB) inside ransomware supply chains?

- **A**: An automated SIEM Sigma rule compiler.
- **B**: An IETF RFC documenting STIX TAXII transport.
- **C**: An actor monetizing verified unauthorized footholds sold downstream to ransomware affiliates.
- **D**: A D3FEND defensive micro-segmentation control.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): An actor monetizing verified unauthorized footholds sold downstream to ransomware affiliates. [CTI-03].

    - **Why A is incorrect**: Incorrect: 'An automated SIEM Sigma rule compiler.' conflicts with CTI standards (CTI-03).
    - **Why B is incorrect**: Incorrect: 'An IETF RFC documenting STIX TAXII transport.' conflicts with CTI standards (CTI-03).
    - **Why D is incorrect**: Incorrect: 'A D3FEND defensive micro-segmentation control.' conflicts with CTI standards (CTI-03).

## 4. `SPEC-CTI-Q004` (SPEC-CTI | beginner)

[CTI Foundation #4] Under the Diamond Model of Intrusion Analysis, what are the four core vertices?

- **A**: Surface, Deep, Dark, and Onion layers.
- **B**: CVSS, EPSS, KEV, and CPE.
- **C**: Scalar, Vector, Matrix, and Tensor.
- **D**: Adversary, Capability, Infrastructure, and Victim.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Adversary, Capability, Infrastructure, and Victim. [CTI-04].

    - **Why A is incorrect**: Incorrect: 'Surface, Deep, Dark, and Onion layers.' conflicts with CTI standards (CTI-04).
    - **Why B is incorrect**: Incorrect: 'CVSS, EPSS, KEV, and CPE.' conflicts with CTI standards (CTI-04).
    - **Why C is incorrect**: Incorrect: 'Scalar, Vector, Matrix, and Tensor.' conflicts with CTI standards (CTI-04).

## 5. `SPEC-CTI-Q005` (SPEC-CTI | beginner)

[CTI Foundation #5] Why are behavioral Sigma / YARA / ATT&CK IOAs more durable than static IP/hash IOCs?

- **A**: Adversaries trivially recompile binaries or swap IPs, whereas altering core post-exploitation TTPs is costly.
- **B**: Sigma rules require zero Windows or Linux log telemetry.
- **C**: Static hashes automatically match zero-day variants.
- **D**: YARA rules replace firewalls inside cloud VPCs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Adversaries trivially recompile binaries or swap IPs, whereas altering core post-exploitation TTPs is costly. [CTI-05].

    - **Why B is incorrect**: Incorrect: 'Sigma rules require zero Windows or Linux log telemetry.' conflicts with CTI standards (CTI-05).
    - **Why C is incorrect**: Incorrect: 'Static hashes automatically match zero-day variants.' conflicts with CTI standards (CTI-05).
    - **Why D is incorrect**: Incorrect: 'YARA rules replace firewalls inside cloud VPCs.' conflicts with CTI standards (CTI-05).

## 6. `SPEC-CTI-Q006` (SPEC-CTI | beginner)

[CTI Foundation #6] What separates Strategic, Operational, and Tactical intelligence consumers?

- **A**: Tactical intelligence bans MITRE ATT&CK mapping.
- **B**: Executive risk horizons (months/years), campaign/SOC posture (weeks), and real-time IOC/rule feeds (hours/days).
- **C**: Strategic reports focus purely on firewall regex syntax.
- **D**: Operational intelligence excludes Diamond Model correlation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Executive risk horizons (months/years), campaign/SOC posture (weeks), and real-time IOC/rule feeds (hours/days). [CTI-06].

    - **Why A is incorrect**: Incorrect: 'Tactical intelligence bans MITRE ATT&CK mapping.' conflicts with CTI standards (CTI-06).
    - **Why C is incorrect**: Incorrect: 'Strategic reports focus purely on firewall regex syntax.' conflicts with CTI standards (CTI-06).
    - **Why D is incorrect**: Incorrect: 'Operational intelligence excludes Diamond Model correlation.' conflicts with CTI standards (CTI-06).

## 7. `SPEC-CTI-Q007` (SPEC-CTI | intermediate)

[CTI Technical #7] Analyzing telemetry for `CTI-04`: what separates 'observed infrastructure' from 'reported attribution' inside STIX 2.1 graphs?

- **A**: STIX 2.1 prohibits encoding confidence levels on relationships.
- **B**: MISP merges observed and rumored links automatically.
- **C**: Observed DNS/X.509 links are measurable artifacts; attribution links are analyst judgments requiring multi-source corroboration.
- **D**: Observed infrastructure never changes ownership over time.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Observed DNS/X.509 links are measurable artifacts; attribution links are analyst judgments requiring multi-source corroboration. [CTI-04].

    - **Why A is incorrect**: Incorrect: 'STIX 2.1 prohibits encoding confidence levels on relationships.' conflicts with CTI standards (CTI-04).
    - **Why B is incorrect**: Incorrect: 'MISP merges observed and rumored links automatically.' conflicts with CTI standards (CTI-04).
    - **Why D is incorrect**: Incorrect: 'Observed infrastructure never changes ownership over time.' conflicts with CTI standards (CTI-04).

## 8. `SPEC-CTI-Q008` (SPEC-CTI | intermediate)

[CTI Technical #8] Analyzing telemetry for `CTI-03`: which resource tracks confirmed active exploitation in the wild rather than theoretical CVSS severity?

- **A**: Standard ISO 8601 timezone offset tables.
- **B**: IEEE 802.11 beacon frame SSID broadcasts.
- **C**: Reverse image perceptual Hamming distances.
- **D**: CISA Known Exploited Vulnerabilities (KEV) Catalog.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): CISA Known Exploited Vulnerabilities (KEV) Catalog. [CTI-03].

    - **Why A is incorrect**: Incorrect: 'Standard ISO 8601 timezone offset tables.' conflicts with CTI standards (CTI-03).
    - **Why B is incorrect**: Incorrect: 'IEEE 802.11 beacon frame SSID broadcasts.' conflicts with CTI standards (CTI-03).
    - **Why C is incorrect**: Incorrect: 'Reverse image perceptual Hamming distances.' conflicts with CTI standards (CTI-03).

## 9. `SPEC-CTI-Q009` (SPEC-CTI | intermediate)

[CTI Technical #9] Analyzing telemetry for `CTI-05`: how does MITRE D3FEND complement MITRE ATT&CK during detection engineering?

- **A**: Maps offensive ATT&CK techniques systematically to defensive artifacts, detections, and architectural countermeasures.
- **B**: Collects unauthorized credentials on darknet markets.
- **C**: Generates synthetic IQ signals for SDR receivers.
- **D**: Encrypts STIX bundles using weak XOR streams.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Maps offensive ATT&CK techniques systematically to defensive artifacts, detections, and architectural countermeasures. [CTI-05].

    - **Why B is incorrect**: Incorrect: 'Collects unauthorized credentials on darknet markets.' conflicts with CTI standards (CTI-05).
    - **Why C is incorrect**: Incorrect: 'Generates synthetic IQ signals for SDR receivers.' conflicts with CTI standards (CTI-05).
    - **Why D is incorrect**: Incorrect: 'Encrypts STIX bundles using weak XOR streams.' conflicts with CTI standards (CTI-05).

## 10. `SPEC-CTI-Q010` (SPEC-CTI | intermediate)

[CTI Technical #10] Analyzing telemetry for `CTI-01`: when converting defensive reports into Sigma rules, what mandatory pre-deployment test applies?

- **A**: Deploy straight to automatic endpoint blocking without baseline testing.
- **B**: Test candidate selections against benign normal baseline logs alongside synthetic attack telemetry to bound false positives.
- **C**: Remove timeframe limits on legacy IPv4 lists.
- **D**: Treat single vendor blog names as authoritative actor consensus.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Test candidate selections against benign normal baseline logs alongside synthetic attack telemetry to bound false positives. [CTI-01].

    - **Why A is incorrect**: Incorrect: 'Deploy straight to automatic endpoint blocking without baseline testing.' conflicts with CTI standards (CTI-01).
    - **Why C is incorrect**: Incorrect: 'Remove timeframe limits on legacy IPv4 lists.' conflicts with CTI standards (CTI-01).
    - **Why D is incorrect**: Incorrect: 'Treat single vendor blog names as authoritative actor consensus.' conflicts with CTI standards (CTI-01).

## 11. `SPEC-CTI-Q011` (SPEC-CTI | intermediate)

[CTI Technical #11] Analyzing telemetry for `CTI-01`: why must tactical IOC feeds carry explicit Time-To-Live (TTL) expiration and sighting context?

- **A**: STIX 2.1 requires deleting indicators older than 24 hours.
- **B**: Indicator TTL automatically patches NVD vulnerabilities.
- **C**: Transient cloud/CDN IPs rotate rapidly; expired indicators cause escalating SOC false positives.
- **D**: MISP blocks expired SHA-256 checksums globally.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Transient cloud/CDN IPs rotate rapidly; expired indicators cause escalating SOC false positives. [CTI-01].

    - **Why A is incorrect**: Incorrect: 'STIX 2.1 requires deleting indicators older than 24 hours.' conflicts with CTI standards (CTI-01).
    - **Why B is incorrect**: Incorrect: 'Indicator TTL automatically patches NVD vulnerabilities.' conflicts with CTI standards (CTI-01).
    - **Why D is incorrect**: Incorrect: 'MISP blocks expired SHA-256 checksums globally.' conflicts with CTI standards (CTI-01).

## 12. `SPEC-CTI-Q012` (SPEC-CTI | intermediate)

[CTI Technical #12] Analyzing telemetry for `CTI-02`: why does shared IP or ASN hosting NEVER suffice as standalone proof of threat-actor attribution?

- **A**: ASNs always belong exclusively to one organization worldwide.
- **B**: Diamond Model prohibits documenting infrastructure vertices.
- **C**: MITRE ATT&CK classifies shared IPs as Tier-1 attribution proof.
- **D**: Unrelated legitimate and adversarial tenants routinely share VPS, CDN, and bulletproof hosting ranges.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Unrelated legitimate and adversarial tenants routinely share VPS, CDN, and bulletproof hosting ranges. [CTI-02].

    - **Why A is incorrect**: Incorrect: 'ASNs always belong exclusively to one organization worldwide.' conflicts with CTI standards (CTI-02).
    - **Why B is incorrect**: Incorrect: 'Diamond Model prohibits documenting infrastructure vertices.' conflicts with CTI standards (CTI-02).
    - **Why C is incorrect**: Incorrect: 'MITRE ATT&CK classifies shared IPs as Tier-1 attribution proof.' conflicts with CTI standards (CTI-02).

## 13. `SPEC-CTI-Q013` (SPEC-CTI | intermediate)

[CTI Technical #13] Analyzing telemetry for `CTI-03`: what distinguishes an Initial Access Broker (IAB) inside ransomware supply chains?

- **A**: An actor monetizing verified unauthorized footholds sold downstream to ransomware affiliates.
- **B**: An automated SIEM Sigma rule compiler.
- **C**: An IETF RFC documenting STIX TAXII transport.
- **D**: A D3FEND defensive micro-segmentation control.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): An actor monetizing verified unauthorized footholds sold downstream to ransomware affiliates. [CTI-03].

    - **Why B is incorrect**: Incorrect: 'An automated SIEM Sigma rule compiler.' conflicts with CTI standards (CTI-03).
    - **Why C is incorrect**: Incorrect: 'An IETF RFC documenting STIX TAXII transport.' conflicts with CTI standards (CTI-03).
    - **Why D is incorrect**: Incorrect: 'A D3FEND defensive micro-segmentation control.' conflicts with CTI standards (CTI-03).

## 14. `SPEC-CTI-Q014` (SPEC-CTI | intermediate)

[CTI Technical #14] Analyzing telemetry for `CTI-04`: under the Diamond Model of Intrusion Analysis, what are the four core vertices?

- **A**: Surface, Deep, Dark, and Onion layers.
- **B**: Adversary, Capability, Infrastructure, and Victim.
- **C**: CVSS, EPSS, KEV, and CPE.
- **D**: Scalar, Vector, Matrix, and Tensor.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Adversary, Capability, Infrastructure, and Victim. [CTI-04].

    - **Why A is incorrect**: Incorrect: 'Surface, Deep, Dark, and Onion layers.' conflicts with CTI standards (CTI-04).
    - **Why C is incorrect**: Incorrect: 'CVSS, EPSS, KEV, and CPE.' conflicts with CTI standards (CTI-04).
    - **Why D is incorrect**: Incorrect: 'Scalar, Vector, Matrix, and Tensor.' conflicts with CTI standards (CTI-04).

## 15. `SPEC-CTI-Q015` (SPEC-CTI | intermediate)

[CTI Technical #15] Analyzing telemetry for `CTI-05`: why are behavioral Sigma / YARA / ATT&CK IOAs more durable than static IP/hash IOCs?

- **A**: Sigma rules require zero Windows or Linux log telemetry.
- **B**: Static hashes automatically match zero-day variants.
- **C**: Adversaries trivially recompile binaries or swap IPs, whereas altering core post-exploitation TTPs is costly.
- **D**: YARA rules replace firewalls inside cloud VPCs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Adversaries trivially recompile binaries or swap IPs, whereas altering core post-exploitation TTPs is costly. [CTI-05].

    - **Why A is incorrect**: Incorrect: 'Sigma rules require zero Windows or Linux log telemetry.' conflicts with CTI standards (CTI-05).
    - **Why B is incorrect**: Incorrect: 'Static hashes automatically match zero-day variants.' conflicts with CTI standards (CTI-05).
    - **Why D is incorrect**: Incorrect: 'YARA rules replace firewalls inside cloud VPCs.' conflicts with CTI standards (CTI-05).

## 16. `SPEC-CTI-Q016` (SPEC-CTI | intermediate)

[CTI Case Scenario #16] During a live fictional audit referencing `CTI-06`: what separates Strategic, Operational, and Tactical intelligence consumers?

- **A**: Tactical intelligence bans MITRE ATT&CK mapping.
- **B**: Strategic reports focus purely on firewall regex syntax.
- **C**: Operational intelligence excludes Diamond Model correlation.
- **D**: Executive risk horizons (months/years), campaign/SOC posture (weeks), and real-time IOC/rule feeds (hours/days).

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Executive risk horizons (months/years), campaign/SOC posture (weeks), and real-time IOC/rule feeds (hours/days). [CTI-06].

    - **Why A is incorrect**: Incorrect: 'Tactical intelligence bans MITRE ATT&CK mapping.' conflicts with CTI standards (CTI-06).
    - **Why B is incorrect**: Incorrect: 'Strategic reports focus purely on firewall regex syntax.' conflicts with CTI standards (CTI-06).
    - **Why C is incorrect**: Incorrect: 'Operational intelligence excludes Diamond Model correlation.' conflicts with CTI standards (CTI-06).

## 17. `SPEC-CTI-Q017` (SPEC-CTI | intermediate)

[CTI Case Scenario #17] During a live fictional audit referencing `CTI-04`: what separates 'observed infrastructure' from 'reported attribution' inside STIX 2.1 graphs?

- **A**: Observed DNS/X.509 links are measurable artifacts; attribution links are analyst judgments requiring multi-source corroboration.
- **B**: STIX 2.1 prohibits encoding confidence levels on relationships.
- **C**: MISP merges observed and rumored links automatically.
- **D**: Observed infrastructure never changes ownership over time.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Observed DNS/X.509 links are measurable artifacts; attribution links are analyst judgments requiring multi-source corroboration. [CTI-04].

    - **Why B is incorrect**: Incorrect: 'STIX 2.1 prohibits encoding confidence levels on relationships.' conflicts with CTI standards (CTI-04).
    - **Why C is incorrect**: Incorrect: 'MISP merges observed and rumored links automatically.' conflicts with CTI standards (CTI-04).
    - **Why D is incorrect**: Incorrect: 'Observed infrastructure never changes ownership over time.' conflicts with CTI standards (CTI-04).

## 18. `SPEC-CTI-Q018` (SPEC-CTI | intermediate)

[CTI Case Scenario #18] During a live fictional audit referencing `CTI-03`: which resource tracks confirmed active exploitation in the wild rather than theoretical CVSS severity?

- **A**: Standard ISO 8601 timezone offset tables.
- **B**: CISA Known Exploited Vulnerabilities (KEV) Catalog.
- **C**: IEEE 802.11 beacon frame SSID broadcasts.
- **D**: Reverse image perceptual Hamming distances.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): CISA Known Exploited Vulnerabilities (KEV) Catalog. [CTI-03].

    - **Why A is incorrect**: Incorrect: 'Standard ISO 8601 timezone offset tables.' conflicts with CTI standards (CTI-03).
    - **Why C is incorrect**: Incorrect: 'IEEE 802.11 beacon frame SSID broadcasts.' conflicts with CTI standards (CTI-03).
    - **Why D is incorrect**: Incorrect: 'Reverse image perceptual Hamming distances.' conflicts with CTI standards (CTI-03).

## 19. `SPEC-CTI-Q019` (SPEC-CTI | intermediate)

[CTI Case Scenario #19] During a live fictional audit referencing `CTI-05`: how does MITRE D3FEND complement MITRE ATT&CK during detection engineering?

- **A**: Collects unauthorized credentials on darknet markets.
- **B**: Generates synthetic IQ signals for SDR receivers.
- **C**: Maps offensive ATT&CK techniques systematically to defensive artifacts, detections, and architectural countermeasures.
- **D**: Encrypts STIX bundles using weak XOR streams.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Maps offensive ATT&CK techniques systematically to defensive artifacts, detections, and architectural countermeasures. [CTI-05].

    - **Why A is incorrect**: Incorrect: 'Collects unauthorized credentials on darknet markets.' conflicts with CTI standards (CTI-05).
    - **Why B is incorrect**: Incorrect: 'Generates synthetic IQ signals for SDR receivers.' conflicts with CTI standards (CTI-05).
    - **Why D is incorrect**: Incorrect: 'Encrypts STIX bundles using weak XOR streams.' conflicts with CTI standards (CTI-05).

## 20. `SPEC-CTI-Q020` (SPEC-CTI | intermediate)

[CTI Case Scenario #20] During a live fictional audit referencing `CTI-01`: when converting defensive reports into Sigma rules, what mandatory pre-deployment test applies?

- **A**: Deploy straight to automatic endpoint blocking without baseline testing.
- **B**: Remove timeframe limits on legacy IPv4 lists.
- **C**: Treat single vendor blog names as authoritative actor consensus.
- **D**: Test candidate selections against benign normal baseline logs alongside synthetic attack telemetry to bound false positives.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Test candidate selections against benign normal baseline logs alongside synthetic attack telemetry to bound false positives. [CTI-01].

    - **Why A is incorrect**: Incorrect: 'Deploy straight to automatic endpoint blocking without baseline testing.' conflicts with CTI standards (CTI-01).
    - **Why B is incorrect**: Incorrect: 'Remove timeframe limits on legacy IPv4 lists.' conflicts with CTI standards (CTI-01).
    - **Why C is incorrect**: Incorrect: 'Treat single vendor blog names as authoritative actor consensus.' conflicts with CTI standards (CTI-01).

## 21. `SPEC-CTI-Q021` (SPEC-CTI | intermediate)

[CTI Case Scenario #21] During a live fictional audit referencing `CTI-01`: why must tactical IOC feeds carry explicit Time-To-Live (TTL) expiration and sighting context?

- **A**: Transient cloud/CDN IPs rotate rapidly; expired indicators cause escalating SOC false positives.
- **B**: STIX 2.1 requires deleting indicators older than 24 hours.
- **C**: Indicator TTL automatically patches NVD vulnerabilities.
- **D**: MISP blocks expired SHA-256 checksums globally.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Transient cloud/CDN IPs rotate rapidly; expired indicators cause escalating SOC false positives. [CTI-01].

    - **Why B is incorrect**: Incorrect: 'STIX 2.1 requires deleting indicators older than 24 hours.' conflicts with CTI standards (CTI-01).
    - **Why C is incorrect**: Incorrect: 'Indicator TTL automatically patches NVD vulnerabilities.' conflicts with CTI standards (CTI-01).
    - **Why D is incorrect**: Incorrect: 'MISP blocks expired SHA-256 checksums globally.' conflicts with CTI standards (CTI-01).

## 22. `SPEC-CTI-Q022` (SPEC-CTI | intermediate)

[CTI Case Scenario #22] During a live fictional audit referencing `CTI-02`: why does shared IP or ASN hosting NEVER suffice as standalone proof of threat-actor attribution?

- **A**: ASNs always belong exclusively to one organization worldwide.
- **B**: Unrelated legitimate and adversarial tenants routinely share VPS, CDN, and bulletproof hosting ranges.
- **C**: Diamond Model prohibits documenting infrastructure vertices.
- **D**: MITRE ATT&CK classifies shared IPs as Tier-1 attribution proof.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Unrelated legitimate and adversarial tenants routinely share VPS, CDN, and bulletproof hosting ranges. [CTI-02].

    - **Why A is incorrect**: Incorrect: 'ASNs always belong exclusively to one organization worldwide.' conflicts with CTI standards (CTI-02).
    - **Why C is incorrect**: Incorrect: 'Diamond Model prohibits documenting infrastructure vertices.' conflicts with CTI standards (CTI-02).
    - **Why D is incorrect**: Incorrect: 'MITRE ATT&CK classifies shared IPs as Tier-1 attribution proof.' conflicts with CTI standards (CTI-02).

## 23. `SPEC-CTI-Q023` (SPEC-CTI | intermediate)

[CTI Case Scenario #23] During a live fictional audit referencing `CTI-03`: what distinguishes an Initial Access Broker (IAB) inside ransomware supply chains?

- **A**: An automated SIEM Sigma rule compiler.
- **B**: An IETF RFC documenting STIX TAXII transport.
- **C**: An actor monetizing verified unauthorized footholds sold downstream to ransomware affiliates.
- **D**: A D3FEND defensive micro-segmentation control.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): An actor monetizing verified unauthorized footholds sold downstream to ransomware affiliates. [CTI-03].

    - **Why A is incorrect**: Incorrect: 'An automated SIEM Sigma rule compiler.' conflicts with CTI standards (CTI-03).
    - **Why B is incorrect**: Incorrect: 'An IETF RFC documenting STIX TAXII transport.' conflicts with CTI standards (CTI-03).
    - **Why D is incorrect**: Incorrect: 'A D3FEND defensive micro-segmentation control.' conflicts with CTI standards (CTI-03).

## 24. `SPEC-CTI-Q024` (SPEC-CTI | intermediate)

[CTI Case Scenario #24] During a live fictional audit referencing `CTI-04`: under the Diamond Model of Intrusion Analysis, what are the four core vertices?

- **A**: Surface, Deep, Dark, and Onion layers.
- **B**: CVSS, EPSS, KEV, and CPE.
- **C**: Scalar, Vector, Matrix, and Tensor.
- **D**: Adversary, Capability, Infrastructure, and Victim.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Adversary, Capability, Infrastructure, and Victim. [CTI-04].

    - **Why A is incorrect**: Incorrect: 'Surface, Deep, Dark, and Onion layers.' conflicts with CTI standards (CTI-04).
    - **Why B is incorrect**: Incorrect: 'CVSS, EPSS, KEV, and CPE.' conflicts with CTI standards (CTI-04).
    - **Why C is incorrect**: Incorrect: 'Scalar, Vector, Matrix, and Tensor.' conflicts with CTI standards (CTI-04).

## 25. `SPEC-CTI-Q025` (SPEC-CTI | advanced)

[CTI Advanced Judgment #25] Resolving ambiguous evidence under `CTI-05`: why are behavioral Sigma / YARA / ATT&CK IOAs more durable than static IP/hash IOCs?

- **A**: Adversaries trivially recompile binaries or swap IPs, whereas altering core post-exploitation TTPs is costly.
- **B**: Sigma rules require zero Windows or Linux log telemetry.
- **C**: Static hashes automatically match zero-day variants.
- **D**: YARA rules replace firewalls inside cloud VPCs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Adversaries trivially recompile binaries or swap IPs, whereas altering core post-exploitation TTPs is costly. [CTI-05].

    - **Why B is incorrect**: Incorrect: 'Sigma rules require zero Windows or Linux log telemetry.' conflicts with CTI standards (CTI-05).
    - **Why C is incorrect**: Incorrect: 'Static hashes automatically match zero-day variants.' conflicts with CTI standards (CTI-05).
    - **Why D is incorrect**: Incorrect: 'YARA rules replace firewalls inside cloud VPCs.' conflicts with CTI standards (CTI-05).

## 26. `SPEC-CTI-Q026` (SPEC-CTI | advanced)

[CTI Advanced Judgment #26] Resolving ambiguous evidence under `CTI-06`: what separates Strategic, Operational, and Tactical intelligence consumers?

- **A**: Tactical intelligence bans MITRE ATT&CK mapping.
- **B**: Executive risk horizons (months/years), campaign/SOC posture (weeks), and real-time IOC/rule feeds (hours/days).
- **C**: Strategic reports focus purely on firewall regex syntax.
- **D**: Operational intelligence excludes Diamond Model correlation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Executive risk horizons (months/years), campaign/SOC posture (weeks), and real-time IOC/rule feeds (hours/days). [CTI-06].

    - **Why A is incorrect**: Incorrect: 'Tactical intelligence bans MITRE ATT&CK mapping.' conflicts with CTI standards (CTI-06).
    - **Why C is incorrect**: Incorrect: 'Strategic reports focus purely on firewall regex syntax.' conflicts with CTI standards (CTI-06).
    - **Why D is incorrect**: Incorrect: 'Operational intelligence excludes Diamond Model correlation.' conflicts with CTI standards (CTI-06).

## 27. `SPEC-CTI-Q027` (SPEC-CTI | advanced)

[CTI Advanced Judgment #27] Resolving ambiguous evidence under `CTI-04`: what separates 'observed infrastructure' from 'reported attribution' inside STIX 2.1 graphs?

- **A**: STIX 2.1 prohibits encoding confidence levels on relationships.
- **B**: MISP merges observed and rumored links automatically.
- **C**: Observed DNS/X.509 links are measurable artifacts; attribution links are analyst judgments requiring multi-source corroboration.
- **D**: Observed infrastructure never changes ownership over time.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Observed DNS/X.509 links are measurable artifacts; attribution links are analyst judgments requiring multi-source corroboration. [CTI-04].

    - **Why A is incorrect**: Incorrect: 'STIX 2.1 prohibits encoding confidence levels on relationships.' conflicts with CTI standards (CTI-04).
    - **Why B is incorrect**: Incorrect: 'MISP merges observed and rumored links automatically.' conflicts with CTI standards (CTI-04).
    - **Why D is incorrect**: Incorrect: 'Observed infrastructure never changes ownership over time.' conflicts with CTI standards (CTI-04).

## 28. `SPEC-CTI-Q028` (SPEC-CTI | advanced)

[CTI Advanced Judgment #28] Resolving ambiguous evidence under `CTI-03`: which resource tracks confirmed active exploitation in the wild rather than theoretical CVSS severity?

- **A**: Standard ISO 8601 timezone offset tables.
- **B**: IEEE 802.11 beacon frame SSID broadcasts.
- **C**: Reverse image perceptual Hamming distances.
- **D**: CISA Known Exploited Vulnerabilities (KEV) Catalog.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): CISA Known Exploited Vulnerabilities (KEV) Catalog. [CTI-03].

    - **Why A is incorrect**: Incorrect: 'Standard ISO 8601 timezone offset tables.' conflicts with CTI standards (CTI-03).
    - **Why B is incorrect**: Incorrect: 'IEEE 802.11 beacon frame SSID broadcasts.' conflicts with CTI standards (CTI-03).
    - **Why C is incorrect**: Incorrect: 'Reverse image perceptual Hamming distances.' conflicts with CTI standards (CTI-03).

## 29. `SPEC-CTI-Q029` (SPEC-CTI | advanced)

[CTI Advanced Judgment #29] Resolving ambiguous evidence under `CTI-05`: how does MITRE D3FEND complement MITRE ATT&CK during detection engineering?

- **A**: Maps offensive ATT&CK techniques systematically to defensive artifacts, detections, and architectural countermeasures.
- **B**: Collects unauthorized credentials on darknet markets.
- **C**: Generates synthetic IQ signals for SDR receivers.
- **D**: Encrypts STIX bundles using weak XOR streams.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Maps offensive ATT&CK techniques systematically to defensive artifacts, detections, and architectural countermeasures. [CTI-05].

    - **Why B is incorrect**: Incorrect: 'Collects unauthorized credentials on darknet markets.' conflicts with CTI standards (CTI-05).
    - **Why C is incorrect**: Incorrect: 'Generates synthetic IQ signals for SDR receivers.' conflicts with CTI standards (CTI-05).
    - **Why D is incorrect**: Incorrect: 'Encrypts STIX bundles using weak XOR streams.' conflicts with CTI standards (CTI-05).

## 30. `SPEC-CTI-Q030` (SPEC-CTI | advanced)

[CTI Advanced Judgment #30] Resolving ambiguous evidence under `CTI-01`: when converting defensive reports into Sigma rules, what mandatory pre-deployment test applies?

- **A**: Deploy straight to automatic endpoint blocking without baseline testing.
- **B**: Test candidate selections against benign normal baseline logs alongside synthetic attack telemetry to bound false positives.
- **C**: Remove timeframe limits on legacy IPv4 lists.
- **D**: Treat single vendor blog names as authoritative actor consensus.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Test candidate selections against benign normal baseline logs alongside synthetic attack telemetry to bound false positives. [CTI-01].

    - **Why A is incorrect**: Incorrect: 'Deploy straight to automatic endpoint blocking without baseline testing.' conflicts with CTI standards (CTI-01).
    - **Why C is incorrect**: Incorrect: 'Remove timeframe limits on legacy IPv4 lists.' conflicts with CTI standards (CTI-01).
    - **Why D is incorrect**: Incorrect: 'Treat single vendor blog names as authoritative actor consensus.' conflicts with CTI standards (CTI-01).

