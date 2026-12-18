# Module 03: Advanced Search and Discovery Assessment

Total verified original practice questions: **40**.
Run interactively via CLI: `.venv/bin/osint-exam --module 03 --count 10`.

## 1. `M03-Q001` (GOSI-OBJ-03 | beginner)

When an analyst runs a query on Google or Bing, what is the search engine actually querying?

- **A**: Every live web server on the internet in real time
- **B**: A pre-built distributed inverted index constructed from prior crawler fetches
- **C**: Only the user's local browser cache
- **D**: Authoritative DNS zone transfers from every TLD

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Search engines build inverted indexes ahead of time from crawler downloads; results reflect the state at last crawl rather than live internet state.

    - **Why A is incorrect**: Scanning billions of live web servers per query is physically impossible; engines serve pre-indexed snapshots.
    - **Why C is incorrect**: Search engines run on cloud datacenters, not local browser history.
    - **Why D is incorrect**: Search crawlers fetch HTTP/HTTPS resources rather than performing DNS zone transfers.

## 2. `M03-Q002` (GOSI-OBJ-03 | intermediate)

Why does an exact-phrase search such as `"Northwind Civic Transit"` require positional offsets inside an inverted index?

- **A**: To verify TLS certificates on each matching domain
- **B**: To confirm that the individual tokens appear immediately adjacent and in the exact requested order inside the document
- **C**: To bypass `robots.txt` directives
- **D**: To translate non-Latin scripts automatically

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    An inverted index stores token posting lists with word-position offsets (`p, p+1, p+2`) so phrase queries can verify adjacency and order efficiently.

    - **Why A is incorrect**: TLS certificate verification happens during crawling/browsing, not inside inverted index postings.
    - **Why C is incorrect**: Inverted index lookups never alter crawler `robots.txt` compliance.
    - **Why D is incorrect**: Positional offsets track word sequence, not translation.

## 3. `M03-Q003` (GOSI-OBJ-03 | beginner)

Searching `site:target.example "compliance"` returns zero hits. What is the only conclusion an analyst can safely draw initially?

- **A**: The word 'compliance' definitely does not exist anywhere on target.example.
- **B**: No currently indexed, crawler-accessible page in that specific engine matched the query—unindexed, JS-gated, or disallowed pages may still exist.
- **C**: target.example has been permanently deleted from DNS.
- **D**: The domain uses Tor onion routing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Absence of a search hit is not proof of absence on the target site; `robots.txt`, crawl budget limits, form-gated pages, or un-OCR'd PDFs can hide public content from search indexes.

    - **Why A is incorrect**: Zero SERP results never guarantee content does not exist on the host.
    - **Why C is incorrect**: A domain can resolve cleanly in DNS while having zero indexed search pages.
    - **Why D is incorrect**: Clearnet sites blocked by `robots.txt` or `noindex` return zero results without using Tor.

## 4. `M03-Q004` (GOSI-OBJ-03 | intermediate)

What is the critical technical difference between `Disallow: /drafts/` in `/robots.txt` (RFC 9309) and `<meta name="robots" content="noindex">`?

- **A**: `robots.txt` controls crawling (and is publicly readable), whereas `noindex` instructs a crawler that already fetched the page to drop it from search indexing.
- **B**: `robots.txt` encrypts `/drafts/` with a password.
- **C**: `noindex` deletes the HTML file from the web server disk.
- **D**: Both directives block `curl` and browsers from downloading the URL.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `robots.txt` is an advisory crawl rule; if another site links to a disallowed URL, engines may still index the URL stub, whereas `noindex` tells crawlers not to display the page in search results.

    - **Why B is incorrect**: `robots.txt` provides zero authentication or encryption.
    - **Why C is incorrect**: `noindex` affects search engine indexes only, not server storage.
    - **Why D is incorrect**: Neither directive blocks HTTP clients or browsers from fetching a public URL directly.

## 5. `M03-Q005` (GOSI-OBJ-03 | beginner)

Which public file at a website's root often lists canonical URLs, sub-indexes, and `<lastmod>` timestamps missed by generic keyword searches?

- **A**: `/etc/shadow`
- **B**: `/sitemap.xml` (referenced in `/robots.txt`)
- **C**: `/.git/index`
- **D**: `/favicon.ico`

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    XML sitemaps (`/sitemap.xml` or `sitemap_index.xml`) intentionally expose canonical URLs and modification timestamps to assist search discovery.

    - **Why A is incorrect**: `/etc/shadow` is a restricted Linux system file, never a public web discovery file.
    - **Why C is incorrect**: Accessing exposed `.git` internals is not standard XML sitemap discovery.
    - **Why D is incorrect**: `/favicon.ico` is a small icon asset rather than a URL directory.

