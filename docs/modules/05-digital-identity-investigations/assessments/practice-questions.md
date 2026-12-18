# Module 05: Digital Identity Investigations Assessment

Total verified original practice questions: **50**.
Run interactively via CLI: `.venv/bin/osint-exam --module 05 --count 10`.

## 1. `M05-Q001` (GOSI-OBJ-04 | beginner)

Which statement best distinguishes a scoped identity identifier from a mutable profile attribute?

- **A**: A scoped identifier uniquely denotes an account inside a platform namespace at a point in time, whereas mutable attributes like bios or display names can be changed or copied at zero cost.
- **B**: A mutable attribute cannot be edited after account creation.
- **C**: A scoped identifier proves real-world legal identity across all websites globally.
- **D**: Display names are cryptographically signed by ICANN.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Scoped identifiers (e.g., an account ID or domain email) anchor a namespace record, whereas display names and biographies are trivial for impersonators to duplicate.

    - **Why B is incorrect**: Bios, titles, and display names are freely editable.
    - **Why C is incorrect**: Usernames and account IDs are isolated per platform namespace.
    - **Why D is incorrect**: ICANN does not sign social profile display names.

## 2. `M05-Q002` (GOSI-OBJ-04 | beginner)

Why are cellular phone numbers classified as semi-persistent or temporary rather than permanent individual identifiers?

- **A**: Telecom carriers recycle dormant or unpaid numbers and reassign them to unrelated subscribers, and users port numbers across carriers.
- **B**: E.164 country codes rotate weekly.
- **C**: Phone numbers cannot contain more than 7 digits.
- **D**: SMS providers encrypt area codes randomly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Carrier churn reassigns MSISDNs after grace periods, so historical directory links can collide with a new owner.

    - **Why B is incorrect**: ITU-T E.164 country calling codes are stable long-term.
    - **Why C is incorrect**: E.164 numbers reach up to 15 digits.
    - **Why D is incorrect**: Area codes are plain numbering prefixes, not encrypted.

## 3. `M05-Q003` (GOSI-OBJ-04 | beginner)

Why does an outbound link from a social profile bio to `https://northwind-civic.example` fail to verify employment on its own?

- **A**: Any user can paste an unrelated organization's URL into their bio (unidirectional claim); bidirectional verification requires the official domain to link back or sign a proof.
- **B**: HTTPS prevents browsers from reading bio links.
- **C**: RFC 2606 forbids hyperlinks in JSON profiles.
- **D**: DNS TXT records block social websites.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Only a reciprocal link published on the verified organizational domain (or a cryptographic signature tied to its key) prevents arbitrary self-assertion.

    - **Why B is incorrect**: HTTPS encrypts transport, not profile visibility.
    - **Why C is incorrect**: RFC 2606 reserves example domain names; it does not restrict hyperlinks.
    - **Why D is incorrect**: DNS TXT records publish metadata passively.

## 4. `M05-Q004` (GOSI-OBJ-04 | beginner)

Which fictional North American phone range is officially reserved for synthetic demonstrations so real subscribers are never harmed?

- **A**: `+1-555-0100` through `+1-555-0199`
- **B**: `+1-212-555-1212`
- **C**: `+1-800-000-0001`
- **D**: `+1-415-900-0000`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    NANPA reserves `555-0100` through `555-0199` strictly for fictional/drama media and synthetic testing.

    - **Why B is incorrect**: `555-1212` has historically been active directory assistance.
    - **Why C is incorrect**: Toll-free ranges contain real active business lines.
    - **Why D is incorrect**: Active geographic area code blocks can belong to real subscribers.

## 5. `M05-Q005` (GOSI-OBJ-04 | beginner)

Under RFC 5233 email sub-addressing, how should `morgan.ellis+vendor@northwind-civic.example` be handled during record linkage?

- **A**: Preserve the verbatim raw email for forensic provenance while computing a separate normalized `morgan.ellis@northwind-civic.example` matching column.
- **B**: Delete `+vendor` permanently from all evidence files.
- **C**: Reject the address as malformed RFC 5322 syntax.
- **D**: Replace the domain with `example.com`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Retaining the original string preserves which disclosure/service tagged `+vendor`, while a derived canonical column recovers matches against untagged records.

    - **Why B is incorrect**: Mutating raw evidence destroys chain-of-custody source attribution.
    - **Why C is incorrect**: `+` is valid in RFC 5322 local-parts and standardized by RFC 5233.
    - **Why D is incorrect**: Changing domains breaks organizational identity context.

## 6. `M05-Q006` (GOSI-OBJ-04 | beginner)

What does the Sherlock username enumeration tool actually verify when it reports a `Found` hit?

- **A**: Only that a platform URL matched its configured HTTP status or page-text heuristic for that handle—NOT that the same person operates it.
- **B**: Verified real-world government ID linkage.
- **C**: Ownership of the underlying DNS registrar account.
- **D**: Shared IP address logs across platforms.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Username checkers probe public profile routes and apply status/text rules; common handles collide globally and SPA soft-404s cause false positives.

    - **Why B is incorrect**: Open web HTTP checks have no access to government identity verification.
    - **Why C is incorrect**: User handles on third-party platforms are unrelated to DNS registrars.
    - **Why D is incorrect**: Public HTTP probes cannot see platform server IP logs.

## 7. `M05-Q007` (GOSI-OBJ-01 | beginner)

What is the primary purpose of blocking (indexing) in entity resolution across large datasets?

- **A**: To avoid intractable $O(n^2)$ all-pairs fuzzy comparisons by grouping records that share cheap candidate keys first.
- **B**: To encrypt usernames using AES-256.
- **C**: To hide bystander PII from SQLite indexes.
- **D**: To intentionally force False Positives to zero without scoring.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    100,000 records imply ~5 billion pairs; blocking restricts expensive Levenshtein/Jaro-Winkler checks to plausible candidate buckets.

    - **Why B is incorrect**: Blocking keys partition records for candidate generation, not encryption.
    - **Why C is incorrect**: Bystander privacy requires redaction/access control, not blocking.
    - **Why D is incorrect**: Blocking boosts speed/scalability; precision requires proper scoring and thresholds.

