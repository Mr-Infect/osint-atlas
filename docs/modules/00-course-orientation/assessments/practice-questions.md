# Module 00: Course Orientation & Foundations Assessment

Total verified original practice questions: **8**.
Run interactively via CLI: `.venv/bin/osint-exam --module 00 --count 10`.

## 1. `M00-Q001` (GOSI-OBJ-01 | beginner)

Which statement accurately distinguishes raw Publicly Available Information (PAI) from Open-Source Intelligence (OSINT)?

- **A**: OSINT requires paid commercial subscriptions, whereas PAI is free.
- **B**: OSINT is PAI that has been collected, verified, analyzed, and contextualized to answer a specific intelligence requirement.
- **C**: PAI excludes government registries and broadcasts, whereas OSINT includes only social media.
- **D**: There is no difference; any scraped webpage is immediately finished OSINT.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    OSINT transforms raw Publicly Available Information through validation, correlation, and analytical judgment tailored to an intelligence requirement.

    - **Why A is incorrect**: Commercial cost does not define OSINT; most authoritative OSINT relies on free public sources.
    - **Why C is incorrect**: PAI includes all publicly accessible channels including government filings, broadcasts, and technical registries.
    - **Why D is incorrect**: Raw unverified scrapes are raw data (PAI), not analyzed intelligence.

## 2. `M00-Q002` (GOSI-OBJ-01 | beginner)

During a corporate exposure review, an analyst discovers an internet-facing administrative portal requiring a username and password. Which action remains within lawful OSINT scope?

- **A**: Testing default vendor credentials from a public manual against the login form.
- **B**: Purchasing leaked employee passwords from an underground forum to verify login reuse.
- **C**: Documenting the portal's public URL, TLS certificate metadata, and HTTP headers without attempting authentication.
- **D**: Running an aggressive vulnerability exploit script to extract the backend database.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Observing public metadata (URL, TLS certificate, public HTTP response headers) without bypassing authentication stays within lawful passive/public OSINT scope.

    - **Why A is incorrect**: Attempting authentication with guessed or default credentials without explicit authorization crosses into unauthorized access.
    - **Why B is incorrect**: Using stolen credentials to access non-public portals is unauthorized computer access and violates ethics and law.
    - **Why D is incorrect**: Exploiting vulnerabilities is active exploitation/penetration testing requiring explicit written authorization, not OSINT.

## 3. `M00-Q003` (GOSI-OBJ-02 | intermediate)

An investigator on a 4 GB RAM laptop must inspect 50 untrusted PDF and image fixtures collected during a case without risking outbound tracking callbacks or host Python pollution. Which setup is most appropriate?

- **A**: Install analysis packages globally with sudo pip install and open each PDF in the host desktop browser.
- **B**: Run static inspection tools inside an ephemeral Docker container configured with --network=none and a memory limit.
- **C**: Launch two simultaneous 4 GB GUI virtual machines on the same host.
- **D**: Disable the host firewall and email the attachments to an external web service.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    An ephemeral container with --network=none blocks outbound DNS/HTTP tracking callbacks while keeping RAM overhead low on a 4 GB laptop.

    - **Why A is incorrect**: Opening untrusted PDFs in a host browser risks tracking beacons and exploits, and sudo pip pollutes system Python.
    - **Why C is incorrect**: Two 4 GB VMs will exhaust physical RAM and cause severe swap thrashing on a 4 GB host.
    - **Why D is incorrect**: Transmitting collected evidence to unvetted external services violates data protection and confidentiality.

## 4. `M00-Q004` (GOSI-OBJ-02 | beginner)

Which IPv4 CIDR block is explicitly reserved by RFC 5737 for safe use in documentation, training exercises, and examples?

- **A**: 8.8.8.0/24
- **B**: 198.51.100.0/24
- **C**: 1.1.1.0/24
- **D**: 172.217.0.0/16

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    RFC 5737 reserves 192.0.2.0/24 (TEST-NET-1), 198.51.100.0/24 (TEST-NET-2), and 203.0.113.0/24 (TEST-NET-3) for documentation and examples.

    - **Why A is incorrect**: 8.8.8.0/24 is an active public DNS network operated by Google, not a documentation block.
    - **Why C is incorrect**: 1.1.1.0/24 is an active public network (Cloudflare/APNIC), not reserved for documentation.
    - **Why D is incorrect**: 172.217.0.0/16 belongs to live public internet infrastructure, not RFC 5737.

