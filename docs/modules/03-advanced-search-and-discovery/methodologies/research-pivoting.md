# Methodology: Research Pivoting

1. **Extract Candidate Selectors**: Registry IDs, unique boilerplate text, PDF `/Author` tags, uncommon email aliases, or rare filenames.
2. **Score Pivot Diagnosticity**: Reject high-collision pivots (shared CDN IPs, common names, popular CMS themes).
3. **Pivot Outward**: Search `"unique-selector" -site:seed-domain.example` across independent indexes and archives.
4. **Validate Linkage**: Require >= 2 independent high-diagnosticity selectors before concluding two entities share operational control.
