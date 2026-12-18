# Lesson 00-03: Linux, Networking, Python, and Git Foundations for Investigators

- **Lesson ID**: `00-03`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`00-02`](00-02-environment-setup-and-virtualization.md)

## 1. Measurable Learning Objectives
By the end of this lesson, you will be able to:
1. Navigate Linux directories, inspect file permissions, and chain text-processing commands using pipes (`|`) and redirection.
2. Explain core networking concepts required by OSINT practitioners: IPv4/IPv6 addressing, CIDR notation, DNS resolution, ports, and HTTP status codes.
3. Run Python scripts safely inside `.venv` and use Git (`status`, `add`, `commit`, `diff`, `log`) to maintain an auditable investigation history.

## 2. Introduction
Graphical tools are convenient, but serious OSINT investigations routinely require filtering 50,000 log lines, checking why a domain resolves differently from two vantage points, automating repetitive JSON parsing, and proving when an analytical note was written. Linux CLI fluency, foundational networking literacy, basic Python execution, and Git version control form the technical bedrock for every later module.

## 3. Fundamental Concepts (Progressive Levels 1–4)

### Level 1: Beginner Understanding
- **Linux Shell**: A text interface where you type short commands (`pwd`, `ls`, `cat`, `grep`) to inspect files quickly without clicking through dozens of folders.
- **Networking**: Every server on the internet has a numeric address (**IP address**), a human-friendly name (**domain** translated by **DNS**), and numbered service doors (**ports**, such as `443` for HTTPS).
- **Python**: A readable programming language ideal for automating JSON/CSV cleanup and hashing.
- **Git**: A time machine for text files and code that records who changed what and when.

### Level 2: Technical Understanding

#### Linux Filesystem & Permissions
Linux organizes files from root `/` downward. Permissions use three triplets (`user`, `group`, `others`) with read (`r=4`), write (`w=2`), and execute (`x=1`). Never mark downloaded evidence files as executable (`chmod +x`) unless you explicitly authored and verified the script.

#### Networking Fundamentals
- **IPv4 vs. IPv6**: IPv4 uses 32-bit addresses (`192.0.2.10`); IPv6 uses 128-bit hexadecimal addresses (`2001:db8::1`).
- **CIDR Notation**: `192.0.2.0/24` means the first 24 bits identify the network prefix, leaving 8 bits (256 addresses, `192.0.2.0`–`192.0.2.255`).
- **Documentation Ranges (RFC 5737 & RFC 3849)**: Always use `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, and `2001:db8::/32` in training examples so no real third-party network is targeted.
- **DNS**: Translates `example.org` → IP (`A`/`AAAA`), mail servers (`MX`), nameservers (`NS`), and verification/policy strings (`TXT`).
- **HTTP Status Codes**: `200 OK`, `301/302 Redirect`, `403 Forbidden`, `404 Not Found`, `429 Too Many Requests` (rate-limit signal—slow down!).

#### Python & Virtual Environments
A Python module inside `tools/osint_atlas/` is run cleanly with `.venv/bin/python -m osint_atlas.<module>` so import paths and package versions remain deterministic.

#### Git for Evidence & Research Tracking
Git computes SHA-1/SHA-256 object hashes on every committed snapshot (`git commit`), giving analysts a tamper-evident timeline of methodology notes and scripts (while keeping large binary captures out of Git or managed via manifests).

### Level 3: Professional Application
Chaining Unix tools (`cat`, `sort -u`, `grep`, `jq`, `wc -l`) processes megabytes of raw exports in milliseconds without writing custom software. Understanding HTTP `301` redirects vs. `403` responses prevents false conclusions during infrastructure triage (e.g., a `403` proves a web server/WAF answered, whereas connection timeout suggests filtering or offline host).

### Level 4: Advanced Analysis and Engineering
Combine deterministic pipelines (`osint-meta --json | jq ...`) with Git commit discipline and strict `.gitignore` rules so secrets (`.env`), temporary caches, and raw sensitive PII never enter version control history.

## 4. Technical Architecture Diagram

```mermaid
flowchart LR
    RAW["Raw Evidence / JSON / Logs"] -->|"grep / jq / awk"| CLEAN["Normalized Selectors"]
    CLEAN -->|"osint-hash / osint-manifest"| HASH["SHA-256 Manifest"]
    HASH -->|"git add + git commit"| REPO["Auditable Local Git History"]