## 8. `M05-Q008` (GOSI-OBJ-02 | beginner)

Under OSINT-ATLAS ethical standards and privacy-preserving workflows, why must bystander email addresses be scrubbed from stakeholder reports?

- **A**: Data minimization and proportionality require reporting only identities and attributes strictly necessary for the authorized intelligence requirement.
- **B**: Bystander emails break CSV UTF-8 encoding.
- **C**: Removing bystanders doubles string edit distance.
- **D**: Markdown prohibits `@` signs in headings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Minimizing collateral personal data protects unrelated third parties from unnecessary exposure while keeping Zone A raw vault custody intact.

    - **Why B is incorrect**: ASCII/UTF-8 handles email characters natively.
    - **Why C is incorrect**: Redaction affects output disclosure, not edit distance math.
    - **Why D is incorrect**: Markdown has no restriction on `@` characters.

## 9. `M05-Q009` (GOSI-OBJ-04 | beginner)

What does an ITU-T E.164 phone number always preserve when formatted canonically?

- **A**: A leading `+`, country calling code, and subscriber digits totaling at most 15 digits with zero formatting spaces or parentheses.
- **B**: Current live cellular carrier name.
- **C**: Exact subscriber home street address.
- **D**: Only US local 7-digit extensions.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Canonical E.164 standardizes `+` plus up to 15 digits, eliminating punctuation variance across international data sources.

    - **Why B is incorrect**: Number portability decouples static prefixes from current carriers.
    - **Why C is incorrect**: Numbering prefixes do not encode live street locations.
    - **Why D is incorrect**: E.164 is international and includes the country code.

## 10. `M05-Q010` (GOSI-OBJ-04 | beginner)

Which HIBP practice allows verifying if a password appeared in known breaches without transmitting the password or full hash?

- **A**: Sending only the first 5 hexadecimal characters of the SHA-1 hash (`k`-anonymity range query) and matching the 35-char suffix locally.
- **B**: Running an SMTP VRFY command against the mail server.
- **C**: Downloading plaintext stealer archives onto a personal workstation.
- **D**: Sending cleartext credentials inside a URL query string.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    The 5-hex prefix maps to ~700–1,000 unrelated candidate hashes returned by `/range/{prefix}`, keeping the 35-char suffix private locally.

    - **Why B is incorrect**: SMTP probes check mail routing, not password exposure, and are intrusive.
    - **Why C is incorrect**: Collecting raw leaked credential dumps breaches ethical and legal policy.
    - **Why D is incorrect**: Transmitting cleartext secrets compromises security immediately.

## 11. `M05-Q011` (GOSI-OBJ-03 | intermediate)

What is the exact Levenshtein edit distance between `jon` and `john`?

- **A**: 1
- **B**: 0
- **C**: 2
- **D**: 4

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Inserting `h` once transforms `jon` into `john`, giving Levenshtein distance `1` (normalized similarity `1 - 1/4 = 0.75`).

    - **Why B is incorrect**: Distance 0 only occurs for identical strings.
    - **Why C is incorrect**: No second edit is required beyond inserting `h`.
    - **Why D is incorrect**: Length 4 is the maximum possible distance on totally disjoint 4-char strings.

## 12. `M05-Q012` (GOSI-OBJ-03 | intermediate)

Why does pure Levenshtein ratio perform poorly when comparing `'Morgan Ellis'` and `'Ellis, Morgan'`?

- **A**: Levenshtein is position-dependent and counts shifted first/last tokens as wholesale deletions and insertions; token-sort or Jaccard metrics resolve reordering cleanly.
- **B**: Levenshtein cannot process ASCII spaces.
- **C**: Commas cause Python integer overflow.
- **D**: Levenshtein ignores uppercase letters automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Swapping multi-word order penalizes character-edit distance heavily even though the exact same tokens appear in both names.

    - **Why B is incorrect**: Spaces are treated as ordinary characters in edit distance.
    - **Why C is incorrect**: Commas simply count as a 1-char difference.
    - **Why D is incorrect**: Standard Levenshtein is case-sensitive unless normalized first.

## 13. `M05-Q013` (GOSI-OBJ-04 | intermediate)

In Jaro-Winkler similarity, what scaling bias explains why `smithson` and `smithfield` can score unexpectedly high (~0.83)?

- **A**: Winkler's prefix bonus boosts strings sharing up to 4 identical leading characters (`smit`) disproportionately on short surname strings.
- **B**: Jaro-Winkler hashes only the last character.
- **C**: Winkler normalizes strings via Soundex consonants only.
- **D**: Prefix scaling subtracts 0.5 for common roots.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Because Winkler adds `l * 0.1 * (1 - J)` for `l <= 4` matching prefix characters, unrelated words sharing a 4-letter root (`smit`) get inflated.

    - **Why B is incorrect**: Jaro compares characters across a half-length sliding window.
    - **Why C is incorrect**: Soundex is a separate phonetic encoding.
    - **Why D is incorrect**: Prefix scaling increases similarity rather than subtracting.

## 14. `M05-Q014` (GOSI-OBJ-04 | intermediate)

Which comparison rule is most appropriate when matching two `phone_e164` fields in `entity_resolver`?