## 6. `M03-Q006` (GOSI-OBJ-03 | intermediate)

You run `osint-url "HTTPS://Example.ORG:443/reports/Q4.pdf?utm_source=feed&id=42#page=3"`. What normalized URL is produced?

- **A**: `https://example.org/reports/Q4.pdf?id=42`
- **B**: `http://example.org:443/reports/q4.pdf`
- **C**: `https://example.org/reports/Q4.pdf?id=42&utm_source=feed#page=3`
- **D**: `example.org/reports/Q4.pdf`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `osint-url` lowercases scheme/host, strips default `:443`, strips tracking `utm_source` and `#page=3` fragment, and preserves path case (`/reports/Q4.pdf`) and substantive query `id=42`.

    - **Why B is incorrect**: Scheme remains `https`, default `:443` is removed, and URL paths remain case-sensitive.
    - **Why C is incorrect**: `utm_source` and fragments are stripped by default to prevent duplicate counting.
    - **Why D is incorrect**: Valid RFC 3986 URLs retain the `https://` scheme and query parameter `id=42`.

## 7. `M03-Q007` (GOSI-OBJ-03 | beginner)

Which Google search operator was officially retired and disabled in September 2024, requiring analysts to rely on Wayback Machine or Common Crawl instead?

- **A**: `site:`
- **B**: `cache:`
- **C**: `filetype:`
- **D**: `before:`

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Google removed cached links in early 2024 and officially retired the `cache:` operator in September 2024; `before:`, `after:`, `site:`, and `filetype:` remain active.

    - **Why A is incorrect**: `site:` remains actively supported.
    - **Why C is incorrect**: `filetype:` remains actively supported.
    - **Why D is incorrect**: `before:` remains actively supported on Google.

## 8. `M03-Q008` (GOSI-OBJ-03 | intermediate)

What investigative goal does the query `site:example.org -site:www.example.org` achieve?

- **A**: Deletes `www.example.org` from Google's index
- **B**: Discovers indexed subdomains under `example.org` (such as `portal.example.org` or `docs.example.org`) while hiding the noisy primary `www` host
- **C**: Finds external sites linking to `example.org`
- **D**: Forces Bing to use Google's index

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Restricting to `site:example.org` while excluding `-site:www.example.org` surfaces alternative subdomains indexed by the search engine.

    - **Why A is incorrect**: Search queries filter your results only; they never remove pages from an index.
    - **Why C is incorrect**: All results still come strictly from `*.example.org`, not external referring sites.
    - **Why D is incorrect**: Query operators do not cross-query between independent engine indexes.

## 9. `M03-Q009` (GOSI-OBJ-03 | beginner)

Why does typing `site: example.org` or `audit - careers` fail to apply the intended operators?

- **A**: Whitespace after `site:` or `-` breaks operator binding, causing the engine to treat them as plain text keywords/subtraction symbols.
- **B**: Search operators must always be written in uppercase (`SITE:`).
- **C**: Domains ending in `.org` cannot use `site:`.
- **D**: Hyphens cannot be used in search engines.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Both `site:` and exclusion `-` require zero whitespace between the operator and its target value (`site:example.org`, `-careers`).

    - **Why B is incorrect**: `site:` and `filetype:` are lowercase; Boolean `OR` is uppercase.
    - **Why C is incorrect**: `.org` domains work identically with `site:`.
    - **Why D is incorrect**: Hyphens attached immediately to a word (`-careers`) act as exclusion operators.

## 10. `M03-Q010` (GOSI-OBJ-03 | intermediate)

What flaw exists in the unparenthesized query `site:northstar-group.example audit OR compliance`?

- **A**: Google ignores `site:` completely whenever `OR` appears.
- **B**: Without parentheses `site:northstar-group.example (audit OR compliance)`, engines can interpret the right side of `OR` as matching `compliance` across the ENTIRE internet rather than only inside `northstar-group.example`.
- **C**: `OR` must be lowercase `or` to group properly.
- **D**: Search engines require `XOR` instead of `OR`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Operator precedence binds tighter than `OR` unless grouped with parentheses; always write `site:domain.example (term1 OR term2)`.

    - **Why A is incorrect**: `site:` works cleanly alongside `OR` when properly parenthesized.
    - **Why C is incorrect**: Lowercase `or` is typically ignored as an English stopword rather than treated as Boolean disjunction.
    - **Why D is incorrect**: Web search engines use `OR` / `|`, not `XOR`.

## 11. `M03-Q011` (GOSI-OBJ-03 | intermediate)

An analyst runs a 45-word Boolean query on Google and wonders why terms near the end appear completely ignored. What architectural limit caused this?

