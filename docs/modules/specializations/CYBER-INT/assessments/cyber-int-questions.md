# CYBER-INT Specialization Assessment (Cybersecurity and Infrastructure Intelligence)

Total verified original practice questions: **30**.
Run interactively via CLI: `.venv/bin/osint-exam --module SPEC-CYBER-INT --count 10`.

## 1. `SPEC-CYBER-INT-Q001` (SPEC-CYBER-INT | beginner)

[CYBER-INT Foundation #1] Why must External Attack Surface Management (EASM) verify explicit written asset ownership before any active HTTP/TLS probe?

- **A**: Unverified subdomain takeovers or stale WHOIS entries can point onto unrelated third-party infrastructure outside scope.
- **B**: Passive CT logs automatically authorize port scanning.
- **C**: RDAP lookups exploit remote web servers.
- **D**: Certificate Transparency proves legal asset licensing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Unverified subdomain takeovers or stale WHOIS entries can point onto unrelated third-party infrastructure outside scope. [CYBER-01].

    - **Why B is incorrect**: Incorrect: 'Passive CT logs automatically authorize port scanning.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why C is incorrect**: Incorrect: 'RDAP lookups exploit remote web servers.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why D is incorrect**: Incorrect: 'Certificate Transparency proves legal asset licensing.' conflicts with CYBER-INT standards (CYBER-01).

## 2. `SPEC-CYBER-INT-Q002` (SPEC-CYBER-INT | beginner)

[CYBER-INT Foundation #2] How do Certificate Transparency (`crt.sh`) logs expose shadow infrastructure invisible in forward DNS brute-forcing?

- **A**: CT logs record unencrypted firewall rules.
- **B**: Public CAs log issued X.509 SAN certificates revealing non-guessed internal/staging subdomain labels.
- **C**: DNSx resolves private RFC 1918 addresses globally.
- **D**: ASN announcements include plaintext Nginx configurations.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Public CAs log issued X.509 SAN certificates revealing non-guessed internal/staging subdomain labels. [CYBER-02].

    - **Why A is incorrect**: Incorrect: 'CT logs record unencrypted firewall rules.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why C is incorrect**: Incorrect: 'DNSx resolves private RFC 1918 addresses globally.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why D is incorrect**: Incorrect: 'ASN announcements include plaintext Nginx configurations.' conflicts with CYBER-INT standards (CYBER-02).

## 3. `SPEC-CYBER-INT-Q003` (SPEC-CYBER-INT | beginner)

[CYBER-INT Foundation #3] What risk arises from orphaned CNAME DNS records pointing to deprovisioned third-party SaaS/cloud endpoints?

- **A**: Automatic upgrade of TLS 1.2 to TLS 1.3.
- **B**: Permanent deletion of RIR WHOIS history.
- **C**: Dangling DNS / Subdomain Takeover — allowing unauthorized claim of the abandoned cloud resource under the org's domain.
- **D**: FIFO queue overflow in SQLite FTS5.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Dangling DNS / Subdomain Takeover — allowing unauthorized claim of the abandoned cloud resource under the org's domain. [CYBER-03].

    - **Why A is incorrect**: Incorrect: 'Automatic upgrade of TLS 1.2 to TLS 1.3.' conflicts with CYBER-INT standards (CYBER-03).
    - **Why B is incorrect**: Incorrect: 'Permanent deletion of RIR WHOIS history.' conflicts with CYBER-INT standards (CYBER-03).
    - **Why D is incorrect**: Incorrect: 'FIFO queue overflow in SQLite FTS5.' conflicts with CYBER-INT standards (CYBER-03).

## 4. `SPEC-CYBER-INT-Q004` (SPEC-CYBER-INT | beginner)

[CYBER-INT Foundation #4] Why combine CISA KEV + FIRST EPSS + Asset Criticality rather than triaging strictly by raw CVSS score?

- **A**: CVSS ignores confidentiality and integrity completely.
- **B**: EPSS guarantees 100% deterministic exploit dates.
- **C**: CISA KEV tracks only physical SDR hardware.
- **D**: High CVSS bugs may lack public exploits or active attackers, whereas medium CVSS KEV items are actively exploited right now.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): High CVSS bugs may lack public exploits or active attackers, whereas medium CVSS KEV items are actively exploited right now. [CYBER-04].

    - **Why A is incorrect**: Incorrect: 'CVSS ignores confidentiality and integrity completely.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why B is incorrect**: Incorrect: 'EPSS guarantees 100% deterministic exploit dates.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why C is incorrect**: Incorrect: 'CISA KEV tracks only physical SDR hardware.' conflicts with CYBER-INT standards (CYBER-04).

## 5. `SPEC-CYBER-INT-Q005` (SPEC-CYBER-INT | beginner)

[CYBER-INT Foundation #5] What does an EPSS probability score of `0.85` communicate analytically?

- **A**: Model estimates ~85% probability that exploitation activity in the wild will be observed against that CVE within the next 30 days.
- **B**: Guaranteed 85% host compromise rate inside the SOC today.
- **C**: 85% CVSS base confidentiality loss.
- **D**: Required patch SLA of 85 business days.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Model estimates ~85% probability that exploitation activity in the wild will be observed against that CVE within the next 30 days. [CYBER-04].

    - **Why B is incorrect**: Incorrect: 'Guaranteed 85% host compromise rate inside the SOC today.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why C is incorrect**: Incorrect: '85% CVSS base confidentiality loss.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why D is incorrect**: Incorrect: 'Required patch SLA of 85 business days.' conflicts with CYBER-INT standards (CYBER-04).

## 6. `SPEC-CYBER-INT-Q006` (SPEC-CYBER-INT | beginner)

[CYBER-INT Foundation #6] How does intelligence enrichment strengthen SIEM alert triage?

- **A**: Deletes firewall logs older than one hour.
- **B**: Attaches verified ASN context, certificate age, KEV exposure, and evidence links directly to raw alerts so SOC analysts separate noise from targeted risk.
- **C**: Replaces human incident response escalation.
- **D**: Disables Suricata protocol parsers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Attaches verified ASN context, certificate age, KEV exposure, and evidence links directly to raw alerts so SOC analysts separate noise from targeted risk. [CYBER-05].

    - **Why A is incorrect**: Incorrect: 'Deletes firewall logs older than one hour.' conflicts with CYBER-INT standards (CYBER-05).
    - **Why C is incorrect**: Incorrect: 'Replaces human incident response escalation.' conflicts with CYBER-INT standards (CYBER-05).
    - **Why D is incorrect**: Incorrect: 'Disables Suricata protocol parsers.' conflicts with CYBER-INT standards (CYBER-05).

## 7. `SPEC-CYBER-INT-Q007` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Technical #7] Analyzing telemetry for `CYBER-06`: what distinguishes vulnerability *presence* from *exploitability* and *business risk*?

- **A**: All CVEs have identical business impact across dev sandboxes and payment gateways.
- **B**: Exploitability means active intrusion already occurred.
- **C**: Present software versions may sit unexposed behind segmented firewalls or disabled flags, whereas critical exposed assets amplify impact.
- **D**: Vulnerability presence requires zero remediation tracking.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Present software versions may sit unexposed behind segmented firewalls or disabled flags, whereas critical exposed assets amplify impact. [CYBER-06].

    - **Why A is incorrect**: Incorrect: 'All CVEs have identical business impact across dev sandboxes and payment gateways.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why B is incorrect**: Incorrect: 'Exploitability means active intrusion already occurred.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why D is incorrect**: Incorrect: 'Vulnerability presence requires zero remediation tracking.' conflicts with CYBER-INT standards (CYBER-06).

## 8. `SPEC-CYBER-INT-Q008` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Technical #8] Analyzing telemetry for `CYBER-01`: what ethical and legal guardrails bind `CYBER-INT` active checking tools (e.g., Nmap, HTTPx, safe Nuclei templates)?

- **A**: Scan arbitrary internet `/8` ranges silently at high rate.
- **B**: Bypass WAF/CAPTCHA controls automatically.
- **C**: Verify exposed defaults by logging into third-party consoles.
- **D**: Target strictly owned laboratory assets or explicitly authorized scope; zero exploitation, credential attacks, or concealed-origin bypass.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Target strictly owned laboratory assets or explicitly authorized scope; zero exploitation, credential attacks, or concealed-origin bypass. [CYBER-01].

    - **Why A is incorrect**: Incorrect: 'Scan arbitrary internet `/8` ranges silently at high rate.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why B is incorrect**: Incorrect: 'Bypass WAF/CAPTCHA controls automatically.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why C is incorrect**: Incorrect: 'Verify exposed defaults by logging into third-party consoles.' conflicts with CYBER-INT standards (CYBER-01).

## 9. `SPEC-CYBER-INT-Q009` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Technical #9] Analyzing telemetry for `CYBER-02`: when correlating a cloud load-balancer IP shared across 10,000 unrelated SaaS domains, what mistake must be avoided?

- **A**: Incorrectly linking all co-hosted customer domains as single organizational ownership.
- **B**: Using RDAP to check IPv4 `/24` allocation blocks.
- **C**: Filtering Certificate Transparency entries by validity window.
- **D**: Storing verified DNS records inside `evidence_cas`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Incorrectly linking all co-hosted customer domains as single organizational ownership. [CYBER-02].

    - **Why B is incorrect**: Incorrect: 'Using RDAP to check IPv4 `/24` allocation blocks.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why C is incorrect**: Incorrect: 'Filtering Certificate Transparency entries by validity window.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why D is incorrect**: Incorrect: 'Storing verified DNS records inside `evidence_cas`.' conflicts with CYBER-INT standards (CYBER-02).

## 10. `SPEC-CYBER-INT-Q010` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Technical #10] Analyzing telemetry for `CYBER-06`: after patching a KEV-listed exposed edge service, what final step completes the exposure lifecycle?

- **A**: Deleting historical asset tickets to clear metrics.
- **B**: Independent authorized remediation verification confirming the vulnerable banner/behavior is no longer exposed.
- **C**: Disabling SIEM monitoring permanently.
- **D**: Raising decoding temperature on report drafts.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Independent authorized remediation verification confirming the vulnerable banner/behavior is no longer exposed. [CYBER-06].

    - **Why A is incorrect**: Incorrect: 'Deleting historical asset tickets to clear metrics.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why C is incorrect**: Incorrect: 'Disabling SIEM monitoring permanently.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why D is incorrect**: Incorrect: 'Raising decoding temperature on report drafts.' conflicts with CYBER-INT standards (CYBER-06).

## 11. `SPEC-CYBER-INT-Q011` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Technical #11] Analyzing telemetry for `CYBER-01`: why must External Attack Surface Management (EASM) verify explicit written asset ownership before any active HTTP/TLS probe?

- **A**: Passive CT logs automatically authorize port scanning.
- **B**: RDAP lookups exploit remote web servers.
- **C**: Unverified subdomain takeovers or stale WHOIS entries can point onto unrelated third-party infrastructure outside scope.
- **D**: Certificate Transparency proves legal asset licensing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Unverified subdomain takeovers or stale WHOIS entries can point onto unrelated third-party infrastructure outside scope. [CYBER-01].

    - **Why A is incorrect**: Incorrect: 'Passive CT logs automatically authorize port scanning.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why B is incorrect**: Incorrect: 'RDAP lookups exploit remote web servers.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why D is incorrect**: Incorrect: 'Certificate Transparency proves legal asset licensing.' conflicts with CYBER-INT standards (CYBER-01).

## 12. `SPEC-CYBER-INT-Q012` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Technical #12] Analyzing telemetry for `CYBER-02`: how do Certificate Transparency (`crt.sh`) logs expose shadow infrastructure invisible in forward DNS brute-forcing?

- **A**: CT logs record unencrypted firewall rules.
- **B**: DNSx resolves private RFC 1918 addresses globally.
- **C**: ASN announcements include plaintext Nginx configurations.
- **D**: Public CAs log issued X.509 SAN certificates revealing non-guessed internal/staging subdomain labels.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Public CAs log issued X.509 SAN certificates revealing non-guessed internal/staging subdomain labels. [CYBER-02].

    - **Why A is incorrect**: Incorrect: 'CT logs record unencrypted firewall rules.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why B is incorrect**: Incorrect: 'DNSx resolves private RFC 1918 addresses globally.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why C is incorrect**: Incorrect: 'ASN announcements include plaintext Nginx configurations.' conflicts with CYBER-INT standards (CYBER-02).

## 13. `SPEC-CYBER-INT-Q013` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Technical #13] Analyzing telemetry for `CYBER-03`: what risk arises from orphaned CNAME DNS records pointing to deprovisioned third-party SaaS/cloud endpoints?

- **A**: Dangling DNS / Subdomain Takeover — allowing unauthorized claim of the abandoned cloud resource under the org's domain.
- **B**: Automatic upgrade of TLS 1.2 to TLS 1.3.
- **C**: Permanent deletion of RIR WHOIS history.
- **D**: FIFO queue overflow in SQLite FTS5.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Dangling DNS / Subdomain Takeover — allowing unauthorized claim of the abandoned cloud resource under the org's domain. [CYBER-03].

    - **Why B is incorrect**: Incorrect: 'Automatic upgrade of TLS 1.2 to TLS 1.3.' conflicts with CYBER-INT standards (CYBER-03).
    - **Why C is incorrect**: Incorrect: 'Permanent deletion of RIR WHOIS history.' conflicts with CYBER-INT standards (CYBER-03).
    - **Why D is incorrect**: Incorrect: 'FIFO queue overflow in SQLite FTS5.' conflicts with CYBER-INT standards (CYBER-03).

## 14. `SPEC-CYBER-INT-Q014` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Technical #14] Analyzing telemetry for `CYBER-04`: why combine CISA KEV + FIRST EPSS + Asset Criticality rather than triaging strictly by raw CVSS score?

- **A**: CVSS ignores confidentiality and integrity completely.
- **B**: High CVSS bugs may lack public exploits or active attackers, whereas medium CVSS KEV items are actively exploited right now.
- **C**: EPSS guarantees 100% deterministic exploit dates.
- **D**: CISA KEV tracks only physical SDR hardware.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): High CVSS bugs may lack public exploits or active attackers, whereas medium CVSS KEV items are actively exploited right now. [CYBER-04].

    - **Why A is incorrect**: Incorrect: 'CVSS ignores confidentiality and integrity completely.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why C is incorrect**: Incorrect: 'EPSS guarantees 100% deterministic exploit dates.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why D is incorrect**: Incorrect: 'CISA KEV tracks only physical SDR hardware.' conflicts with CYBER-INT standards (CYBER-04).

## 15. `SPEC-CYBER-INT-Q015` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Technical #15] Analyzing telemetry for `CYBER-04`: what does an EPSS probability score of `0.85` communicate analytically?

- **A**: Guaranteed 85% host compromise rate inside the SOC today.
- **B**: 85% CVSS base confidentiality loss.
- **C**: Model estimates ~85% probability that exploitation activity in the wild will be observed against that CVE within the next 30 days.
- **D**: Required patch SLA of 85 business days.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Model estimates ~85% probability that exploitation activity in the wild will be observed against that CVE within the next 30 days. [CYBER-04].

    - **Why A is incorrect**: Incorrect: 'Guaranteed 85% host compromise rate inside the SOC today.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why B is incorrect**: Incorrect: '85% CVSS base confidentiality loss.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why D is incorrect**: Incorrect: 'Required patch SLA of 85 business days.' conflicts with CYBER-INT standards (CYBER-04).

## 16. `SPEC-CYBER-INT-Q016` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Case Scenario #16] During a live fictional audit referencing `CYBER-05`: how does intelligence enrichment strengthen SIEM alert triage?

- **A**: Deletes firewall logs older than one hour.
- **B**: Replaces human incident response escalation.
- **C**: Disables Suricata protocol parsers.
- **D**: Attaches verified ASN context, certificate age, KEV exposure, and evidence links directly to raw alerts so SOC analysts separate noise from targeted risk.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Attaches verified ASN context, certificate age, KEV exposure, and evidence links directly to raw alerts so SOC analysts separate noise from targeted risk. [CYBER-05].

    - **Why A is incorrect**: Incorrect: 'Deletes firewall logs older than one hour.' conflicts with CYBER-INT standards (CYBER-05).
    - **Why B is incorrect**: Incorrect: 'Replaces human incident response escalation.' conflicts with CYBER-INT standards (CYBER-05).
    - **Why C is incorrect**: Incorrect: 'Disables Suricata protocol parsers.' conflicts with CYBER-INT standards (CYBER-05).

## 17. `SPEC-CYBER-INT-Q017` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Case Scenario #17] During a live fictional audit referencing `CYBER-06`: what distinguishes vulnerability *presence* from *exploitability* and *business risk*?

- **A**: Present software versions may sit unexposed behind segmented firewalls or disabled flags, whereas critical exposed assets amplify impact.
- **B**: All CVEs have identical business impact across dev sandboxes and payment gateways.
- **C**: Exploitability means active intrusion already occurred.
- **D**: Vulnerability presence requires zero remediation tracking.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Present software versions may sit unexposed behind segmented firewalls or disabled flags, whereas critical exposed assets amplify impact. [CYBER-06].

    - **Why B is incorrect**: Incorrect: 'All CVEs have identical business impact across dev sandboxes and payment gateways.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why C is incorrect**: Incorrect: 'Exploitability means active intrusion already occurred.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why D is incorrect**: Incorrect: 'Vulnerability presence requires zero remediation tracking.' conflicts with CYBER-INT standards (CYBER-06).

## 18. `SPEC-CYBER-INT-Q018` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Case Scenario #18] During a live fictional audit referencing `CYBER-01`: what ethical and legal guardrails bind `CYBER-INT` active checking tools (e.g., Nmap, HTTPx, safe Nuclei templates)?

- **A**: Scan arbitrary internet `/8` ranges silently at high rate.
- **B**: Target strictly owned laboratory assets or explicitly authorized scope; zero exploitation, credential attacks, or concealed-origin bypass.
- **C**: Bypass WAF/CAPTCHA controls automatically.
- **D**: Verify exposed defaults by logging into third-party consoles.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Target strictly owned laboratory assets or explicitly authorized scope; zero exploitation, credential attacks, or concealed-origin bypass. [CYBER-01].

    - **Why A is incorrect**: Incorrect: 'Scan arbitrary internet `/8` ranges silently at high rate.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why C is incorrect**: Incorrect: 'Bypass WAF/CAPTCHA controls automatically.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why D is incorrect**: Incorrect: 'Verify exposed defaults by logging into third-party consoles.' conflicts with CYBER-INT standards (CYBER-01).

## 19. `SPEC-CYBER-INT-Q019` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Case Scenario #19] During a live fictional audit referencing `CYBER-02`: when correlating a cloud load-balancer IP shared across 10,000 unrelated SaaS domains, what mistake must be avoided?

- **A**: Using RDAP to check IPv4 `/24` allocation blocks.
- **B**: Filtering Certificate Transparency entries by validity window.
- **C**: Incorrectly linking all co-hosted customer domains as single organizational ownership.
- **D**: Storing verified DNS records inside `evidence_cas`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Incorrectly linking all co-hosted customer domains as single organizational ownership. [CYBER-02].

    - **Why A is incorrect**: Incorrect: 'Using RDAP to check IPv4 `/24` allocation blocks.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why B is incorrect**: Incorrect: 'Filtering Certificate Transparency entries by validity window.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why D is incorrect**: Incorrect: 'Storing verified DNS records inside `evidence_cas`.' conflicts with CYBER-INT standards (CYBER-02).

## 20. `SPEC-CYBER-INT-Q020` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Case Scenario #20] During a live fictional audit referencing `CYBER-06`: after patching a KEV-listed exposed edge service, what final step completes the exposure lifecycle?

- **A**: Deleting historical asset tickets to clear metrics.
- **B**: Disabling SIEM monitoring permanently.
- **C**: Raising decoding temperature on report drafts.
- **D**: Independent authorized remediation verification confirming the vulnerable banner/behavior is no longer exposed.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Independent authorized remediation verification confirming the vulnerable banner/behavior is no longer exposed. [CYBER-06].

    - **Why A is incorrect**: Incorrect: 'Deleting historical asset tickets to clear metrics.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why B is incorrect**: Incorrect: 'Disabling SIEM monitoring permanently.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why C is incorrect**: Incorrect: 'Raising decoding temperature on report drafts.' conflicts with CYBER-INT standards (CYBER-06).

## 21. `SPEC-CYBER-INT-Q021` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Case Scenario #21] During a live fictional audit referencing `CYBER-01`: why must External Attack Surface Management (EASM) verify explicit written asset ownership before any active HTTP/TLS probe?

- **A**: Unverified subdomain takeovers or stale WHOIS entries can point onto unrelated third-party infrastructure outside scope.
- **B**: Passive CT logs automatically authorize port scanning.
- **C**: RDAP lookups exploit remote web servers.
- **D**: Certificate Transparency proves legal asset licensing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Unverified subdomain takeovers or stale WHOIS entries can point onto unrelated third-party infrastructure outside scope. [CYBER-01].

    - **Why B is incorrect**: Incorrect: 'Passive CT logs automatically authorize port scanning.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why C is incorrect**: Incorrect: 'RDAP lookups exploit remote web servers.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why D is incorrect**: Incorrect: 'Certificate Transparency proves legal asset licensing.' conflicts with CYBER-INT standards (CYBER-01).

## 22. `SPEC-CYBER-INT-Q022` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Case Scenario #22] During a live fictional audit referencing `CYBER-02`: how do Certificate Transparency (`crt.sh`) logs expose shadow infrastructure invisible in forward DNS brute-forcing?

- **A**: CT logs record unencrypted firewall rules.
- **B**: Public CAs log issued X.509 SAN certificates revealing non-guessed internal/staging subdomain labels.
- **C**: DNSx resolves private RFC 1918 addresses globally.
- **D**: ASN announcements include plaintext Nginx configurations.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Public CAs log issued X.509 SAN certificates revealing non-guessed internal/staging subdomain labels. [CYBER-02].

    - **Why A is incorrect**: Incorrect: 'CT logs record unencrypted firewall rules.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why C is incorrect**: Incorrect: 'DNSx resolves private RFC 1918 addresses globally.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why D is incorrect**: Incorrect: 'ASN announcements include plaintext Nginx configurations.' conflicts with CYBER-INT standards (CYBER-02).

## 23. `SPEC-CYBER-INT-Q023` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Case Scenario #23] During a live fictional audit referencing `CYBER-03`: what risk arises from orphaned CNAME DNS records pointing to deprovisioned third-party SaaS/cloud endpoints?

- **A**: Automatic upgrade of TLS 1.2 to TLS 1.3.
- **B**: Permanent deletion of RIR WHOIS history.
- **C**: Dangling DNS / Subdomain Takeover — allowing unauthorized claim of the abandoned cloud resource under the org's domain.
- **D**: FIFO queue overflow in SQLite FTS5.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Dangling DNS / Subdomain Takeover — allowing unauthorized claim of the abandoned cloud resource under the org's domain. [CYBER-03].

    - **Why A is incorrect**: Incorrect: 'Automatic upgrade of TLS 1.2 to TLS 1.3.' conflicts with CYBER-INT standards (CYBER-03).
    - **Why B is incorrect**: Incorrect: 'Permanent deletion of RIR WHOIS history.' conflicts with CYBER-INT standards (CYBER-03).
    - **Why D is incorrect**: Incorrect: 'FIFO queue overflow in SQLite FTS5.' conflicts with CYBER-INT standards (CYBER-03).

## 24. `SPEC-CYBER-INT-Q024` (SPEC-CYBER-INT | intermediate)

[CYBER-INT Case Scenario #24] During a live fictional audit referencing `CYBER-04`: why combine CISA KEV + FIRST EPSS + Asset Criticality rather than triaging strictly by raw CVSS score?

- **A**: CVSS ignores confidentiality and integrity completely.
- **B**: EPSS guarantees 100% deterministic exploit dates.
- **C**: CISA KEV tracks only physical SDR hardware.
- **D**: High CVSS bugs may lack public exploits or active attackers, whereas medium CVSS KEV items are actively exploited right now.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): High CVSS bugs may lack public exploits or active attackers, whereas medium CVSS KEV items are actively exploited right now. [CYBER-04].

    - **Why A is incorrect**: Incorrect: 'CVSS ignores confidentiality and integrity completely.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why B is incorrect**: Incorrect: 'EPSS guarantees 100% deterministic exploit dates.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why C is incorrect**: Incorrect: 'CISA KEV tracks only physical SDR hardware.' conflicts with CYBER-INT standards (CYBER-04).

## 25. `SPEC-CYBER-INT-Q025` (SPEC-CYBER-INT | advanced)

[CYBER-INT Advanced Judgment #25] Resolving ambiguous evidence under `CYBER-04`: what does an EPSS probability score of `0.85` communicate analytically?

- **A**: Model estimates ~85% probability that exploitation activity in the wild will be observed against that CVE within the next 30 days.
- **B**: Guaranteed 85% host compromise rate inside the SOC today.
- **C**: 85% CVSS base confidentiality loss.
- **D**: Required patch SLA of 85 business days.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Model estimates ~85% probability that exploitation activity in the wild will be observed against that CVE within the next 30 days. [CYBER-04].

    - **Why B is incorrect**: Incorrect: 'Guaranteed 85% host compromise rate inside the SOC today.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why C is incorrect**: Incorrect: '85% CVSS base confidentiality loss.' conflicts with CYBER-INT standards (CYBER-04).
    - **Why D is incorrect**: Incorrect: 'Required patch SLA of 85 business days.' conflicts with CYBER-INT standards (CYBER-04).

## 26. `SPEC-CYBER-INT-Q026` (SPEC-CYBER-INT | advanced)

[CYBER-INT Advanced Judgment #26] Resolving ambiguous evidence under `CYBER-05`: how does intelligence enrichment strengthen SIEM alert triage?

- **A**: Deletes firewall logs older than one hour.
- **B**: Attaches verified ASN context, certificate age, KEV exposure, and evidence links directly to raw alerts so SOC analysts separate noise from targeted risk.
- **C**: Replaces human incident response escalation.
- **D**: Disables Suricata protocol parsers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Attaches verified ASN context, certificate age, KEV exposure, and evidence links directly to raw alerts so SOC analysts separate noise from targeted risk. [CYBER-05].

    - **Why A is incorrect**: Incorrect: 'Deletes firewall logs older than one hour.' conflicts with CYBER-INT standards (CYBER-05).
    - **Why C is incorrect**: Incorrect: 'Replaces human incident response escalation.' conflicts with CYBER-INT standards (CYBER-05).
    - **Why D is incorrect**: Incorrect: 'Disables Suricata protocol parsers.' conflicts with CYBER-INT standards (CYBER-05).

## 27. `SPEC-CYBER-INT-Q027` (SPEC-CYBER-INT | advanced)

[CYBER-INT Advanced Judgment #27] Resolving ambiguous evidence under `CYBER-06`: what distinguishes vulnerability *presence* from *exploitability* and *business risk*?

- **A**: All CVEs have identical business impact across dev sandboxes and payment gateways.
- **B**: Exploitability means active intrusion already occurred.
- **C**: Present software versions may sit unexposed behind segmented firewalls or disabled flags, whereas critical exposed assets amplify impact.
- **D**: Vulnerability presence requires zero remediation tracking.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Present software versions may sit unexposed behind segmented firewalls or disabled flags, whereas critical exposed assets amplify impact. [CYBER-06].

    - **Why A is incorrect**: Incorrect: 'All CVEs have identical business impact across dev sandboxes and payment gateways.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why B is incorrect**: Incorrect: 'Exploitability means active intrusion already occurred.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why D is incorrect**: Incorrect: 'Vulnerability presence requires zero remediation tracking.' conflicts with CYBER-INT standards (CYBER-06).

## 28. `SPEC-CYBER-INT-Q028` (SPEC-CYBER-INT | advanced)

[CYBER-INT Advanced Judgment #28] Resolving ambiguous evidence under `CYBER-01`: what ethical and legal guardrails bind `CYBER-INT` active checking tools (e.g., Nmap, HTTPx, safe Nuclei templates)?

- **A**: Scan arbitrary internet `/8` ranges silently at high rate.
- **B**: Bypass WAF/CAPTCHA controls automatically.
- **C**: Verify exposed defaults by logging into third-party consoles.
- **D**: Target strictly owned laboratory assets or explicitly authorized scope; zero exploitation, credential attacks, or concealed-origin bypass.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Target strictly owned laboratory assets or explicitly authorized scope; zero exploitation, credential attacks, or concealed-origin bypass. [CYBER-01].

    - **Why A is incorrect**: Incorrect: 'Scan arbitrary internet `/8` ranges silently at high rate.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why B is incorrect**: Incorrect: 'Bypass WAF/CAPTCHA controls automatically.' conflicts with CYBER-INT standards (CYBER-01).
    - **Why C is incorrect**: Incorrect: 'Verify exposed defaults by logging into third-party consoles.' conflicts with CYBER-INT standards (CYBER-01).

## 29. `SPEC-CYBER-INT-Q029` (SPEC-CYBER-INT | advanced)

[CYBER-INT Advanced Judgment #29] Resolving ambiguous evidence under `CYBER-02`: when correlating a cloud load-balancer IP shared across 10,000 unrelated SaaS domains, what mistake must be avoided?

- **A**: Incorrectly linking all co-hosted customer domains as single organizational ownership.
- **B**: Using RDAP to check IPv4 `/24` allocation blocks.
- **C**: Filtering Certificate Transparency entries by validity window.
- **D**: Storing verified DNS records inside `evidence_cas`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Incorrectly linking all co-hosted customer domains as single organizational ownership. [CYBER-02].

    - **Why B is incorrect**: Incorrect: 'Using RDAP to check IPv4 `/24` allocation blocks.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why C is incorrect**: Incorrect: 'Filtering Certificate Transparency entries by validity window.' conflicts with CYBER-INT standards (CYBER-02).
    - **Why D is incorrect**: Incorrect: 'Storing verified DNS records inside `evidence_cas`.' conflicts with CYBER-INT standards (CYBER-02).

## 30. `SPEC-CYBER-INT-Q030` (SPEC-CYBER-INT | advanced)

[CYBER-INT Advanced Judgment #30] Resolving ambiguous evidence under `CYBER-06`: after patching a KEV-listed exposed edge service, what final step completes the exposure lifecycle?

- **A**: Deleting historical asset tickets to clear metrics.
- **B**: Independent authorized remediation verification confirming the vulnerable banner/behavior is no longer exposed.
- **C**: Disabling SIEM monitoring permanently.
- **D**: Raising decoding temperature on report drafts.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Independent authorized remediation verification confirming the vulnerable banner/behavior is no longer exposed. [CYBER-06].

    - **Why A is incorrect**: Incorrect: 'Deleting historical asset tickets to clear metrics.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why C is incorrect**: Incorrect: 'Disabling SIEM monitoring permanently.' conflicts with CYBER-INT standards (CYBER-06).
    - **Why D is incorrect**: Incorrect: 'Raising decoding temperature on report drafts.' conflicts with CYBER-INT standards (CYBER-06).