- **A**: Exact equality after canonicalizing to E.164 (never fuzzy edit distance).
- **B**: Levenshtein similarity >= 0.85 so `+15550101` links to `+15550102`.
- **C**: Token Jaccard over area-code prefixes.
- **D**: Jaro-Winkler ignoring the last four subscriber digits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    A 1-digit difference in a telephone number (`...0101` vs `...0102`) denotes a completely different subscriber line; fuzzy distance on rigid IDs causes mass FPs.

    - **Why B is incorrect**: Sequential digits in a corporate block belong to distinct staff lines.
    - **Why C is incorrect**: Area codes collide across millions of people.
    - **Why D is incorrect**: The final subscriber digits are what identify an individual line.

## 15. `M05-Q015` (GOSI-OBJ-04 | intermediate)

Inspecting `Authentication-Results`, you see `spf=pass smtp.mailfrom=lookalike-northwind.example; dkim=pass header.d=lookalike-northwind.example; dmarc=fail header.from=northwind-civic.example`. How do you interpret this?

- **A**: The sender genuinely controls the lookalike domain (`lookalike-northwind.example`) and signed its own mail, while failing DMARC alignment against the spoofed `northwind-civic.example` header.
- **B**: Northwind Civic Systems' official server sent the message cleanly.
- **C**: DMARC failure means TLS encryption failed.
- **D**: DKIM keys expired in 1999.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Threat actors register lookalike domains with valid SPF/DKIM for their own infrastructure, triggering `dmarc=fail` only when `From:` tries to impersonate the real brand.

    - **Why B is incorrect**: `header.d` proves the signing domain was `lookalike-northwind.example`, not `northwind-civic.example`.
    - **Why C is incorrect**: DMARC checks domain identifier alignment, not TLS certificates.
    - **Why D is incorrect**: `dkim=pass` shows a valid cryptographic signature by the lookalike domain.

## 16. `M05-Q016` (GOSI-OBJ-04 | intermediate)

Why does Python's `phonenumbers.carrier.name_for_number()` sometimes misstate a subscriber's current carrier?

- **A**: Offline numbering tables store original regulatory block assignments and cannot reflect live Local/Mobile Number Portability (LNP/MNP) transfers.
- **B**: Python restricts integers to 8 digits.
- **C**: ITU deletes carrier databases monthly.
- **D**: It parses only UK landlines.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Portability allows customers to keep numbers across carriers or VoIP providers without altering static ITU/NANPA block tables.

    - **Why B is incorrect**: Python supports arbitrary-precision integers and strings.
    - **Why C is incorrect**: Block allocations update via releases; the gap is dynamic subscriber porting.
    - **Why D is incorrect**: `libphonenumber` metadata spans global ITU territories.

## 17. `M05-Q017` (GOSI-OBJ-04 | intermediate)

When checking whether an HTML email file (`suspicious.eml`) came from an impersonator, why should you parse it with Python's `email.message_from_bytes` instead of double-clicking to open in a live browser?

- **A**: Opening untrusted HTML online can execute scripts or trigger remote `<img src=...>` tracking pixels that leak your investigator IP and user-agent.
- **B**: Browsers convert SPF records into CSV automatically.
- **C**: Python deletes MIME attachments before hashing.
- **D**: HTML emails cannot contain `From:` headers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Passive local MIME inspection extracts headers and links safely without rendering active web fetches or tracking beacons.

    - **Why B is incorrect**: Browsers do not parse RFC 5322 email authentication headers natively.
    - **Why C is incorrect**: Read-only MIME parsing preserves raw bytes intact.
    - **Why D is incorrect**: All SMTP messages carry RFC 5322 headers wrapping HTML parts.

## 18. `M05-Q018` (GOSI-OBJ-03 | intermediate)

In SQLite multi-pass record blocking, why do analysts write `AND a.record_id < b.record_id` in the self-join condition?

- **A**: To emit each unique unordered candidate pair `(A, B)` once without self-pairs `(A, A)` or mirrored duplicates `(B, A)`.
- **B**: To force SQLite to drop all records matching exact emails.
- **C**: To convert UTC timestamps into integers.
- **D**: To bypass primary key constraints.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Restricting `a.record_id < b.record_id` visits strictly the upper triangle of candidate buckets cleanly, cutting duplicate work in half and preventing self-links.

    - **Why B is incorrect**: The join matches bucket keys while deduplicating pair orientation.
    - **Why C is incorrect**: String IDs order lexicographically without affecting timestamps.
    - **Why D is incorrect**: SELECT queries do not alter table constraints.

## 19. `M05-Q019` (GOSI-OBJ-04 | intermediate)

What happens in RapidFuzz if a script mixes `fuzz.ratio()` outputs (`0..100`) directly with `distance.JaroWinkler.similarity()` outputs (`0.0..1.0`) using equal weights `0.5`?

- **A**: `fuzz.ratio()` silently dominates the sum 100x over Jaro-Winkler because their numerical scales differ.
- **B**: RapidFuzz automatically converts both to percentages.
- **C**: Python raises a TypeError at import time.
- **D**: Both metrics cancel out to 0.0.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Always normalize `fuzz.*` by `/ 100.0` so every feature score lives cleanly in `[0.0, 1.0]` before computing weighted sums.

    - **Why B is incorrect**: `fuzz` returns `0..100` while `distance.*.similarity` returns `0..1` without auto-converting.
    - **Why C is incorrect**: Both are numeric floats, so addition runs silently with corrupt weights!
    - **Why D is incorrect**: Positive floats add up rather than canceling.

## 20. `M05-Q020` (GOSI-OBJ-04 | intermediate)

What critical operational security mistake occurs when an analyst clicks 'Run All Transforms' in Maltego CE on a sensitive client executive's personal email?

