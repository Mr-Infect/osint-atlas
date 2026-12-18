# Methodology: Advanced Search Query Development

```mermaid
flowchart TD
    R["Intelligence Requirement"] --> K["Extract Core Entities + Domain Synonyms"]
    K --> B["Build Engine-Specific Query (osint-query)"]
    B --> T["Run Across Independent Indexes (Google + Bing + Brave)"]
    T --> N{"Too Many False Positives?"}
    N -- Yes --> F["Add filetype:, intitle:, -noise, or after:/before:"]
    N -- No --> Z{"Too Few Results?"}
    Z -- Yes --> W["Relax Quotes / Expand OR Variants / Check Direct Portal"]
    Z -- No --> LOG["Log Exact Query + UTC Time + Canonical URLs (osint-url)"]
```
*Caption: Iterative Search Query Refinement Decision Tree (original diagram).*
