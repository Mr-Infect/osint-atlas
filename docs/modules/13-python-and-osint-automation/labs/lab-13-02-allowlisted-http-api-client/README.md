# LAB-13-02: Authorized Loopback API Client & SSRF Allowlist Enforcement

- **Alignment**: `GOSI-OBJ-03` | Lessons: `13-03`, `13-13`
- **Prerequisites**: `.venv` editable install (`osint-atlas`).

Start an ephemeral localhost HTTP JSON fixture server, collect paginated data safely with `collect_allowlisted`, and prove external/non-allowlisted URLs fail safely.