- **A**: Remote Transform Hub servers receive the confidential email selector over the network, leaking client investigation focus to third-party operators and flooding the graph with low-signal hubs.
- **B**: Maltego deletes local DNS resolver cache entries.
- **C**: Transforms automatically send emails to the target.
- **D**: Java locks read-only CSV files.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    External Hub transforms transmit entity strings to third-party servers, creating OPSEC and confidentiality risks alongside hairball supernodes.

    - **Why B is incorrect**: Transforms run application queries rather than purging OS DNS caches.
    - **Why C is incorrect**: Standard Hub transforms query passive APIs without emailing targets.
    - **Why D is incorrect**: The risk is external selector leakage and noise explosion, not file locks.

## 21. `M05-Q021` (GOSI-OBJ-03 | intermediate)

Why should `token_set_ratio` NOT be used unchecked to match short company names against multi-sentence descriptions?

- **A**: If all words of the shorter string (`Northwind Civic`) appear inside a long description, `token_set_ratio` returns `100.0` regardless of extraneous unrelated tokens.
- **B**: It strips vowels from every token.
- **C**: It counts punctuation twice.
- **D**: It requires at least 50 tokens.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Subset matches saturate `token_set_ratio` at 100%, so `Token Jaccard` (`|A&B| / |A|B|`) is preferred to penalize bloated mismatch tokens.

    - **Why B is incorrect**: Tokenization preserves letters intact.
    - **Why C is incorrect**: Tokenizers typically discard punctuation.
    - **Why D is incorrect**: It runs on any non-empty string.

## 22. `M05-Q022` (GOSI-OBJ-04 | intermediate)

What happens in SpiderFoot when an automated scan runs recursively across unverified handle lookups?

- **A**: One early false-positive handle collision feeds downstream modules (domains/emails/hosts), amplifying the initial error across the entire correlation graph.
- **B**: SpiderFoot automatically cross-checks birth years with local ground truth.
- **C**: Recursion limits HTTP traffic to 1 packet total.
- **D**: Every false positive auto-cancels inside SQLite.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Blind transitive chaining propagates Tier 3 collisions into secondary pivots unless analysts inspect and prune unverified hops.

    - **Why B is incorrect**: Automated OSINT scanners lack private ground truth.
    - **Why C is incorrect**: Recursive scanning multiplies rather than limits external requests.
    - **Why D is incorrect**: SQLite logs every emitted event without judging false-attribution logic.

## 23. `M05-Q023` (GOSI-OBJ-04 | intermediate)

Which Punycode-decoded indicator immediately suggests potential homograph impersonation against `northwind-civic.example`?

- **A**: `xn--nrthwind-civic-s9a.example` registered days before phishing outreach
- **B**: `portal.northwind-civic.example`
- **C**: `northwind-civic.example/careers`
- **D**: `mail.northwind-civic.example` listed in the domain's own MX record

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `xn--` prefixes indicate Internationalized Domain Names (IDNs) encoded via Punycode, often abused with Cyrillic/Latin visual lookalike characters.

    - **Why B is incorrect**: Subdomains under the verified parent domain are controlled by its DNS zone.
    - **Why C is incorrect**: URL paths under the verified domain originate from the legitimate site.
    - **Why D is incorrect**: MX hosts under the parent domain are standard mail infrastructure.

## 24. `M05-Q024` (GOSI-OBJ-03 | intermediate)

What role does the `Padding: true` HTTP header play in modern HIBP Pwned Passwords range queries?

- **A**: It appends dummy suffixes so returned response sizes become uniform, preventing passive observers from guessing hash prevalence from packet byte counts.
- **B**: It switches SHA-1 to plaintext.
- **C**: It unlocks unverified private stealer logs.
- **D**: It bypasses API TLS handshakes.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Response-length side channels could otherwise hint whether a 5-char prefix contained unusually popular hashes; padding flattens traffic volume.

    - **Why B is incorrect**: Hashes remain SHA-1 suffixes; plaintext never transfers.
    - **Why C is incorrect**: Range API queries aggregate password exposure counts only.
    - **Why D is incorrect**: HTTPS TLS remains mandatory.

## 25. `M05-Q025` (GOSI-OBJ-04 | intermediate)

Why does stripping `LEGAL_STOPWORDS` (`llc`, `inc`, `ltd`) before running Token Jaccard improve organization name matching?

- **A**: It prevents legal entity suffixes (`Harbor Freight LLC` vs `Harbor Freight Ltd`) from diluting shared substantive brand words.
- **B**: It confirms corporate registration jurisdiction legally.
- **C**: It converts organization names into E.164 integers.
- **D**: It hides shell companies automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Minor suffix variations or punctuation differences otherwise artificially lower Jaccard similarity while generic `Inc` tokens inflate unrelated company pairs (`Acme Inc` vs `Beta Inc`).

    - **Why B is incorrect**: Suffix stripping is a matching heuristic, not a legal jurisdiction determination.
    - **Why C is incorrect**: Organization tokens are alphabetic strings.
    - **Why D is incorrect**: Shell company detection requires corporate registry/beneficial-owner checks (`Module 09`).

## 26. `M05-Q026` (GOSI-OBJ-04 | intermediate)

Two records share the full name `Morgan Ellis` and handle `m_ellis_sec`. Record A shows `@northwind-civic.example` (Seattle, birth_year 1989), while Record B shows `@bristol-radio.example` (Bristol, birth_year 1974, joined 2017). What should `osint-resolve` assign?

- **A**: Apply conflict penalties for distinct organizational domains and incompatible birth years (`1989` vs `1974`), suppressing auto-linkage as a likely collision.
- **B**: Merge both automatically into one cluster with High Confidence.
- **C**: Delete Record B silently from raw evidence.
- **D**: Report Record B as an unauthorized insider threat immediately.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Hard chronological and verified-domain contradictions veto handle similarity cleanly and route collisions out of automated merges.

    - **Why B is incorrect**: Merging contradicts multiple independent attributes and creates false attribution.
    - **Why C is incorrect**: Retain excluded records in a collision exclusion log for auditability.
    - **Why D is incorrect**: An unrelated hobbyist sharing a handle is not an insider threat.

