# DFIR-OSINT Specialization Assessment (Digital Forensics and Investigative OSINT)

Total verified original practice questions: **30**.
Run interactively via CLI: `.venv/bin/osint-exam --module SPEC-DFIR-OSINT --count 10`.

## 1. `SPEC-DFIR-OSINT-Q001` (SPEC-DFIR-OSINT | beginner)

[DFIR Foundation #1] Why must forensic acquisition preserve original bit-identical artifacts and verify SHA-256 digests before analysis?

- **A**: Demonstrates chain-of-custody integrity proving examination steps did not alter underlying evidence.
- **B**: Compression removes EXIF GPS coordinates safely.
- **C**: SQLite automatically hashes binary ZIP files cleanly.
- **D**: Magic bytes verify email DKIM signatures.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Demonstrates chain-of-custody integrity proving examination steps did not alter underlying evidence. [DFIR-01].

    - **Why B is incorrect**: Incorrect: 'Compression removes EXIF GPS coordinates safely.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why C is incorrect**: Incorrect: 'SQLite automatically hashes binary ZIP files cleanly.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why D is incorrect**: Incorrect: 'Magic bytes verify email DKIM signatures.' conflicts with DFIR-OSINT standards (DFIR-01).

## 2. `SPEC-DFIR-OSINT-Q002` (SPEC-DFIR-OSINT | beginner)

[DFIR Foundation #2] Why inspect file magic bytes (e.g., `25 50 44 46` for `%PDF`) alongside filename extensions?

- **A**: Magic bytes decrypt AES-encrypted volumes.
- **B**: Extensions are trivially renamed; leading signatures verify true container format and catch disguised executables or archives.
- **C**: Filename extensions dictate kernel file permissions on Linux.
- **D**: Running `strings` modifies NTFS MFT timestamps safely.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Extensions are trivially renamed; leading signatures verify true container format and catch disguised executables or archives. [DFIR-02].

    - **Why A is incorrect**: Incorrect: 'Magic bytes decrypt AES-encrypted volumes.' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why C is incorrect**: Incorrect: 'Filename extensions dictate kernel file permissions on Linux.' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why D is incorrect**: Incorrect: 'Running `strings` modifies NTFS MFT timestamps safely.' conflicts with DFIR-OSINT standards (DFIR-02).

## 3. `SPEC-DFIR-OSINT-Q003` (SPEC-DFIR-OSINT | beginner)

[DFIR Foundation #3] When reading browser SQLite history/cookies databases on disk cleanly, what precaution prevents corrupting live WAL journals?

- **A**: Execute `VACUUM` directly on the live active profile database.
- **B**: Edit timestamps into UTC manually inside raw `.sqlite` bytes.
- **C**: Acquire an immutable read-only forensic copy including `-wal` and `-shm` companion files before querying.
- **D**: Delete `places.sqlite` indexes to speed up TShark.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Acquire an immutable read-only forensic copy including `-wal` and `-shm` companion files before querying. [DFIR-03].

    - **Why A is incorrect**: Incorrect: 'Execute `VACUUM` directly on the live active profile database.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why B is incorrect**: Incorrect: 'Edit timestamps into UTC manually inside raw `.sqlite` bytes.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why D is incorrect**: Incorrect: 'Delete `places.sqlite` indexes to speed up TShark.' conflicts with DFIR-OSINT standards (DFIR-03).

## 4. `SPEC-DFIR-OSINT-Q004` (SPEC-DFIR-OSINT | beginner)

[DFIR Foundation #4] Why can client HTTP/endpoint timestamps diverge from server or DNS logs during timeline reconstruction?

- **A**: IPv4 packets carry built-in atomic GPS clocks.
- **B**: MIME headers lock all hops to `America/New_York`.
- **C**: PCAP nanosecond headers overwrite local file mtimes.
- **D**: Endpoint CMOS clock skew, unconfigured timezones, and NTP drift produce chronological inversions unless normalized cleanly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Endpoint CMOS clock skew, unconfigured timezones, and NTP drift produce chronological inversions unless normalized cleanly. [DFIR-03].

    - **Why A is incorrect**: Incorrect: 'IPv4 packets carry built-in atomic GPS clocks.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why B is incorrect**: Incorrect: 'MIME headers lock all hops to `America/New_York`.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why C is incorrect**: Incorrect: 'PCAP nanosecond headers overwrite local file mtimes.' conflicts with DFIR-OSINT standards (DFIR-03).

## 5. `SPEC-DFIR-OSINT-Q005` (SPEC-DFIR-OSINT | beginner)

[DFIR Foundation #5] How can an OOXML `.docx` or `.xlsx` document leak hidden forensic intelligence?

- **A**: Underlying ZIP XML members contain revision authors, embedded thumbnails, template paths, and unrendered tracked deletions.
- **B**: Markdown files embed hidden ELF executables natively.
- **C**: SHA-256 hashes encode the author's full name.
- **D**: Magic bytes `89 50 4E 47` execute browser JavaScript.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Underlying ZIP XML members contain revision authors, embedded thumbnails, template paths, and unrendered tracked deletions. [DFIR-04].

    - **Why B is incorrect**: Incorrect: 'Markdown files embed hidden ELF executables natively.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why C is incorrect**: Incorrect: 'SHA-256 hashes encode the author's full name.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why D is incorrect**: Incorrect: 'Magic bytes `89 50 4E 47` execute browser JavaScript.' conflicts with DFIR-OSINT standards (DFIR-04).

## 6. `SPEC-DFIR-OSINT-Q006` (SPEC-DFIR-OSINT | beginner)

[DFIR Foundation #6] In Plaso / Timesketch super-timelines, why preserve original raw timestamps beside normalized UTC ISO-8601 values?

- **A**: Super-timelines drop UTC offsets automatically.
- **B**: Retains auditability over whether clock skew, DST shifts, or local offset ambiguity affected event ordering.
- **C**: ISO-8601 forbids timezone designators like `Z`.
- **D**: FFmpeg requires local system timezone strings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Retains auditability over whether clock skew, DST shifts, or local offset ambiguity affected event ordering. [DFIR-05].

    - **Why A is incorrect**: Incorrect: 'Super-timelines drop UTC offsets automatically.' conflicts with DFIR-OSINT standards (DFIR-05).
    - **Why C is incorrect**: Incorrect: 'ISO-8601 forbids timezone designators like `Z`.' conflicts with DFIR-OSINT standards (DFIR-05).
    - **Why D is incorrect**: Incorrect: 'FFmpeg requires local system timezone strings.' conflicts with DFIR-OSINT standards (DFIR-05).

## 7. `SPEC-DFIR-OSINT-Q007` (SPEC-DFIR-OSINT | intermediate)

[DFIR Technical #7] Analyzing telemetry for `DFIR-02`: what signature begins standard SQLite 3 database files inspected safely by `dfir_inspect_magic_bytes`?

- **A**: `ff d8 ff e0` (JPEG JFIF).
- **B**: `50 4b 03 04` (ZIP OOXML).
- **C**: `53 51 4c 69 74 65 20 66 6f 72 6d 61 74` ('SQLite format 3').
- **D**: `25 50 44 46` (PDF).

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): `53 51 4c 69 74 65 20 66 6f 72 6d 61 74` ('SQLite format 3'). [DFIR-02].

    - **Why A is incorrect**: Incorrect: '`ff d8 ff e0` (JPEG JFIF).' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why B is incorrect**: Incorrect: '`50 4b 03 04` (ZIP OOXML).' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why D is incorrect**: Incorrect: '`25 50 44 46` (PDF).' conflicts with DFIR-OSINT standards (DFIR-02).

## 8. `SPEC-DFIR-OSINT-Q008` (SPEC-DFIR-OSINT | intermediate)

[DFIR Technical #8] Analyzing telemetry for `DFIR-04`: when extracting embedded archives cleanly in software (`zipfile`/`tarfile`), what classic attack must be blocked?

- **A**: Causal decoder masking in attention heads.
- **B**: BGP AS-path prepending.
- **C**: Web Mercator high-latitude distortion.
- **D**: Zip-slip path traversal (`../../`) and zip-bomb decompression exhaustion.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Zip-slip path traversal (`../../`) and zip-bomb decompression exhaustion. [DFIR-04].

    - **Why A is incorrect**: Incorrect: 'Causal decoder masking in attention heads.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why B is incorrect**: Incorrect: 'BGP AS-path prepending.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why C is incorrect**: Incorrect: 'Web Mercator high-latitude distortion.' conflicts with DFIR-OSINT standards (DFIR-04).

## 9. `SPEC-DFIR-OSINT-Q009` (SPEC-DFIR-OSINT | intermediate)

[DFIR Technical #9] Analyzing telemetry for `DFIR-06`: why document free OSS alternatives (The Sleuth Kit, TShark, CyberChef, Autopsy) alongside commercial forensic suites?

- **A**: Ensures students without paid licenses verify identical low-level artifacts reproducibly.
- **B**: Commercial suites prohibit SHA-256 manifest verification.
- **C**: Autopsy replaces Linux filesystems permanently.
- **D**: Wireshark requires cloud subscriptions to inspect offline PCAPs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Ensures students without paid licenses verify identical low-level artifacts reproducibly. [DFIR-06].

    - **Why B is incorrect**: Incorrect: 'Commercial suites prohibit SHA-256 manifest verification.' conflicts with DFIR-OSINT standards (DFIR-06).
    - **Why C is incorrect**: Incorrect: 'Autopsy replaces Linux filesystems permanently.' conflicts with DFIR-OSINT standards (DFIR-06).
    - **Why D is incorrect**: Incorrect: 'Wireshark requires cloud subscriptions to inspect offline PCAPs.' conflicts with DFIR-OSINT standards (DFIR-06).

## 10. `SPEC-DFIR-OSINT-Q010` (SPEC-DFIR-OSINT | intermediate)

[DFIR Technical #10] Analyzing telemetry for `DFIR-01`: what ethical constraint governs OSINT-ATLAS `DFIR-OSINT` laboratories?

- **A**: Image personal laptops secretly for baseline testing.
- **B**: Analyze strictly synthetic disk/document fixtures and controlled PCAPs; never require access to unauthorized third-party devices.
- **C**: Bypass disk encryption on third-party media.
- **D**: Publish unredacted PII discovered inside sample images.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Analyze strictly synthetic disk/document fixtures and controlled PCAPs; never require access to unauthorized third-party devices. [DFIR-01].

    - **Why A is incorrect**: Incorrect: 'Image personal laptops secretly for baseline testing.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why C is incorrect**: Incorrect: 'Bypass disk encryption on third-party media.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why D is incorrect**: Incorrect: 'Publish unredacted PII discovered inside sample images.' conflicts with DFIR-OSINT standards (DFIR-01).

## 11. `SPEC-DFIR-OSINT-Q011` (SPEC-DFIR-OSINT | intermediate)

[DFIR Technical #11] Analyzing telemetry for `DFIR-01`: why must forensic acquisition preserve original bit-identical artifacts and verify SHA-256 digests before analysis?

- **A**: Compression removes EXIF GPS coordinates safely.
- **B**: SQLite automatically hashes binary ZIP files cleanly.
- **C**: Demonstrates chain-of-custody integrity proving examination steps did not alter underlying evidence.
- **D**: Magic bytes verify email DKIM signatures.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Demonstrates chain-of-custody integrity proving examination steps did not alter underlying evidence. [DFIR-01].

    - **Why A is incorrect**: Incorrect: 'Compression removes EXIF GPS coordinates safely.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why B is incorrect**: Incorrect: 'SQLite automatically hashes binary ZIP files cleanly.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why D is incorrect**: Incorrect: 'Magic bytes verify email DKIM signatures.' conflicts with DFIR-OSINT standards (DFIR-01).

## 12. `SPEC-DFIR-OSINT-Q012` (SPEC-DFIR-OSINT | intermediate)

[DFIR Technical #12] Analyzing telemetry for `DFIR-02`: why inspect file magic bytes (e.g., `25 50 44 46` for `%PDF`) alongside filename extensions?

- **A**: Magic bytes decrypt AES-encrypted volumes.
- **B**: Filename extensions dictate kernel file permissions on Linux.
- **C**: Running `strings` modifies NTFS MFT timestamps safely.
- **D**: Extensions are trivially renamed; leading signatures verify true container format and catch disguised executables or archives.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Extensions are trivially renamed; leading signatures verify true container format and catch disguised executables or archives. [DFIR-02].

    - **Why A is incorrect**: Incorrect: 'Magic bytes decrypt AES-encrypted volumes.' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why B is incorrect**: Incorrect: 'Filename extensions dictate kernel file permissions on Linux.' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why C is incorrect**: Incorrect: 'Running `strings` modifies NTFS MFT timestamps safely.' conflicts with DFIR-OSINT standards (DFIR-02).

## 13. `SPEC-DFIR-OSINT-Q013` (SPEC-DFIR-OSINT | intermediate)

[DFIR Technical #13] Analyzing telemetry for `DFIR-03`: when reading browser SQLite history/cookies databases on disk cleanly, what precaution prevents corrupting live WAL journals?

- **A**: Acquire an immutable read-only forensic copy including `-wal` and `-shm` companion files before querying.
- **B**: Execute `VACUUM` directly on the live active profile database.
- **C**: Edit timestamps into UTC manually inside raw `.sqlite` bytes.
- **D**: Delete `places.sqlite` indexes to speed up TShark.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Acquire an immutable read-only forensic copy including `-wal` and `-shm` companion files before querying. [DFIR-03].

    - **Why B is incorrect**: Incorrect: 'Execute `VACUUM` directly on the live active profile database.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why C is incorrect**: Incorrect: 'Edit timestamps into UTC manually inside raw `.sqlite` bytes.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why D is incorrect**: Incorrect: 'Delete `places.sqlite` indexes to speed up TShark.' conflicts with DFIR-OSINT standards (DFIR-03).

## 14. `SPEC-DFIR-OSINT-Q014` (SPEC-DFIR-OSINT | intermediate)

[DFIR Technical #14] Analyzing telemetry for `DFIR-03`: why can client HTTP/endpoint timestamps diverge from server or DNS logs during timeline reconstruction?

- **A**: IPv4 packets carry built-in atomic GPS clocks.
- **B**: Endpoint CMOS clock skew, unconfigured timezones, and NTP drift produce chronological inversions unless normalized cleanly.
- **C**: MIME headers lock all hops to `America/New_York`.
- **D**: PCAP nanosecond headers overwrite local file mtimes.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Endpoint CMOS clock skew, unconfigured timezones, and NTP drift produce chronological inversions unless normalized cleanly. [DFIR-03].

    - **Why A is incorrect**: Incorrect: 'IPv4 packets carry built-in atomic GPS clocks.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why C is incorrect**: Incorrect: 'MIME headers lock all hops to `America/New_York`.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why D is incorrect**: Incorrect: 'PCAP nanosecond headers overwrite local file mtimes.' conflicts with DFIR-OSINT standards (DFIR-03).

## 15. `SPEC-DFIR-OSINT-Q015` (SPEC-DFIR-OSINT | intermediate)

[DFIR Technical #15] Analyzing telemetry for `DFIR-04`: how can an OOXML `.docx` or `.xlsx` document leak hidden forensic intelligence?

- **A**: Markdown files embed hidden ELF executables natively.
- **B**: SHA-256 hashes encode the author's full name.
- **C**: Underlying ZIP XML members contain revision authors, embedded thumbnails, template paths, and unrendered tracked deletions.
- **D**: Magic bytes `89 50 4E 47` execute browser JavaScript.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Underlying ZIP XML members contain revision authors, embedded thumbnails, template paths, and unrendered tracked deletions. [DFIR-04].

    - **Why A is incorrect**: Incorrect: 'Markdown files embed hidden ELF executables natively.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why B is incorrect**: Incorrect: 'SHA-256 hashes encode the author's full name.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why D is incorrect**: Incorrect: 'Magic bytes `89 50 4E 47` execute browser JavaScript.' conflicts with DFIR-OSINT standards (DFIR-04).

## 16. `SPEC-DFIR-OSINT-Q016` (SPEC-DFIR-OSINT | intermediate)

[DFIR Case Scenario #16] During a live fictional audit referencing `DFIR-05`: in Plaso / Timesketch super-timelines, why preserve original raw timestamps beside normalized UTC ISO-8601 values?

- **A**: Super-timelines drop UTC offsets automatically.
- **B**: ISO-8601 forbids timezone designators like `Z`.
- **C**: FFmpeg requires local system timezone strings.
- **D**: Retains auditability over whether clock skew, DST shifts, or local offset ambiguity affected event ordering.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Retains auditability over whether clock skew, DST shifts, or local offset ambiguity affected event ordering. [DFIR-05].

    - **Why A is incorrect**: Incorrect: 'Super-timelines drop UTC offsets automatically.' conflicts with DFIR-OSINT standards (DFIR-05).
    - **Why B is incorrect**: Incorrect: 'ISO-8601 forbids timezone designators like `Z`.' conflicts with DFIR-OSINT standards (DFIR-05).
    - **Why C is incorrect**: Incorrect: 'FFmpeg requires local system timezone strings.' conflicts with DFIR-OSINT standards (DFIR-05).

## 17. `SPEC-DFIR-OSINT-Q017` (SPEC-DFIR-OSINT | intermediate)

[DFIR Case Scenario #17] During a live fictional audit referencing `DFIR-02`: what signature begins standard SQLite 3 database files inspected safely by `dfir_inspect_magic_bytes`?

- **A**: `53 51 4c 69 74 65 20 66 6f 72 6d 61 74` ('SQLite format 3').
- **B**: `ff d8 ff e0` (JPEG JFIF).
- **C**: `50 4b 03 04` (ZIP OOXML).
- **D**: `25 50 44 46` (PDF).

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): `53 51 4c 69 74 65 20 66 6f 72 6d 61 74` ('SQLite format 3'). [DFIR-02].

    - **Why B is incorrect**: Incorrect: '`ff d8 ff e0` (JPEG JFIF).' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why C is incorrect**: Incorrect: '`50 4b 03 04` (ZIP OOXML).' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why D is incorrect**: Incorrect: '`25 50 44 46` (PDF).' conflicts with DFIR-OSINT standards (DFIR-02).

## 18. `SPEC-DFIR-OSINT-Q018` (SPEC-DFIR-OSINT | intermediate)

[DFIR Case Scenario #18] During a live fictional audit referencing `DFIR-04`: when extracting embedded archives cleanly in software (`zipfile`/`tarfile`), what classic attack must be blocked?

- **A**: Causal decoder masking in attention heads.
- **B**: Zip-slip path traversal (`../../`) and zip-bomb decompression exhaustion.
- **C**: BGP AS-path prepending.
- **D**: Web Mercator high-latitude distortion.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Zip-slip path traversal (`../../`) and zip-bomb decompression exhaustion. [DFIR-04].

    - **Why A is incorrect**: Incorrect: 'Causal decoder masking in attention heads.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why C is incorrect**: Incorrect: 'BGP AS-path prepending.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why D is incorrect**: Incorrect: 'Web Mercator high-latitude distortion.' conflicts with DFIR-OSINT standards (DFIR-04).

## 19. `SPEC-DFIR-OSINT-Q019` (SPEC-DFIR-OSINT | intermediate)

[DFIR Case Scenario #19] During a live fictional audit referencing `DFIR-06`: why document free OSS alternatives (The Sleuth Kit, TShark, CyberChef, Autopsy) alongside commercial forensic suites?

- **A**: Commercial suites prohibit SHA-256 manifest verification.
- **B**: Autopsy replaces Linux filesystems permanently.
- **C**: Ensures students without paid licenses verify identical low-level artifacts reproducibly.
- **D**: Wireshark requires cloud subscriptions to inspect offline PCAPs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Ensures students without paid licenses verify identical low-level artifacts reproducibly. [DFIR-06].

    - **Why A is incorrect**: Incorrect: 'Commercial suites prohibit SHA-256 manifest verification.' conflicts with DFIR-OSINT standards (DFIR-06).
    - **Why B is incorrect**: Incorrect: 'Autopsy replaces Linux filesystems permanently.' conflicts with DFIR-OSINT standards (DFIR-06).
    - **Why D is incorrect**: Incorrect: 'Wireshark requires cloud subscriptions to inspect offline PCAPs.' conflicts with DFIR-OSINT standards (DFIR-06).

## 20. `SPEC-DFIR-OSINT-Q020` (SPEC-DFIR-OSINT | intermediate)

[DFIR Case Scenario #20] During a live fictional audit referencing `DFIR-01`: what ethical constraint governs OSINT-ATLAS `DFIR-OSINT` laboratories?

- **A**: Image personal laptops secretly for baseline testing.
- **B**: Bypass disk encryption on third-party media.
- **C**: Publish unredacted PII discovered inside sample images.
- **D**: Analyze strictly synthetic disk/document fixtures and controlled PCAPs; never require access to unauthorized third-party devices.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Analyze strictly synthetic disk/document fixtures and controlled PCAPs; never require access to unauthorized third-party devices. [DFIR-01].

    - **Why A is incorrect**: Incorrect: 'Image personal laptops secretly for baseline testing.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why B is incorrect**: Incorrect: 'Bypass disk encryption on third-party media.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why C is incorrect**: Incorrect: 'Publish unredacted PII discovered inside sample images.' conflicts with DFIR-OSINT standards (DFIR-01).

## 21. `SPEC-DFIR-OSINT-Q021` (SPEC-DFIR-OSINT | intermediate)

[DFIR Case Scenario #21] During a live fictional audit referencing `DFIR-01`: why must forensic acquisition preserve original bit-identical artifacts and verify SHA-256 digests before analysis?

- **A**: Demonstrates chain-of-custody integrity proving examination steps did not alter underlying evidence.
- **B**: Compression removes EXIF GPS coordinates safely.
- **C**: SQLite automatically hashes binary ZIP files cleanly.
- **D**: Magic bytes verify email DKIM signatures.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Demonstrates chain-of-custody integrity proving examination steps did not alter underlying evidence. [DFIR-01].

    - **Why B is incorrect**: Incorrect: 'Compression removes EXIF GPS coordinates safely.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why C is incorrect**: Incorrect: 'SQLite automatically hashes binary ZIP files cleanly.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why D is incorrect**: Incorrect: 'Magic bytes verify email DKIM signatures.' conflicts with DFIR-OSINT standards (DFIR-01).

## 22. `SPEC-DFIR-OSINT-Q022` (SPEC-DFIR-OSINT | intermediate)

[DFIR Case Scenario #22] During a live fictional audit referencing `DFIR-02`: why inspect file magic bytes (e.g., `25 50 44 46` for `%PDF`) alongside filename extensions?

- **A**: Magic bytes decrypt AES-encrypted volumes.
- **B**: Extensions are trivially renamed; leading signatures verify true container format and catch disguised executables or archives.
- **C**: Filename extensions dictate kernel file permissions on Linux.
- **D**: Running `strings` modifies NTFS MFT timestamps safely.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Extensions are trivially renamed; leading signatures verify true container format and catch disguised executables or archives. [DFIR-02].

    - **Why A is incorrect**: Incorrect: 'Magic bytes decrypt AES-encrypted volumes.' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why C is incorrect**: Incorrect: 'Filename extensions dictate kernel file permissions on Linux.' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why D is incorrect**: Incorrect: 'Running `strings` modifies NTFS MFT timestamps safely.' conflicts with DFIR-OSINT standards (DFIR-02).

## 23. `SPEC-DFIR-OSINT-Q023` (SPEC-DFIR-OSINT | intermediate)

[DFIR Case Scenario #23] During a live fictional audit referencing `DFIR-03`: when reading browser SQLite history/cookies databases on disk cleanly, what precaution prevents corrupting live WAL journals?

- **A**: Execute `VACUUM` directly on the live active profile database.
- **B**: Edit timestamps into UTC manually inside raw `.sqlite` bytes.
- **C**: Acquire an immutable read-only forensic copy including `-wal` and `-shm` companion files before querying.
- **D**: Delete `places.sqlite` indexes to speed up TShark.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Acquire an immutable read-only forensic copy including `-wal` and `-shm` companion files before querying. [DFIR-03].

    - **Why A is incorrect**: Incorrect: 'Execute `VACUUM` directly on the live active profile database.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why B is incorrect**: Incorrect: 'Edit timestamps into UTC manually inside raw `.sqlite` bytes.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why D is incorrect**: Incorrect: 'Delete `places.sqlite` indexes to speed up TShark.' conflicts with DFIR-OSINT standards (DFIR-03).

## 24. `SPEC-DFIR-OSINT-Q024` (SPEC-DFIR-OSINT | intermediate)

[DFIR Case Scenario #24] During a live fictional audit referencing `DFIR-03`: why can client HTTP/endpoint timestamps diverge from server or DNS logs during timeline reconstruction?

- **A**: IPv4 packets carry built-in atomic GPS clocks.
- **B**: MIME headers lock all hops to `America/New_York`.
- **C**: PCAP nanosecond headers overwrite local file mtimes.
- **D**: Endpoint CMOS clock skew, unconfigured timezones, and NTP drift produce chronological inversions unless normalized cleanly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Endpoint CMOS clock skew, unconfigured timezones, and NTP drift produce chronological inversions unless normalized cleanly. [DFIR-03].

    - **Why A is incorrect**: Incorrect: 'IPv4 packets carry built-in atomic GPS clocks.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why B is incorrect**: Incorrect: 'MIME headers lock all hops to `America/New_York`.' conflicts with DFIR-OSINT standards (DFIR-03).
    - **Why C is incorrect**: Incorrect: 'PCAP nanosecond headers overwrite local file mtimes.' conflicts with DFIR-OSINT standards (DFIR-03).

## 25. `SPEC-DFIR-OSINT-Q025` (SPEC-DFIR-OSINT | advanced)

[DFIR Advanced Judgment #25] Resolving ambiguous evidence under `DFIR-04`: how can an OOXML `.docx` or `.xlsx` document leak hidden forensic intelligence?

- **A**: Underlying ZIP XML members contain revision authors, embedded thumbnails, template paths, and unrendered tracked deletions.
- **B**: Markdown files embed hidden ELF executables natively.
- **C**: SHA-256 hashes encode the author's full name.
- **D**: Magic bytes `89 50 4E 47` execute browser JavaScript.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Underlying ZIP XML members contain revision authors, embedded thumbnails, template paths, and unrendered tracked deletions. [DFIR-04].

    - **Why B is incorrect**: Incorrect: 'Markdown files embed hidden ELF executables natively.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why C is incorrect**: Incorrect: 'SHA-256 hashes encode the author's full name.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why D is incorrect**: Incorrect: 'Magic bytes `89 50 4E 47` execute browser JavaScript.' conflicts with DFIR-OSINT standards (DFIR-04).

## 26. `SPEC-DFIR-OSINT-Q026` (SPEC-DFIR-OSINT | advanced)

[DFIR Advanced Judgment #26] Resolving ambiguous evidence under `DFIR-05`: in Plaso / Timesketch super-timelines, why preserve original raw timestamps beside normalized UTC ISO-8601 values?

- **A**: Super-timelines drop UTC offsets automatically.
- **B**: Retains auditability over whether clock skew, DST shifts, or local offset ambiguity affected event ordering.
- **C**: ISO-8601 forbids timezone designators like `Z`.
- **D**: FFmpeg requires local system timezone strings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Retains auditability over whether clock skew, DST shifts, or local offset ambiguity affected event ordering. [DFIR-05].

    - **Why A is incorrect**: Incorrect: 'Super-timelines drop UTC offsets automatically.' conflicts with DFIR-OSINT standards (DFIR-05).
    - **Why C is incorrect**: Incorrect: 'ISO-8601 forbids timezone designators like `Z`.' conflicts with DFIR-OSINT standards (DFIR-05).
    - **Why D is incorrect**: Incorrect: 'FFmpeg requires local system timezone strings.' conflicts with DFIR-OSINT standards (DFIR-05).

## 27. `SPEC-DFIR-OSINT-Q027` (SPEC-DFIR-OSINT | advanced)

[DFIR Advanced Judgment #27] Resolving ambiguous evidence under `DFIR-02`: what signature begins standard SQLite 3 database files inspected safely by `dfir_inspect_magic_bytes`?

- **A**: `ff d8 ff e0` (JPEG JFIF).
- **B**: `50 4b 03 04` (ZIP OOXML).
- **C**: `53 51 4c 69 74 65 20 66 6f 72 6d 61 74` ('SQLite format 3').
- **D**: `25 50 44 46` (PDF).

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): `53 51 4c 69 74 65 20 66 6f 72 6d 61 74` ('SQLite format 3'). [DFIR-02].

    - **Why A is incorrect**: Incorrect: '`ff d8 ff e0` (JPEG JFIF).' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why B is incorrect**: Incorrect: '`50 4b 03 04` (ZIP OOXML).' conflicts with DFIR-OSINT standards (DFIR-02).
    - **Why D is incorrect**: Incorrect: '`25 50 44 46` (PDF).' conflicts with DFIR-OSINT standards (DFIR-02).

## 28. `SPEC-DFIR-OSINT-Q028` (SPEC-DFIR-OSINT | advanced)

[DFIR Advanced Judgment #28] Resolving ambiguous evidence under `DFIR-04`: when extracting embedded archives cleanly in software (`zipfile`/`tarfile`), what classic attack must be blocked?

- **A**: Causal decoder masking in attention heads.
- **B**: BGP AS-path prepending.
- **C**: Web Mercator high-latitude distortion.
- **D**: Zip-slip path traversal (`../../`) and zip-bomb decompression exhaustion.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Zip-slip path traversal (`../../`) and zip-bomb decompression exhaustion. [DFIR-04].

    - **Why A is incorrect**: Incorrect: 'Causal decoder masking in attention heads.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why B is incorrect**: Incorrect: 'BGP AS-path prepending.' conflicts with DFIR-OSINT standards (DFIR-04).
    - **Why C is incorrect**: Incorrect: 'Web Mercator high-latitude distortion.' conflicts with DFIR-OSINT standards (DFIR-04).

## 29. `SPEC-DFIR-OSINT-Q029` (SPEC-DFIR-OSINT | advanced)

[DFIR Advanced Judgment #29] Resolving ambiguous evidence under `DFIR-06`: why document free OSS alternatives (The Sleuth Kit, TShark, CyberChef, Autopsy) alongside commercial forensic suites?

- **A**: Ensures students without paid licenses verify identical low-level artifacts reproducibly.
- **B**: Commercial suites prohibit SHA-256 manifest verification.
- **C**: Autopsy replaces Linux filesystems permanently.
- **D**: Wireshark requires cloud subscriptions to inspect offline PCAPs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Ensures students without paid licenses verify identical low-level artifacts reproducibly. [DFIR-06].

    - **Why B is incorrect**: Incorrect: 'Commercial suites prohibit SHA-256 manifest verification.' conflicts with DFIR-OSINT standards (DFIR-06).
    - **Why C is incorrect**: Incorrect: 'Autopsy replaces Linux filesystems permanently.' conflicts with DFIR-OSINT standards (DFIR-06).
    - **Why D is incorrect**: Incorrect: 'Wireshark requires cloud subscriptions to inspect offline PCAPs.' conflicts with DFIR-OSINT standards (DFIR-06).

## 30. `SPEC-DFIR-OSINT-Q030` (SPEC-DFIR-OSINT | advanced)

[DFIR Advanced Judgment #30] Resolving ambiguous evidence under `DFIR-01`: what ethical constraint governs OSINT-ATLAS `DFIR-OSINT` laboratories?

- **A**: Image personal laptops secretly for baseline testing.
- **B**: Analyze strictly synthetic disk/document fixtures and controlled PCAPs; never require access to unauthorized third-party devices.
- **C**: Bypass disk encryption on third-party media.
- **D**: Publish unredacted PII discovered inside sample images.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Analyze strictly synthetic disk/document fixtures and controlled PCAPs; never require access to unauthorized third-party devices. [DFIR-01].

    - **Why A is incorrect**: Incorrect: 'Image personal laptops secretly for baseline testing.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why C is incorrect**: Incorrect: 'Bypass disk encryption on third-party media.' conflicts with DFIR-OSINT standards (DFIR-01).
    - **Why D is incorrect**: Incorrect: 'Publish unredacted PII discovered inside sample images.' conflicts with DFIR-OSINT standards (DFIR-01).