## 5. `M00-Q005` (GOSI-OBJ-01 | intermediate)

You run `osint-meta evidence/report.txt --json` and observe `"detected_format": "PDF"` alongside `"warnings": ["Extension mismatch: filename ends in .txt but signature is PDF"]`. What does this indicate?

- **A**: The file is corrupted and contains zero readable bytes.
- **B**: The file begins with %PDF- magic bytes despite having a .txt filename extension.
- **C**: osint-meta executed embedded JavaScript inside the PDF.
- **D**: The file's SHA-256 hash changed during inspection.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    osint-meta inspects leading magic bytes passively; seeing %PDF- on a .txt file reveals a disguised file format without executing it.

    - **Why A is incorrect**: A valid PDF header indicates a structured PDF signature, not zero-byte corruption.
    - **Why C is incorrect**: osint-meta reads raw bytes passively and never executes scripts or renders PDFs.
    - **Why D is incorrect**: Read-only inspection does not modify file contents or change its SHA-256 digest.

## 6. `M00-Q006` (GOSI-OBJ-01 | beginner)

Why should OSINT analysts record every collection event in UTC (ISO 8601 `Z`) and compute SHA-256 hashes immediately upon acquisition?

- **A**: UTC timestamps prevent timezone ambiguity in timelines, and SHA-256 digests establish tamper-evident file integrity.
- **B**: SHA-256 encrypts the evidence file so unauthorized readers cannot view it.
- **C**: UTC timestamps automatically prove the remote website never lied.
- **D**: Hashing compresses large video files so they fit inside Git commits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Standardizing on UTC avoids cross-timezone timeline errors, while SHA-256 creates a unique fingerprint detecting any subsequent byte modification.

    - **Why B is incorrect**: SHA-256 is a one-way cryptographic hash for integrity verification, not encryption for confidentiality.
    - **Why C is incorrect**: Timestamps and hashes record when and what you captured; they do not guarantee the source's truthfulness.
    - **Why D is incorrect**: A hash produces a fixed 64-hex-character digest and does not compress or replace the underlying file.

## 7. `M00-Q007` (GOSI-OBJ-02 | intermediate)

Before running Python scripts inside a Kali Linux VM, an analyst runs `sudo pip install requests`. Why is this discouraged in OSINT-ATLAS?

- **A**: Python requests cannot run inside a virtual machine.
- **B**: Global pip installs risk breaking OS-managed Python packages (PEP 668) and mixing dependencies across cases.
- **C**: Virtual environments automatically route all HTTP traffic through Tor.
- **D**: Global installs prevent Git from tracking Markdown files.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Installing packages globally with sudo pip can conflict with apt-managed system libraries; project-scoped .venv directories keep dependencies isolated and reproducible.

    - **Why A is incorrect**: Python requests runs normally inside VMs when installed inside a virtual environment.
    - **Why C is incorrect**: A Python venv isolates packages only; it does not alter network routing or Tor usage.
    - **Why D is incorrect**: Git tracks text files independently of Python package locations.

## 8. `M00-Q008` (GOSI-OBJ-01 | beginner)

Running `osint-manifest verify evidence/raw/manifest.json` exits with status code `2` and prints `MISMATCH: registry-summary.txt`. What is the correct immediate response?

- **A**: Regenerate manifest.json to overwrite the warning and continue.
- **B**: Halt reliance on the modified file, determine why its bytes changed since acquisition, and restore from an intact backup if available.
- **C**: Switch from SHA-256 to MD5 so minor whitespace edits are ignored.
- **D**: Assume the remote corporate registry retroactively edited your local hard drive.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    A hash mismatch proves the local file's bytes changed after manifest creation; overwriting the manifest destroys chain of custody rather than investigating the alteration.

    - **Why A is incorrect**: Re-hashing an altered file hides tampering or corruption instead of resolving it.
    - **Why C is incorrect**: Cryptographic hashes intentionally detect every bit change; MD5 is both sensitive to edits and cryptographically broken.
    - **Why D is incorrect**: Remote registries cannot edit static local files; the change happened locally or during transfer.