## 27. `M05-Q027` (GOSI-OBJ-04 | intermediate)

A brand-new social account (`created_utc = 9 days ago`) lists an analyst at `northwind-civic.example`. Checking `https://northwind-civic.example/team`, you see the official staff page links directly to that exact handle. How should you classify it?

- **A**: Likely legitimate new employee account corroborated by bidirectional organizational confirmation (avoid false-positive takedown).
- **B**: Guaranteed impersonation solely because account age is under 30 days.
- **C**: Confirmed compromised botnet controller.
- **D**: Invalid because the username contains underscores.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Short account tenure has an obvious legitimate explanation (recent hire/new profile), and verified bidirectional domain control confirms authenticity (`LAB-05-03`).

    - **Why B is incorrect**: Age alone cannot override bidirectional organizational proof.
    - **Why C is incorrect**: Zero bot or compromise evidence is present.
    - **Why D is incorrect**: Underscores are normal handle characters.

## 28. `M05-Q028` (GOSI-OBJ-04 | intermediate)

An executive-impersonation triage surfaces a 2018-era profile that posted car restoration photos until last month, then wiped its history, cloned an executive bio, and emailed invoice changes from `@tempmail.example`. What pattern does this illustrate?

- **A**: A compromised or purchased aged account repurposed to evade 'newly registered account' heuristics.
- **B**: A verified executive hobby transition.
- **C**: Standard corporate DMARC rotation.
- **D**: Normal RFC 5233 sub-addressing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Sudden identity/domain pivot atop older account creation timestamps plus off-platform disposable lures is classic repurposed-account fraud.

    - **Why B is incorrect**: Cloning an official bio alongside `@tempmail.example` wire changes conflicts strongly with legitimate staff.
    - **Why C is incorrect**: DMARC handles DNS email policy, not social profile hijacking.
    - **Why D is incorrect**: Plus sub-addressing is unrelated to account takeover.

## 29. `M05-Q029` (GOSI-OBJ-04 | intermediate)

During an authorized domain breach check for `northwind-civic.example`, an export accidentally includes a third-party `bystander@example.org` record. What is the proper handling procedure?

- **A**: Exclude `bystander@example.org` as out-of-scope, scrub it via text redaction before reporting, and focus remediation solely on in-scope accounts.
- **B**: Investigate `bystander@example.org`'s personal social accounts.
- **C**: Publish the raw unfiltered dump to all company staff.
- **D**: Attempt login verification against `example.org`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Data minimization and scope authorization require excluding and redacting out-of-scope third-party records immediately.

    - **Why B is incorrect**: Pivoting onto unauthorized third parties exceeds scope and breaches ethics.
    - **Why C is incorrect**: Broadcasting unredacted exposures causes collateral harm.
    - **Why D is incorrect**: Testing credentials on third-party systems is unauthorized access.

## 30. `M05-Q030` (GOSI-OBJ-01 | intermediate)

While researching a corporate officer, three separate commercial people-search aggregator websites display the exact same obsolete 2016 phone number. What analytical fallacy occurs if you mark it 'Confirmed by 3 Independent Sources'?

- **A**: Circular reporting / correlated aggregator amplification—brokers frequently ingest and mirror identical upstream feeds.
- **B**: Base-rate over-normalization.
- **C**: Symmetric key collision.
- **D**: Unicode NFKC truncation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Mirrored commercial feeds lack source independence and must be collapsed into a single unverified secondary cluster until primary verification succeeds.

    - **Why B is incorrect**: Base-rate errors concern population priors, not shared upstream data feeds.
    - **Why C is incorrect**: Cryptography is not involved in data-broker duplication.
    - **Why D is incorrect**: Unicode normalization handles character encodings, not source independence.

## 31. `M05-Q031` (GOSI-OBJ-04 | intermediate)

Two developer profiles use different handles (`alex_k_dev` vs `kestrel_dev_91`), share zero listed cities, yet both host identical custom SSH public keys and a PGP fingerprint signed by `northwind-civic.example`'s `security.txt` key. Which evidence tier applies?

- **A**: Tier 1 Cryptographic Anchor supporting High Confidence correlation despite surface handle differences.
- **B**: Tier 3 Weak Heuristic.
- **C**: Immediate innocent collision.
- **D**: Invalid unless usernames also match via Jaro-Winkler.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Shared verifiable cryptographic keys signed or anchored by controlled domain proofs vastly outweigh superficial username changes (which operators frequently vary across services).

    - **Why B is incorrect**: Cryptographic key proofs belong to Tier 1, not Tier 3.
    - **Why C is incorrect**: Cryptographic fingerprints have negligible chance collision.
    - **Why D is incorrect**: People deliberately rotate usernames while keeping developer signing keys.

## 32. `M05-Q032` (GOSI-OBJ-04 | intermediate)

An automated triage feed alerts that an employee's corporate email appeared in a 2020 marketing newsletter leak whose `DataClasses` list only `['Email addresses', 'Job titles']` (no passwords), and the employee already uses hardware FIDO2 MFA. What is the appropriate triage priority?

- **A**: Low–Medium priority (elevated targeted spear-phishing awareness), without disruptive emergency account suspension.
- **B**: Critical emergency password breach requiring immediate HR termination.
- **C**: Proof of active workstation malware.
- **D**: Evidence the employee ran credential stuffing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Because zero passwords leaked and FIDO2 MFA protects authentication, the primary residual risk is spear-phishing utilizing the leaked email and title.

    - **Why B is incorrect**: No credentials were exposed, and victims of third-party vendor leaks are not terminated for breach exposure.
    - **Why C is incorrect**: A third-party newsletter leak implies zero endpoint malware.
    - **Why D is incorrect**: Receiving marketing leaks shows exposure, not attacker activity.