- **A**: Google rejects queries exceeding ~32 words by silently truncating trailing terms.
- **B**: Google bans queries containing more than one `filetype:`.
- **C**: HTTPS URLs truncate search strings at 20 characters.
- **D**: The local OS shell deleted the final 15 words.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Major engines enforce silent token caps (~32 keywords in Google); overlong Boolean queries should be split into focused sub-queries (`osint-query` warns above 30 tokens).

    - **Why B is incorrect**: Multiple `filetype:` terms combined via `OR` work cleanly within the token budget.
    - **Why C is incorrect**: Search URLs easily carry hundreds of characters.
    - **Why D is incorrect**: Web browser search boxes do not use POSIX shell word splitting.

## 12. `M03-Q012` (GOSI-OBJ-03 | intermediate)

Why does pairing Google Search with Brave Search provide stronger index diversity than pairing Microsoft Bing with DuckDuckGo?

- **A**: DuckDuckGo draws its web results heavily from Bing's index, whereas Brave Search operates an independent web discovery index.
- **B**: DuckDuckGo only indexes `.onion` domains.
- **C**: Brave Search uses Google's private API internally.
- **D**: Bing does not support `site:` queries.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Google, Bing, and Brave maintain independent web indexes, whereas DuckDuckGo relies substantially on Bing's web index for organic results.

    - **Why B is incorrect**: DuckDuckGo searches the clearnet web, not `.onion` sites.
    - **Why C is incorrect**: Brave Search built its own independent index rather than wrapping Google.
    - **Why D is incorrect**: Bing fully supports `site:` queries.

## 13. `M03-Q013` (GOSI-OBJ-03 | beginner)

In Brave Search documentation, which operators are explicitly documented for filtering file formats and excluding terms?

- **A**: `ext:` / `filetype:` and uppercase `NOT`
- **B**: `cache:` and `link:`
- **C**: `warc:` and `surt:`
- **D**: `grep:` and `awk:`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Brave Search documents `ext:` (and `filetype:`), `intitle:`, `site:`, and Boolean `AND` / `OR` / `NOT`.

    - **Why B is incorrect**: `cache:` and `link:` are retired Google operators.
    - **Why C is incorrect**: WARC and SURT are web archiving terms, not Brave Search operators.
    - **Why D is incorrect**: `grep` and `awk` are local Unix CLI utilities.

## 14. `M03-Q014` (GOSI-OBJ-03 | intermediate)

Running `osint-search-compare` on SERP exports from Google, Bing, and Brave prints `pairwise_jaccard_overlap: {"google_vs_bing": 0.25}` and `unique_to_engine.brave: ["https://nordstern-gmbh.example/filings/2025-de.pdf"]`. What does this tell the analyst?

- **A**: The Brave filing URL is fake because Google didn't return it.
- **B**: Google and Bing shared low overlap (25%) on that query, and Brave surfaced a unique PDF filing missed by both Google and Bing.
- **C**: Jaccard 0.25 means 25% of the PDFs contain malware.
- **D**: All three engines returned identical ranked lists.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Low Jaccard overlap demonstrates index divergence; querying multiple independent engines uncovers primary filings missed by a single search provider.

    - **Why A is incorrect**: Different crawlers discover different long-tail PDFs; absence in Google does not imply fabrication.
    - **Why C is incorrect**: Jaccard similarity measures set intersection divided by union (`|A∩B|/|A∪B|`), not malware risk.
    - **Why D is incorrect**: Identical result sets yield a Jaccard score of `1.0`, not `0.25`.

## 15. `M03-Q015` (GOSI-OBJ-03 | intermediate)

A municipality publishes an authentic scanned permit PDF online, yet `site:city.gov.example filetype:pdf "Permit 409"` returns zero matches. What is the most likely technical reason?

- **A**: The scanned PDF stores page images without an embedded OCR text layer, so search crawlers indexed zero searchable words from inside the scan.
- **B**: `filetype:pdf` cannot match domains containing `.gov`.
- **C**: PDF files cannot exceed 10 KB in search indexes.
- **D**: Quotes inside `filetype:pdf` queries invert the search.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Image-only scanned PDFs without OCR text streams cannot match keyword queries unless titles/URLs contain the terms or local OCR is run after download.

    - **Why B is incorrect**: `filetype:pdf` works extensively on `.gov` sites.
    - **Why C is incorrect**: Search engines routinely index multi-megabyte text-bearing PDFs.
    - **Why D is incorrect**: Quoted phrases narrow text matches cleanly; they do not invert queries.

## 16. `M03-Q016` (GOSI-OBJ-03 | beginner)

Why should investigators locate an official corporate/court registry portal via search engines and then query the portal's native search form/API directly?