```
*Caption: CLI Triage, Integrity Hashing, and Git Audit Pipeline (original diagram).*

## 5. Commands and Parameter Explanations

### Linux Essentials (`Local processing` | `Read-only`)
```bash
# Command type: Local processing | Read-only
# Prints working directory, lists hidden/detailed files, searches recursively for a pattern
pwd
ls -la 00-course-orientation/
grep -rn "GOSI-OBJ-01" 00-course-orientation/
```
- `-l`: Long listing showing permissions, owner, byte size, and mtime.
- `-a`: Includes hidden dotfiles (`.gitignore`, `.env.example`).
- `grep -rn`: `-r` recursive directory search, `-n` print line numbers.

### Networking Inspection (`Local processing` | `Read-only`)
```bash
# Command type: Local processing | Read-only
# Inspects local network interfaces and DNS resolver configuration without sending traffic
ip addr show
cat /etc/resolv.conf
```
- `ip addr show`: Lists local IPv4/IPv6 interfaces (e.g., `lo`, `eth0`, `tun0`) to confirm whether a VPN tunnel is actually active before collection.

### Python Execution (`Local processing` | `Read-only`)
```bash
# Command type: Local processing | Read-only
# Runs the local file metadata extractor in JSON mode
.venv/bin/osint-meta README.md --json
```

### Git Workflow (`Environment modification` — local repository only)
```bash
# Command type: Environment modification (local Git repo)
git status
git diff --stat
```
- `git status`: Shows modified, staged, and untracked files before committing—prevents accidentally staging `.env` or personal files.

## 6. Step-by-Step Demonstration & Expected Output
Running `ip addr show` or inspecting a test JSON fixture with `jq`:
```bash
# Command type: Local processing | Read-only
echo '{"domain":"example.org","ip":"192.0.2.10","status":200}' | jq '.domain, .ip'
```
Expected output:
```text
"example.org"
"192.0.2.10"
```

## 7. Common Mistakes & Troubleshooting
- **Forgetting quotes around URLs or patterns in Bash**: Characters like `&`, `?`, or `*` get expanded by the shell. Always quote arguments: `'https://example.org/?a=1&b=2'`.
- **Committing `.env` or API keys to Git**: Even if deleted in a later commit, secrets remain in `git log`. Use `.gitignore` and check `git status` before every `git add`.
- **Confusing `200` with `302`**: A `302` redirect may send a browser to a completely different domain or login wall. Always inspect headers (`curl -I`) rather than assuming final page content came from the original host.

## 8. Tool Limitations & Alternative Approaches
`grep` operates line-by-line and struggles with multi-line JSON structures; use `jq` or Python's `json` module for structured data. `ip addr` is Linux-specific; on macOS use `ifconfig` or `scutil --dns`.

## 9. Legal and Ethical Considerations
Before running active network commands (`curl`, `dig`, `whois`) against external hosts, verify scope authorization and rate limits. Never test connectivity against arbitrary third-party IPs—use loopback (`127.0.0.1`) or your own controlled lab containers.

## 10. Practical Laboratory
Proceed directly to [`lab-00-01`](../labs/lab-00-01-research-workspace-and-hash-verification/README.md) to execute these Linux, Python, and hashing commands on offline fixtures.

## 11. Knowledge-Check Questions
1. Which IPv4 CIDR blocks are reserved specifically for documentation and training examples under RFC 5737?
2. Why should analysts prefer `jq` over `grep` when parsing nested JSON responses?
3. What does HTTP status `429` indicate to an automated OSINT script?

## 12. Examination-Relevant Concepts (GOSI)
- `SEC497-S1-05`: Linux command-line fluency for file inspection, searching, piping, and permissions.
- `GOSI-OBJ-02`: Inspecting local interfaces/resolvers before initiating sensitive collection.

## 13. Key Takeaways
- Linux pipes (`|`), `grep`, `jq`, and Python `.venv` give reproducible speed on any hardware.
- Always check interface/VPN state locally (`ip addr`) before external queries.
- Keep secrets and unverified binaries out of Git history.

## 14. References
1. **RFC 5737: IPv4 Address Blocks Reserved for Documentation** — IETF. URL: <https://www.rfc-editor.org/rfc/rfc5737> (Accessed: 2026-12-16). Topic: Safe documentation IPv4 ranges. License: IETF Trust.
2. **RFC 2606: Reserved Top Level DNS Names** — IETF. URL: <https://www.rfc-editor.org/rfc/rfc2606> (Accessed: 2026-12-16). Topic: Reserved training domains. License: IETF Trust.
3. **Git Documentation** — Software Freedom Conservancy. URL: <https://git-scm.com/doc> (Accessed: 2026-12-16). Topic: Local version control workflow. License: GPL-2.0.

## 15. Next Recommended Lesson
[`00-04`: Investigation Notebooks, Evidence Provenance, and Exam Indexing](00-04-investigation-notebooks-and-exam-indexing.md)