## 33. `M05-Q033` (GOSI-OBJ-01 | intermediate)

In Analysis of Competing Hypotheses (ACH), a suspicious account reproduces an executive's real job title and public office city accurately. How useful is that clue for deciding between $H_1$ (real executive) and $H_2$ (impersonator)?

- **A**: Low diagnostic value because it is consistent with BOTH hypotheses—an impersonator copies public office details intentionally.
- **B**: Conclusive proof of $H_1$.
- **C**: Conclusive proof of $H_2$.
- **D**: Grounds to skip domain and timeline verification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    ACH focuses on diagnostic evidence that *contradicts* one hypothesis while sparing another; shared public biographical trivia fails to separate genuine users from impersonators.

    - **Why B is incorrect**: Biographical text copied from LinkedIn/press pages does not prove ownership.
    - **Why C is incorrect**: Genuine executives also list their true office and title.
    - **Why D is incorrect**: Low-diagnostic clues make technical verification *more* essential, not optional.

## 34. `M05-Q034` (GOSI-OBJ-04 | intermediate)

When preparing synthetic training identities for a university OSINT workshop, why is generating random 10-digit numbers like `415-823-XXXX` unacceptable?

- **A**: Arbitrary numbers in active area codes frequently map to innocent private subscribers, risking harassment and PII errors; always use reserved drama blocks (`+1-555-01xx`, `+44-7700-900xxx`).
- **B**: Python's `random` cannot output 10 digits.
- **C**: SQLite rejects area code `415`.
- **D**: Active area codes violate RFC 5233.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Fictional numbers outside official non-dialable drama reservations can accidentally direct dozens of students toward real citizens' phones.

    - **Why B is incorrect**: Python formats any integer cleanly.
    - **Why C is incorrect**: SQLite stores any string or number.
    - **Why D is incorrect**: RFC 5233 governs email sub-addressing, not telephony.

## 35. `M05-Q035` (GOSI-OBJ-02 | intermediate)

An analyst wants to summarize confidential investigative profiles containing synthetic corporate executive records using a free public consumer chatbot website. Why does OSINT-ATLAS forbid this?

- **A**: Sending unredacted case evidence to external third-party AI APIs leaks confidential client/subject artifacts outside the investigation security boundary.
- **B**: External AI chatbots reject Markdown headings.
- **C**: LLMs cannot read JSON files.
- **D**: Uploading local files voids the MIT license.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Operational security and privacy law forbid transmitting collected investigation evidence to external cloud inference services without authorization.

    - **Why B is incorrect**: Format compatibility is irrelevant to data confidentiality.
    - **Why C is incorrect**: Cloud models parse JSON readily—which is why leakage happens.
    - **Why D is incorrect**: This is an OPSEC and data-protection rule, not a software copyright issue.

## 36. `M05-Q036` (GOSI-OBJ-04 | intermediate)

Why should an organization's `support@northwind-civic.example` or `press@` mailbox NOT be treated as a single-person identity selector?

- **A**: Role-based mailboxes are shared across rotating teams over years; linking profiles through them creates false-merge supernodes.
- **B**: Role addresses violate RFC 5322.
- **C**: They never support MX records.
- **D**: They always point to disposable providers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Shared functional aliases bind to organizational desks rather than one persistent individual.

    - **Why B is incorrect**: `support@` is completely standard RFC 5322 syntax.
    - **Why C is incorrect**: Corporate role addresses use normal corporate MX routing.
    - **Why D is incorrect**: Corporate domains host legitimate role desks.

## 37. `M05-Q037` (GOSI-OBJ-04 | intermediate)

A domain portfolio analyst observes an account `elena.vasquez@example.org` alongside `elena.vasquez@northwind-civic.example`. Should a link between them be marked `High Confidence` based purely on the matching `local-part`?

- **A**: No—`example.org` represents an open webmail-tier namespace where anyone sharing a common name could register `elena.vasquez`; require corroborating anchors.
- **B**: Yes—matching local-parts guarantee identical operators regardless of domain.
- **C**: Yes—if both accounts were created in the same decade.
- **D**: No—because corporate addresses cannot end in `.example`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Common `firstname.lastname` local-parts on generic webmail domains have high collision rates globally.

    - **Why B is incorrect**: Local-part uniqueness is scoped strictly per domain, not across providers.
    - **Why C is incorrect**: Creation within the same 10-year window adds near-zero discrimination.
    - **Why D is incorrect**: `.example` is used intentionally as synthetic fixture notation in OSINT-ATLAS.

## 38. `M05-Q038` (GOSI-OBJ-01 | intermediate)

You receive a vendor phone line `(555) 014-8821` claimed to be in London, yet `0044 7700 900123` appears on the signed PDF contract. Why must automated checks normalize both to E.164 *and* note any country mismatch?

- **A**: Canonicalizing exposes `+15550148821` (NANP `+1`) vs `+447700900123` (`+44` UK), highlighting either dual offices or inconsistent disclosure needing verification.
- **B**: E.164 turns `+1` into `+44` automatically.
- **C**: Parentheses block SQLite insertion.
- **D**: The UK uses country code `+1`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Explicit country codes reveal regional numbering discrepancies obscured by inconsistent local formatting.

    - **Why B is incorrect**: E.164 preserves exact country calling codes (`+1` vs `+44`).
    - **Why C is incorrect**: SQLite stores raw punctuation easily, though matching fails without normalization.
    - **Why D is incorrect**: The UK country code is `+44`; `+1` is NANP.

## 39. `M05-Q039` (GOSI-OBJ-04 | intermediate)

After 30 minutes of rigorous OSINT across public registries, archives, and domains, zero verifiable links connect an anonymous comment handle to any corporate organization. What should the report state?