- **A**: Most structured database records sit in the Deep Web behind search forms and are not fully crawled by general web search engines.
- **B**: Government portals disable HTTPS when queried directly.
- **C**: Native portals automatically anonymize your residential IP.
- **D**: Web search engines delete all `.csv` files after 24 hours.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Dynamic registry search forms and bulk open-data APIs hold complete structured filings invisible to standard crawler link graphs.

    - **Why B is incorrect**: Official registries serve traffic over HTTPS.
    - **Why C is incorrect**: Direct portal queries hit the government/registry host directly—apply OPSEC compartments when needed.
    - **Why D is incorrect**: Search engines retain indexed documents across crawl cycles.

## 17. `M03-Q017` (GOSI-OBJ-03 | intermediate)

In `LAB-03-03`, `osint-archive cdx` displays transitions `20230615090000:200 -> 20251118120000:404 -> 20260801150000:301` on `northstar-group.example/compliance.html`. What analytical caution does this status transition indicate?

- **A**: The page never existed in 2023.
- **B**: The URL returned `404` in late 2025 and began redirecting (`301`) in 2026—requiring verification of whether domain ownership changed before linking 2026 redirect targets to 2023 operators.
- **C**: `301` proves the Wayback Machine server is offline.
- **D**: The page was encrypted with OpenPGP.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    A `200 -> 404 -> 301` gap strongly signals deletion, expiration, or repurposing; analysts must not blindly attribute post-redirect sites to historical domain owners.

    - **Why A is incorrect**: The `20230615090000:200` snapshot proves HTTP 200 delivery in 2023.
    - **Why C is incorrect**: HTTP `301` is an archived permanent redirect response returned by the target server at capture time.
    - **Why D is incorrect**: HTTP status codes do not indicate OpenPGP encryption.

## 18. `M03-Q018` (GOSI-OBJ-03 | intermediate)

When inspecting Wayback Machine CDX records across 500 snapshots of a webpage, how does comparing the `digest` column (or passing `collapse=digest`) accelerate investigation?

- **A**: It highlights only snapshots where the archived payload bytes actually changed, skipping redundant identical crawls.
- **B**: It cracks password-protected ZIP files.
- **C**: It forces live sites to restore deleted files.
- **D**: It converts HTML into PDF automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Unchanged pages share the exact same payload digest across dozens of crawls; grouping by digest lets analysts jump directly to meaningful content revisions.

    - **Why B is incorrect**: CDX digests are payload fingerprints, not password crackers.
    - **Why C is incorrect**: Archives are read-only historical records and cannot alter live servers.
    - **Why D is incorrect**: CDX metadata lists capture records without converting formats.

## 19. `M03-Q019` (GOSI-OBJ-03 | intermediate)

In Wayback Machine URLs, what does inserting the `id_` flag immediately after the 14-digit timestamp (`https://web.archive.org/web/20240410142000id_/https://...`) accomplish?

- **A**: Triggers a live re-crawl of the target site
- **B**: Retrieves the raw unmodified archived HTTP body without Wayback's injected navigation toolbar or URL-rewriting scripts
- **C**: Displays the target site's WHOIS billing email
- **D**: Routes the archive fetch over Tor

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    The `id_` (identity) modifier serves the original archived resource untouched by Wayback HTML banner/link-rewriting wrappers, ideal for accurate diffs and SHA-256 verification.

    - **Why A is incorrect**: `id_` reads an existing archived capture without triggering a new live crawl.
    - **Why C is incorrect**: Wayback captures HTTP resources, not registrar billing records.
    - **Why D is incorrect**: URL path modifiers do not enable Tor routing.

## 20. `M03-Q020` (GOSI-OBJ-03 | intermediate)

Why do Wayback CDX and Common Crawl CDXJ indexes transform `https://sub.northstar-group.example/reports` into the SURT key `example,northstar-group,sub)/reports`?

- **A**: To encrypt domain names from analysts
- **B**: Reversing domain labels groups a root domain and all its subdomains adjacently in lexicographically sorted index files for fast prefix lookups
- **C**: To convert IPv4 addresses into IPv6
- **D**: Because HTTP requires reversed hostnames in `Host:` headers

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    SURT (Sort-friendly URI Reordering Transform) places `example,northstar-group` before `,sub`, allowing binary-search prefix scans across an entire domain tree.

    - **Why A is incorrect**: SURT is a reversible sorting transform, not encryption.
    - **Why C is incorrect**: SURT reorders domain strings, not IP addresses.
    - **Why D is incorrect**: HTTP `Host:` headers use standard right-to-left domain order.

## 21. `M03-Q021` (GOSI-OBJ-03 | intermediate)

