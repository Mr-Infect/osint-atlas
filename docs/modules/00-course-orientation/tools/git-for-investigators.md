# Tool Guide: Git for Investigators

- **Tool Name**: `git`
- **Purpose**: Distributed version control for tracking investigation notes, analytical scripts, and text artifacts with cryptographic commit history.
- **Official Repository**: <https://git-scm.com/>
- **License**: GNU GPL v2.0
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows (WSL2 / Git for Windows)
- **Internal Working Principles**: Stores snapshots as content-addressed objects (SHA-1/SHA-256 hashes), making historical edits to case notes auditable.
- **Key Commands (`Local processing` / `Environment modification` locally)**:
  - `git status`: Check working tree before staging.
  - `git add <file>` / `git commit -m "..."`: Record timestamped snapshot.
  - `git log --oneline -n 10`: Audit recent analytical edits.
- **Limitations & When NOT to Use**: Never push sensitive case files, PII, or `.env` secrets to public remote repositories. Do not commit multi-gigabyte binary captures directly into Git history; store SHA-256 manifests (`osint-manifest`) in Git instead.
- **Free Alternatives**: Fossil SCM, Mercurial.
- **Associated Labs & Objectives**: `lab-00-02` | `GOSI-OBJ-01`, `SEC497-S1-04`.
- **References**: Git Official Documentation (<https://git-scm.com/doc>, accessed 2026-12-16).
- **Last Verified Date**: `2026-12-16`