- **A**: State an explicit negative/inconclusive finding ('No verifiable link identified in open sources; do not attribute'), documenting queries checked as an Intelligence Gap.
- **B**: Pick the closest Jaro-Winkler match and downgrade wording slightly to 'Probably guilty'.
- **C**: Run unauthorized phishing lures to force an IP leak.
- **D**: Omit the negative search effort completely.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Negative closure prevents downstream false attribution and documents what sources were ruled out cleanly.

    - **Why B is incorrect**: Forcing low-evidence guesses violates objectivity and creates attribution harm.
    - **Why C is incorrect**: Active deception/exploitation against external targets is unethical and illegal.
    - **Why D is incorrect**: Leaving out negative controls masks investigation coverage.

## 40. `M05-Q040` (GOSI-OBJ-04 | intermediate)

In an archival screenshot, an account was named `harbor_watch` in 2022 and shows `harbor_audit_official` under the exact same numeric platform user ID in 2026. Why does comparing immutable numeric account IDs matter?

- **A**: Numeric platform IDs survive handle renames, proving account continuity across time, whereas handles can be renamed or claimed by someone else after surrender.
- **B**: Numeric IDs reveal home street coordinates.
- **C**: Platforms assign numeric IDs sequentially by birth year.
- **D**: Handles cannot change once created.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Immutable platform account IDs track continuity of the *account container* across username renames (note: still assess whether account ownership changed via compromise/sale!).

    - **Why B is incorrect**: Account IDs contain zero geolocation.
    - **Why C is incorrect**: IDs track platform registration order/sharding, not user DOB.
    - **Why D is incorrect**: Most major platforms allow handle modifications.

## 41. `M05-Q041` (GOSI-OBJ-03 | advanced)

Your `osint-eval-linkage` run against 1,000 synthetic pairs outputs `TP = 90`, `FP = 10`, `FN = 30`. What are Precision and Recall?

- **A**: Precision = `0.90` (`90/100`), Recall = `0.75` (`90/120`)
- **B**: Precision = `0.75`, Recall = `0.90`
- **C**: Precision = `0.90`, Recall = `0.90`
- **D**: Precision = `0.81`, Recall = `0.75`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Precision is `TP / (TP + FP) = 90 / 100 = 0.90`; Recall is `TP / (TP + FN) = 90 / 120 = 0.75` (yielding `F1 = 0.818`).

    - **Why B is incorrect**: This swaps Precision and Recall denominators.
    - **Why C is incorrect**: FN is 30 (`90+30=120`), not 10.
    - **Why D is incorrect**: `0.818` is the F1 score, not Precision.

## 42. `M05-Q042` (GOSI-OBJ-03 | advanced)

Lowering the decision threshold in `osint-resolve` from `0.85` to `0.55` produces: TP rises from `80` to `115`, while FP jumps from `2` to `85`. How should an attribution analyst interpret this change?

- **A**: Recall improved substantially, but Precision collapsed from `97.6%` to `57.5%`—making `0.55` unsafe for automated attribution (appropriate only as a wide clerical-review funnel).
- **B**: Both Precision and Recall improved simultaneously.
- **C**: FP = 85 means 85% of accounts are bots.
- **D**: The blocker failed to index candidate pairs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    At `0.55`, nearly 43% of emitted pairs (`85 / 200`) are false positives merging unrelated entities—unacceptable without human review.

    - **Why B is incorrect**: Precision fell dramatically from `80/82` (`97.6%`) to `115/200` (`57.5%`).
    - **Why C is incorrect**: False positives measure wrong entity links, not bot status.
    - **Why D is incorrect**: Finding 115 true positives confirms the blocker captured candidates.

## 43. `M05-Q043` (GOSI-OBJ-04 | advanced)

Why does blindly taking connected components across pairwise `osint-resolve` edges risk corrupting precision on a 10,000-record dataset?

- **A**: A single ambiguous bridge node `B` linking `A~B` and `B~C` transitively merges `A` and `C` even when `A` and `C` directly contradict each other on birth year or verified domain.
- **B**: Connected components drop exact email matches.
- **C**: Graph components reverse UTF-8 encoding.
- **D**: Connected components require $O(n^3)$ network requests.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Single-linkage transitive closure ignores non-adjacent contradictions (`A` vs `C`), creating snowball clusters until articulation points are audited.

    - **Why B is incorrect**: Connected components keep all input edges.
    - **Why C is incorrect**: Graph clustering operates on node IDs, not character encoding.
    - **Why D is incorrect**: BFS/DFS connected components run in linear time $O(|V| + |E|)$ locally.

## 44. `M05-Q044` (GOSI-OBJ-04 | advanced)

Consider the Base-Rate Fallacy: In a population of `1,000,000` users, `1,000` share the name `Jordan Patel`, and `0.5%` (`1/200`) of unrelated users list `Systems Auditor`. If you find one account matching both without a unique anchor, roughly how many false-positive homonyms match that profile?

- **A**: About `5` unrelated individuals (`1,000 * 0.005`), making the match insufficient without an independent technical selector.
- **B**: Zero—a `0.5%` attribute coincidence guarantees uniqueness.
- **C**: Exactly `500,000` users.
- **D**: Impossible to estimate without a paid API key.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Rare coincidences (`1/200`) multiplied by common base-rate homonym pools (`1,000`) yield multiple expected innocent matches.

    - **Why B is incorrect**: Evaluating `P(attribute | match)` while ignoring population size is the classic base-rate fallacy.
    - **Why C is incorrect**: `1,000 * 0.005 = 5`, not `500,000`.
    - **Why D is incorrect**: Basic expected-count estimation needs only arithmetic.

## 45. `M05-Q045` (GOSI-OBJ-03 | advanced)

Why does `osint-resolve` cap individual blocking buckets at `150` records by default instead of generating all pairs inside a 5,000-row bucket?