Common Crawl CDXJ records return `filename`, `offset`, and `length`. How do these three fields let an analyst retrieve a single archived page on a 4 GB RAM laptop?

- **A**: By issuing an HTTP `Range: bytes=offset-(offset+length-1)` request for just that compressed WARC record instead of downloading multi-terabyte crawl archives
- **B**: By deleting all other records from Common Crawl's S3 bucket
- **C**: By running a full 100-node Spark cluster locally
- **D**: By passing `offset` to Google `cache:`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Common Crawl stores individual gzipped WARC records consecutively; `offset` and `length` permit single HTTP byte-range downloads of only the needed page.

    - **Why B is incorrect**: Common Crawl S3 buckets are public read-only datasets.
    - **Why C is incorrect**: Byte-range fetching requires only a few kilobytes of RAM via `curl -r` or Python.
    - **Why D is incorrect**: Google `cache:` is retired and unrelated to Common Crawl S3 offsets.

## 22. `M03-Q022` (GOSI-OBJ-01 | beginner)

Why does an ISO 28500 `.warc` capture provide stronger evidentiary provenance than a cropped browser screenshot?

- **A**: WARC preserves the exact outbound HTTP request, raw server response headers, status line, capture timestamp, and verbatim payload bytes.
- **B**: WARC automatically converts images into notarized court affidavits.
- **C**: Screenshots cannot be hashed with SHA-256.
- **D**: WARC removes all HTML tags so only text remains.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    WARC retains complete protocol-level transaction records (`warcinfo`, `request`, `response`) rather than only a visual crop, allowing full DOM and header verification.

    - **Why B is incorrect**: WARC is a technical preservation format, not a legal notarization service.
    - **Why C is incorrect**: Screenshots can be hashed with SHA-256, though they lack underlying HTTP/DOM provenance.
    - **Why D is incorrect**: WARC preserves raw HTTP payload bytes including HTML, scripts, and headers.

## 23. `M03-Q023` (GOSI-OBJ-03 | intermediate)

While translating a German corporate registry extract reading `"ist mit der Northstar Group Ltd. nicht gesellschaftsrechtlich verbunden"`, a quick summary omitted `nicht`. What error occurred and how is it prevented?

- **A**: Negation inversion in translation; prevent by preserving the untranslated primary text and back-translating/checking key legal clauses independently.
- **B**: Circular reporting; prevent by clearing browser cookies.
- **C**: DNS leak; prevent by switching to DoH.
- **D**: PDF incremental update; prevent by running `osint-redact`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Machine translators occasionally drop or invert negation (`nicht` = not); analysts must retain untranslated primary sources and verify critical clauses via back-translation or bilingual review.

    - **Why B is incorrect**: Circular reporting involves repeated unverified citations, not translation negation flips.
    - **Why C is incorrect**: DoH protects DNS transport, not German-to-English accuracy.
    - **Why D is incorrect**: Metadata redaction does not validate translated text.

## 24. `M03-Q024` (GOSI-OBJ-03 | beginner)

A European corporate PDF lists share capital as `1.250.000,00 EUR` and registration date as `04/11/2025` (`DD/MM/YYYY`). What are the accurate normalized values?

- **A**: 1,250.00 EUR and April 11, 2025
- **B**: 1,250,000.00 EUR and 2025-11-04 (November 4, 2025)
- **C**: 125,000.00 EUR and 2025-04-11
- **D**: 1.25 EUR and November 4, 2025

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Many European locales use `.` as thousands separator and `,` as decimal separator (`1,250,000.00 EUR`) alongside `DD/MM/YYYY` (`2025-11-04`).

    - **Why A is incorrect**: Misreading `.` as a decimal point understates capital by 1,000x and swaps day/month.
    - **Why C is incorrect**: Both the numeric scale and ISO month/day are incorrect.
    - **Why D is incorrect**: Misinterprets the thousands separators.

## 25. `M03-Q025` (GOSI-OBJ-03 | intermediate)

When searching for official German corporate filings, why is `site:.de "HRB 99412" (Handelsregister OR Bekanntmachung)` superior to searching `"Northstar Germany corporate filing"` in English?

- **A**: It uses the exact jurisdictional statutory terminology (`Handelsregister`) and universal registration identifier (`HRB 99412`) on regional `.de` domains.
- **B**: English words are blocked by `.de` domains.
- **C**: Google only allows `OR` with German nouns.
- **D**: It bypasses all German registry paywalls automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Local statutory terms paired with unique registration numbers locate authoritative primary records that English-only queries miss.

    - **Why B is incorrect**: `.de` sites can contain English pages, though official statutory notices publish in German.
    - **Why C is incorrect**: Boolean `OR` works in all languages.
    - **Why D is incorrect**: Search operators index public pages only and do not bypass paid registry portals.

