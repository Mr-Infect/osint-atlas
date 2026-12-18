# Lesson 03-04: Boolean Query Construction

- **Lesson ID**: `03-04`
- **Estimated Study Duration**: 105 minutes
- **Prerequisites**: [`03-03`](03-03-advanced-search-operators.md)

## 1. Precision vs. Recall in Investigative Queries

Every search faces a fundamental trade-off between **Recall** (finding *all* relevant documents, even with some noise) and **Precision** (ensuring *every* returned result is relevant, at the risk of missing phrasing variants). **Boolean logic** (`AND`, `OR`, `NOT`/`-`, and parentheses `(...)`) gives investigators explicit mathematical control over that balance.

## 2. Internal Working Principles of Search Boolean Parsing

1. **Implicit `AND`**: Space-separated terms (`northwind audit`) act as logical `AND` across most web search engines—all terms must appear (though unquoted stemming/synonym rules still apply).
2. **Explicit `OR` (Case-Sensitive!)**: Must be capitalized (`OR` or `|`). Lowercase `or` is treated as an ignored stopword!
3. **Parentheses Precedence `(...)`**: Without parentheses, `site:example.org audit OR compliance` can be parsed ambiguously as `(site:example.org AND audit) OR compliance` (returning millions of off-site compliance pages!). Always group `OR` clauses cleanly: `site:example.org ("audit" OR "compliance")`.
4. **Negation (`-` / `NOT`)**: Subtracts matches containing noise terms. Be cautious when subtracting broad terms like `-blog` or `-news`: you may accidentally drop a credible news article quoting a primary document!
5. **Query Length Caps**: Major engines enforce silent query limits (commonly ~32 keywords in Google). Overstuffed 40-clause Boolean strings get truncated silently from the right—split complex requirements into multiple focused queries instead!

```mermaid
flowchart LR
    REQ["Intelligence Requirement"] --> EXP["Expand Synonyms / Acronyms (OR groups)"]
    EXP --> CON["Constrain Domain & Format (site: / filetype:)"]
    CON --> EXC["Prune Known Noise (-careers -template)"]
    EXC --> CHK{"Under ~25-32 word limit?"}
    CHK -- No --> SPLIT["Split into Focused Sub-Queries"]
    CHK -- Yes --> RUN["Execute & Log Exact Query String"]
```
*Caption: Iterative Boolean Query Engineering and Word-Budget Check (original diagram).*

## 3. Realistic Example: Corporate Risk & Procurement Query

Requirement: *"Find public safety recalls or procurement notices for 'Northwind Civic Transit' between 2024 and 2026."*
- **Weak query**: `Northwind Civic Transit safety recall procurement 2024 2025 2026` (literal `2024 2025 2026` demands *all three years* on the same page!).
- **Strong Boolean query**:
  `"Northwind Civic Transit" (recall OR procurement OR tender OR "safety notice") after:2024-01-01 before:2026-12-31`

## 4. Practical Commands, Common Mistakes & Knowledge Check

Test Boolean expansion cleanly offline with `osint-query`:
```bash
# Label: Local processing | Read-only
.venv/bin/osint-query --engine bing --terms "Northwind Civic Transit" --any-terms "recall,procurement,tender" --exclude "careers,glassdoor" --filetype pdf
```
- **Common Mistake**: Writing `2024 OR 2025 OR 2026` as raw keywords instead of date operators (`after:`/`before:`), or forgetting uppercase `OR`.
- **GOSI Alignment**: `GOSI-OBJ-03`.
- **Questions**:
  1. Why is `site:example.org fraud OR audit` dangerous without parentheses?
  2. What happens when a query exceeds ~32 words on major search engines?
- **References**:
  1. Bing Advanced Search Options (<https://support.microsoft.com/en-us/topic/advanced-search-options-b92e25f1-0085-4271-bdf9-14a87230d150>, accessed 2026-12-16).
  2. Brave Search Operators (<https://api.search.brave.com/app/documentation/web-search/search-operators>, accessed 2026-12-16).

**Next Lesson**: [`03-05`: Search Engine Comparison](03-05-search-engine-comparison.md)
