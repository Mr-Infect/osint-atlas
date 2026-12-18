# Lesson 04-09: Regular Expressions and Text Processing

- **Lesson ID**: `04-09`
- **Estimated Study Duration**: 115 minutes
- **Prerequisites**: [`04-08`](04-08-browser-automation-and-dynamic-content.md)

## 1. Why Unix Text Tools & Regex Remain Core OSINT Force Multipliers

Before firing up Python or Pandas, analysts routinely need to scan 50 MB of server logs, email dumps, or scraped text files for IPv4 addresses, domains, registration IDs, timestamps, or error lines. Mastering **regular expressions**, **`grep`**, **`ripgrep` (`rg`)**, **`awk`**, and **`sed`** delivers sub-second triage on any 4 GB RAM terminal.

## 2. Internal Working Principles & Safe Pattern Design

- **Literal vs. Metacharacters**: `.` matches any character (escape `\.` for literal dots in IPv4/domains!), `\b` enforces word boundaries, `[0-9]{1,3}` bounds quantifier length.
- **Avoid Catastrophic Backtracking (ReDoS)**: Nested unbounded quantifiers like `(a+)+b` can freeze Python `re` for minutes on adversarial inputs! Keep character classes tight (`[A-Za-z0-9._-]+`), use non-capturing groups `(?:...)`, and prefer **ripgrep** (finite-automaton Rust regex engine immune to exponential backtracking) on untrusted multi-megabyte text.
- **Tool Roles**:
  - `grep -E` / `rg`: Fast line-level pattern search across directories (`rg` skips `.gitignore`d/binary clutter automatically).
  - `awk`: Field-oriented column processing (`awk -F',' '$3 == "Active" {print $1, $2}'`).
  - `sed`: Deterministic stream substitution (`sed -n '1,20p'` to slice previews).

## 3. Practical OSINT Patterns (`Local processing` | `Read-only`)

```bash
# Label: Local processing | Read-only
# Extract RFC 5737 documentation-style IPv4 candidates safely using word boundaries
grep -Eo '\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b' sample.log | sort -u

# Label: Local processing | Read-only
# Filter semicolon/comma rows with awk where column 3 equals 'active'
awk -F',' 'NR>1 && tolower($3)=="active" {print $1 " -> " $2}' entities.csv
```
**Output Interpretation**: Remember regex syntax matching (`\b(?:[0-9]{1,3}\.){3}...`) can still match invalid octets like `999.999.999.999` or version numbers (`v1.2.3.4`)—always validate extracted IPs semantically with Python's `ipaddress.ip_address()`!

## 4. Common Mistakes, Knowledge Check & References

- **Mistake**: Forgetting to escape `.` in domain regexes (`example.org` matches `exampleXorg`) or treating version strings (`10.0.19045.1`) as IPv4 addresses without context validation.
- **GOSI Alignment**: `GOSI-OBJ-03`, `SEC497-S5-03`.
- **Questions**:
  1. Why can `\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b` produce false positives on software version numbers?
  2. Why is `ripgrep` safer against catastrophic regex backtracking than backtracking engines on untrusted logs?
- **References**:
  1. ripgrep User Guide (<https://github.com/BurntSushi/ripgrep>, accessed 2026-12-17).
  2. Python `re` Documentation (<https://docs.python.org/3/library/re.html>, accessed 2026-12-17).

**Next Lesson**: [`04-10`: Data Normalization and Deduplication](04-10-data-normalization-and-deduplication.md)