## 26. `M03-Q026` (GOSI-OBJ-03 | intermediate)

In `LAB-03-06`, `northstar-group.example` and `unrelated-bakery.example` both display `"Powered by OpenTheme"` in their footer, while `northstar-group.example` and `port-authority.gov.example` share `REG-77410`. Which selector is valid for pivoting?

- **A**: `"Powered by OpenTheme"`, because footers prove corporate ownership
- **B**: `REG-77410`, because a unique registration number has high diagnosticity, whereas generic CMS footers suffer massive false-positive collisions
- **C**: Both selectors prove common corporate control equally
- **D**: Neither—only IP addresses can pivot

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    High-diagnosticity pivots rely on rare, entity-specific identifiers (`REG-77410`) rather than ubiquitous template strings or shared CDN hosts.

    - **Why A is incorrect**: Thousands of unrelated websites share popular CMS footer strings.
    - **Why C is incorrect**: Equating generic CMS footers with official registration IDs leads directly to false attribution.
    - **Why D is incorrect**: Non-network identifiers (registry IDs, unique boilerplate clauses, document authors) are powerful OSINT pivots.

## 27. `M03-Q027` (GOSI-OBJ-03 | beginner)

Which public web directory organizes open-source intelligence tools and public data portals hierarchically by investigative category?

- **A**: OSINT Framework (`osintframework.com`)
- **B**: RFC 5737
- **C**: GnuPG keyserver
- **D**: VirtualBox Guest Additions

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Justin Nordine's OSINT Framework provides a structured public taxonomy of domain-specific OSINT categories and source links.

    - **Why B is incorrect**: RFC 5737 defines IPv4 documentation address blocks.
    - **Why C is incorrect**: Keyservers distribute OpenPGP public keys.
    - **Why D is incorrect**: VirtualBox Guest Additions are VM hypervisor drivers.

## 28. `M03-Q028` (GOSI-OBJ-03 | intermediate)

An analyst needs ongoing updates whenever a government CERT publishes new advisories, without leaking keywords to a cloud search alert service or writing brittle HTML scrapers. Which mechanism fits best?

- **A**: Subscribing to the agency's official RSS 2.0 / Atom feed via a local feed collector (`osint-rss` / local RSS reader)
- **B**: Scraping the HTML homepage every 3 seconds with `curl`
- **C**: Creating a Google Alert linked to a personal Gmail account
- **D**: Running `tcpdump` on `eth0`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Official RSS/Atom XML feeds deliver structured updates reliably with minimal load and zero personal cloud search-alert attribution.

    - **Why B is incorrect**: High-frequency HTML scraping violates polite rate limits and breaks when page CSS changes.
    - **Why C is incorrect**: Personal Gmail alerts create direct investigator attribution and miss unindexed updates.
    - **Why D is incorrect**: `tcpdump` captures local network packets rather than polling public advisories.

## 29. `M03-Q029` (GOSI-OBJ-03 | beginner)

What key limitation applies to almost all public RSS and Atom feeds when conducting historical OSINT research?

- **A**: RSS feeds usually expose only the latest ~10–50 items rather than complete multi-year historical archives.
- **B**: RSS feeds only transmit PNG images, never URLs or dates.
- **C**: RSS requires paid API keys on every website.
- **D**: Atom feeds cannot be parsed in Python.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    RSS/Atom feeds are rolling syndication windows of recent items; historical items drop off as new entries arrive unless archived continuously.

    - **Why B is incorrect**: RSS/Atom are XML metadata feeds carrying titles, links, dates, and summaries.
    - **Why C is incorrect**: Standard RSS/Atom feeds are open public XML endpoints.
    - **Why D is incorrect**: Python's standard `xml.etree.ElementTree` (used by `osint-rss`) parses Atom natively.

## 30. `M03-Q030` (GOSI-OBJ-03 | intermediate)

Running `osint-rss` on two agency feeds (`public-notices-feed.xml` and `notices-atom.xml`) containing 3 total `<item>`/`<entry>` nodes returns only 2 items. Why?

- **A**: The Atom feed XML was ignored automatically.
- **B**: `osint-rss` canonicalized `HTTPS://...:443/...` and `?utm_source=rss` onto the identical normalized URL and deduplicated the duplicate announcement.
- **C**: It deleted the oldest record randomly.
- **D**: RSS 2.0 items cannot coexist with Atom entries.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    `osint-rss` pairs `osint-url` canonicalization with content hashing to collapse identical announcements mirrored across RSS 2.0 and Atom.

    - **Why A is incorrect**: `osint-rss` parses both RSS 2.0 `<item>` and Atom `<entry>` elements.
    - **Why C is incorrect**: Deduplication collapses matching canonical URLs/digests deterministically, not randomly.
    - **Why D is incorrect**: Combining multiple RSS and Atom inputs is a core feature of `osint-rss`.

