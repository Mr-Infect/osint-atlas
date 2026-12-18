# Tool Guide: `grep` & `ripgrep` (`rg`)

- **Tools**: GNU `grep` (GPLv3+) & `ripgrep` (`rg`, Unlicense/MIT — <https://github.com/BurntSushi/ripgrep>)
- **Purpose**: Line-oriented regular expression search across raw text dumps, HTTP logs, and extracted HTML/CSV exports.
- **Internal Working Principles**: `ripgrep` uses a finite-automaton regex engine (immune to exponential catastrophic backtracking/ReDoS), searches directories recursively while skipping `.gitignore` and binary files by default, and executes multi-core directory scans dramatically faster than standard `grep -r`.
- **Installation (`Environment modification`)**: `grep` is preinstalled on Linux/macOS; `sudo apt install -y ripgrep` / `brew install ripgrep`.
- **Examples (`Local processing` | `Read-only`)**:
  ```bash
  # Safe IPv4 pattern triage with grep Extended Regex
  grep -Eo '\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b' access.log | sort -u
  # Fast recursive search with ripgrep (including hidden/ignored raw dumps via -uu when intentional)
  rg -n --no-heading 'REG-[0-9]{5}' ./evidence/
  ```
- **Limitations & When NOT to Use**: Line-based matching fails across multi-line JSON/XML structures—use `jq`, `xml.etree`, or `BeautifulSoup` for nested markup!
- **Associated Labs**: `LAB-04-02`, `LAB-04-05` (`GOSI-OBJ-03`, `SEC497-S5-03`).
- **Last Verified Date**: `2026-12-17`
