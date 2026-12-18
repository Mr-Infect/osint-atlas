# Tool Guide: REMnux

- **Tool Name**: REMnux (Reverse Engineering Malware Linux)
- **Purpose**: Free Ubuntu-based Linux toolkit and Docker collection preloaded with static and behavioral analysis utilities (`pdfid`, `pdf-parser`, `olevba`, `exiftool`, `strings`, `yara`, `cyberchef`) for safely triaging suspicious OSINT documents and links.
- **Official Documentation**: <https://docs.remnux.org/>
- **License**: GNU GPL v3.0 (wrapper/config; bundled tools retain upstream licenses)
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux VM (VirtualBox/VMware OVA), Docker (`remnux/remnux-distro`)
- **Architecture & Internal Working Principles**: Separates static file inspection utilities from host productivity environments so analysts can decode PDFs, Office macros, URLs, and scripts inside an isolated network-controlled sandbox.
- **Installation (`Environment modification`)**: Import official REMnux OVA into VirtualBox (with Host-Only or disabled networking for static triage) or pull lightweight specific containers on 4–8 GB RAM laptops (`remnux/oletools` or `remnux/pdf-parser`).
- **Practical Commands (`Local processing` | `Read-only` inside isolated container/VM)**:
  ```bash
  # Static PDF keyword triage (no rendering)
  pdfid.py suspicious.pdf
  # Static Office macro/link inspection
  olevba suspicious.docx
  ```
- **Output Interpretation**: `pdfid` flagging non-zero counts for `/OpenAction`, `/AA`, `/JS`, `/JavaScript`, or `/Launch` warrants deeper static extraction before anyone renders the document.
- **Limitations & When NOT to Use**: Full REMnux OVA requires ~4 GB RAM and ~30 GB disk; on 4 GB laptops, run targeted single-tool Docker containers (`--network=none`) or OSINT-ATLAS's built-in `osint-meta` instead.
- **Free Alternatives**: OSINT-ATLAS `osint-meta`, `oletools` in `.venv`, `qpdf`, CyberChef offline HTML.
- **Associated Labs**: `LAB-02-05` (`GOSI-OBJ-02`, `SEC497-S1-02`).
- **Last Verified Date**: `2026-12-16`