## 31. `M03-Q031` (GOSI-OBJ-01 | intermediate)

Running `osint-cite` prints `Total Citations: 5 | Independent Origins: 2` and warns `Circular reporting cluster 'OR-TIP-01': 4 sources share one underlying origin`. How should an analyst weigh those 4 news articles?

- **A**: As four independent high-confidence confirmations
- **B**: As a single unverified origin (`1x`) that still requires independent primary corroboration
- **C**: As automatic proof that `OR-PORT-AUTH` is fabricated
- **D**: By deleting all 5 citations from the case

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Four secondary articles echoing one unverified origin (`OR-TIP-01`) possess only the weight of that single origin and cannot override verified primary records (`A1`).

    - **Why A is incorrect**: Treating repeated secondary copies as independent confirmations is the circular reporting fallacy.
    - **Why C is incorrect**: Unverified rumor repetition does not invalidate authoritative primary records.
    - **Why D is incorrect**: Preserve all citations in the audit trail while grading their independence honestly.

## 32. `M03-Q032` (GOSI-OBJ-03 | intermediate)

Why should an analyst never rely solely on the date displayed in a search engine's SERP snippet when building an investigative timeline?

- **A**: Search engines estimate dates from crawls, dynamic page footers, or sitemap updates—meaning an old 2021 post can display a 2026 snippet date.
- **B**: SERP snippet dates are always formatted in Julian astronomical days.
- **C**: Search snippets intentionally add 30 days to every timestamp.
- **D**: Only Bing displays accurate dates.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Dynamic copyright footers (`© 2026`), comment updates, or template edits frequently fool search engine date heuristics; verify internal text, HTTP headers, PDF metadata, and archive first-seen timestamps.

    - **Why B is incorrect**: Search snippets display standard Gregorian calendar dates.
    - **Why C is incorrect**: Date drift stems from page metadata/footer heuristics, not a fixed +30 day offset.
    - **Why D is incorrect**: All search engines face heuristic date-estimation limits.

## 33. `M03-Q033` (GOSI-OBJ-03 | beginner)

Which `wget` flag captures raw HTTP requests and responses directly into a standardized ISO 28500 web archive container during authorized collection?

- **A**: `--warc-file=<name>`
- **B**: `--socks5-hostname`
- **C**: `--spider-only`
- **D**: `--no-check-certificate`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    GNU `wget --warc-file=<name>` writes a `.warc.gz` archive storing full HTTP request/response streams and capture timestamps.

    - **Why B is incorrect**: `--socks5-hostname` is a `curl` proxy flag.
    - **Why C is incorrect**: `--spider` checks URL existence without downloading payload bodies.
    - **Why D is incorrect**: `--no-check-certificate` disables TLS validation and does not create WARC archives.

## 34. `M03-Q034` (GOSI-OBJ-03 | intermediate)

An analyst searching Google finds a document title matching `"Northstar Audit"`, copies the link directly from Google's SERP (`https://www.google.com/url?q=https://northstar-group.example/audit.pdf&sa=U`), and cites that raw wrapper URL in a report. Why is this poor practice?

- **A**: The `google.com/url?q=` wrapper obscures the canonical target domain, hinders deduplication across engines, and adds tracker parameters; unwrap and normalize with `osint-url`.
- **B**: Google wrapper URLs automatically delete the destination PDF.
- **C**: Wrapper URLs convert PDFs into HTML.
- **D**: Only DuckDuckGo URLs are permitted in citations.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Citations must reference the canonical unwrapped target URL alongside UTC retrieval time and preserved artifact SHA-256 hash.

    - **Why B is incorrect**: Redirect wrappers do not delete remote documents.
    - **Why C is incorrect**: Redirect URLs forward clients to the target PDF without converting formats.
    - **Why D is incorrect**: Canonical target URLs—not engine redirect links—belong in citations.

## 35. `M03-Q035` (GOSI-OBJ-03 | intermediate)

What does `<link rel="canonical" href="https://example.org/policy">` inside an HTML page communicate to search engine indexers?

- **A**: That all URL variants (`?utm_source=x`, `http://`, trailing slashes) should be consolidated onto that single preferred URL in the index
- **B**: That the page is blocked from all browsers
- **C**: That the server requires client TLS certificates
- **D**: That the page is archived in Common Crawl

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Canonical link tags instruct search indexers which authoritative URL represents duplicate or parameterized copies of the same page.

    - **Why B is incorrect**: Canonical tags consolidate duplicate URLs; they do not block browsers.
    - **Why C is incorrect**: Mutual TLS is configured at the TLS server layer, not HTML `<link>` tags.
    - **Why D is incorrect**: Canonical tags are crawler hints, not Common Crawl status declarations.