- **A**: A giant bucket (e.g., an ultra-common name stem or noisy missing token) generates `5,000 * 4,999 / 2 = 12.5M` quadratic comparisons from one noisy key, stalling execution for low-discrimination junk.
- **B**: SQLite crashes at `151` rows.
- **C**: RFC 2606 caps records per organization at 150.
- **D**: Jaro-Winkler fails above 150 bytes.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Super-buckets re-introduce quadratic explosion on low-entropy keys; bounding bucket fan-out keeps total runtime linear-scaled.

    - **Why B is incorrect**: SQLite scales easily to millions of rows.
    - **Why C is incorrect**: RFC 2606 defines reserved DNS names, not dataset sizes.
    - **Why D is incorrect**: Jaro-Winkler handles strings of arbitrary length.

## 46. `M05-Q046` (GOSI-OBJ-04 | advanced)

Look at an `osint-resolve` JSON output: `composite_score: 0.71, decision_band: clerical_review, feature_breakdown: {username_jw: 0.96, full_name_token_sort: 1.0, org_jaccard: 0.92, conflict_penalty: -0.30}, conflicts: ['birth_year_mismatch(1981!=1996)']`. Why is `decision_band` NOT `candidate_link`?

- **A**: Both the `-0.30` chronological penalty pushing score below `0.72` AND the non-empty `conflicts` list prevent automated linkage despite high text similarity.
- **B**: `username_jw` needed to equal `1.5`.
- **C**: JSON failed schema validation.
- **D**: Org Jaccard must always be zero.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Conflict-aware scoring refuses auto-links whenever hard non-compatible facts disagree, even when name/handle strings look nearly identical.

    - **Why B is incorrect**: Jaro-Winkler is strictly bounded in `[0.0, 1.0]`.
    - **Why C is incorrect**: The snippet is valid structured scorer output.
    - **Why D is incorrect**: Org overlap boosts score; the birth-year mismatch vetoed auto-link.

## 47. `M05-Q047` (GOSI-OBJ-03 | advanced)

When benchmarking entity resolution on 10,000 synthetic records, you drop blocking key `hs` (handle stem) and rely exclusively on exact `email_canonical`. What happens to Precision and Recall?

- **A**: Precision remains near `1.0`, while Recall drops noticeably because records where a person omitted email or changed domains are never placed in any candidate bucket.
- **B**: Recall jumps to `1.0` automatically.
- **C**: False Positives double immediately.
- **D**: Runtime slows by 100x.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Strict single-key blocking misses cross-platform observations lacking that field (reducing Recall), illustrating why multi-pass disjunctive blocking is critical.

    - **Why B is incorrect**: Dropping blocking passes reduces candidate coverage, lowering Recall.
    - **Why C is incorrect**: Strict email-only blocking suppresses ambiguous collisions (fewer FPs, not more).
    - **Why D is incorrect**: Fewer candidate pairs runs faster, at the cost of missed true links.

## 48. `M05-Q048` (GOSI-OBJ-04 | advanced)

What subtle flaw occurs in an organizational dataset if `score_record_pair` sets `email_exact` weight `0.50` WITHOUT re-normalizing active field weights when `email` is missing (`''`) across two records?

- **A**: Even if two records match `100%` on name, handle, org, and phone, their maximum achievable score caps at `0.50`, systematically rejecting valid links missing email fields (False Negatives).
- **B**: Scores exceed `1.50` automatically.
- **C**: Missing emails create False Positives.
- **D**: Jaro-Winkler divides by zero.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Distinguishing 'attribute missing/unobserved' from 'attribute observed and conflicting' requires normalizing over present fields (or using log-likelihood ratios ignoring missing fields) rather than treating blanks as hard contradictions.

    - **Why B is incorrect**: Fixed weights summing to 1.0 cap below 1.0 when zero-scored.
    - **Why C is incorrect**: Penalizing blanks reduces Recall (more FNs), rather than creating FPs.
    - **Why D is incorrect**: Division by zero occurs only if lengths aren't guarded.

## 49. `M05-Q049` (GOSI-OBJ-04 | advanced)

While auditing Gephi graph output from a noisy identity scrape, an executive demands action against Account X because ForceAtlas2 placed Account X physically close to a flagged scammer node in the image. What visual fallacy is occurring?

- **A**: Interpreting stochastic force-directed layout proximity—which shifts with repulsive constants and weak edges—as verified identity or conspiracy proof.
- **B**: Levenshtein prefix inflation.
- **C**: E.164 truncation.
- **D**: RFC 5233 folding.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Force-directed node coordinates depend on initialization and weak edge weights; visual clustering must never substitute for thresholded evidence and ACH inspection.

    - **Why B is incorrect**: String similarity operates before layout physics.
    - **Why C is incorrect**: Telephony formatting does not alter Gephi layout coordinates.
    - **Why D is incorrect**: Sub-addressing relates to emails, not graph force algorithms.

## 50. `M05-Q050` (GOSI-OBJ-01 | advanced)

Which combination of evidence justifies reporting 'High Confidence Same-Entity Attribution' between two external accounts?

- **A**: Converging independent evidence including a Tier 1/2 cryptographic or bidirectional domain anchor, zero unresolved chronological/domain contradictions, and explicit ACH rejection of collision and impersonation.
- **B**: A numeric Jaro-Winkler handle match of `0.94` plus matching city keywords.
- **C**: Three commercial people-search sites listing identical unverified profiles.
- **D**: Identical full names combined with matching favorite hashtags.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    High-confidence attribution demands independent technical/bidirectional corroboration alongside falsification of collision (`H0`) and impersonation (`H2`).

    - **Why B is incorrect**: Textual handle similarity + city suffers high collision risk.
    - **Why C is incorrect**: Three mirrored data brokers equal one unverified secondary feed.
    - **Why D is incorrect**: Full names and hashtags are weak, high-collision circumstantial clues.