## 36. `M03-Q036` (GOSI-OBJ-03 | beginner)

Which DuckDuckGo feature allows an analyst to type `!w OSINT` or `!wayback example.org` to jump directly into an external site's native search?

- **A**: `!bangs`
- **B**: `before:`
- **C**: `CDXJ`
- **D**: `--warc-file`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    DuckDuckGo `!bang` shortcuts redirect queries directly to thousands of target site searches (Wikipedia `!w`, Wayback `!wayback`, GitHub `!gh`).

    - **Why B is incorrect**: `before:` is a Google date operator.
    - **Why C is incorrect**: CDXJ is Common Crawl's JSON-extended capture index format.
    - **Why D is incorrect**: `--warc-file` is a GNU `wget` flag.

## 37. `M03-Q037` (GOSI-OBJ-03 | intermediate)

Which Common Crawl API endpoint returns the JSON list of all available periodic crawl index collections (e.g., `CC-MAIN-2026-10`)?

- **A**: `https://index.commoncrawl.org/collinfo.json`
- **B**: `https://example.org/robots.txt`
- **C**: `https://web.archive.org/cache`
- **D**: `https://duckduckgo.com/bang`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `https://index.commoncrawl.org/collinfo.json` publishes the authoritative machine-readable list of Common Crawl CDX index endpoints.

    - **Why B is incorrect**: `robots.txt` specifies crawl exclusions for a single origin.
    - **Why C is incorrect**: `web.archive.org/cache` is not a valid Common Crawl endpoint.
    - **Why D is incorrect**: DuckDuckGo Bangs lists search shortcuts, not Common Crawl collections.

## 38. `M03-Q038` (GOSI-OBJ-01 | intermediate)

Why should an analyst run negative/contradiction queries (e.g., `"Northstar Group" (retraction OR hoax OR "not affiliated" OR correction)`) after discovering an apparent incriminating news item?

- **A**: To test for disconfirming evidence, published corrections, or official denials and prevent confirmation bias
- **B**: To make Google delete the original article
- **C**: To bypass `filetype:pdf` restrictions
- **D**: To shorten the URL length

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Actively searching for retractions and counter-claims ensures later corrections aren't missed while early alarming headlines stay ranked high.

    - **Why B is incorrect**: Queries never alter search index contents.
    - **Why C is incorrect**: Negative keyword queries do not bypass filetype filters.
    - **Why D is incorrect**: Keyword terms do not shorten target URLs.

## 39. `M03-Q039` (GOSI-OBJ-03 | intermediate)

A target site renders all its product safety disclosures dynamically via client-side JavaScript `fetch()` calls after initial HTML load. Why might `curl https://target.example/` and Google search miss those disclosures?

- **A**: `curl` fetches only the static initial HTML without executing JS, and search crawlers with tight rendering budgets may defer or skip heavy JS execution.
- **B**: JavaScript `fetch()` traffic uses UDP port 53.
- **C**: HTML pages with JavaScript are banned from TLS.
- **D**: `curl` automatically strips `<p>` tags.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Non-browser CLI fetchers do not execute client-side JavaScript, and search crawlers queue JS rendering separately—creating indexing gaps on SPAs.

    - **Why B is incorrect**: `fetch()` operates over HTTP/HTTPS, not UDP/53.
    - **Why C is incorrect**: JS-heavy sites routinely serve over standard TLS.
    - **Why D is incorrect**: `curl` returns raw HTML bytes verbatim without stripping tags.

## 40. `M03-Q040` (GOSI-OBJ-03 | beginner)

Why must exact Boolean query strings, engine name, regional settings, and UTC execution timestamps be recorded inside `01-collection-log.md`?

- **A**: Search indexes, rankings, and personalization drift continuously; logging exact queries enables teammates and reviewers to reproduce or audit why results changed later.
- **B**: Search engines require logged timestamps before serving page 2.
- **C**: Logging queries encrypts the local hard drive.
- **D**: Without logged queries, `osint-hash` refuses to hash PDFs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Documenting exact query parameters, engine, and UTC time preserves methodological repeatability and auditability under `GOSI-OBJ-01` and `GOSI-OBJ-03`.

    - **Why B is incorrect**: Search engines have no visibility into local Markdown logs.
    - **Why C is incorrect**: Text logs do not encrypt storage.
    - **Why D is incorrect**: `osint-hash` hashes local file bytes independently of Markdown notes.

