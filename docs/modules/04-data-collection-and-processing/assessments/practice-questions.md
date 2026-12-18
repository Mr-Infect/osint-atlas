# Module 04: Data Collection and Processing Assessment

Total verified original practice questions: **50**.
Run interactively via CLI: `.venv/bin/osint-exam --module 04 --count 10`.

## 1. `M04-Q001` (GOSI-OBJ-03 | beginner)

Why does OSINT data collection prefer an ELT (Extract-Load-Transform) architecture over destructive ETL?

- **A**: ELT deletes raw HTML immediately to save disk space.
- **B**: ELT preserves raw acquired responses untouched with SHA-256 hashes before transformation, enabling bug-fix re-parsing and chain-of-custody audits.
- **C**: ETL cannot process JSON files.
- **D**: ELT automatically bypasses rate limits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Preserving raw responses first guarantees analysts can audit provenance and re-run fixed parsers without re-contacting target servers.

    - **Why A is incorrect**: ELT retains raw files rather than deleting them.
    - **Why C is incorrect**: ETL can parse JSON, though discarding raw responses weakens provenance.
    - **Why D is incorrect**: Architecture choice does not bypass API rate limits.

## 2. `M04-Q002` (GOSI-OBJ-01 | beginner)

An unauthenticated public webpage returns `HTTP 200 OK` without requiring a password. Does technical accessibility automatically grant permission to bulk-scrape and redistribute its database?

- **A**: Yes, any `200 OK` response is legally public domain.
- **B**: No—technical accessibility is distinct from legal authorization, platform Terms of Service, copyright, and data-protection rules.
- **C**: Yes, if `User-Agent` is set to Chrome.
- **D**: Only if `robots.txt` is missing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Lawful OSINT respects platform terms, copyright/licensing, rate limits, and privacy regulations rather than treating every unauthenticated endpoint as unrestricted.

    - **Why A is incorrect**: Public websites still carry copyright and terms of service.
    - **Why C is incorrect**: Spoofing headers does not alter legal or TOS boundaries.
    - **Why D is incorrect**: Absence of `robots.txt` does not waive copyright or anti-scraping terms.

## 3. `M04-Q003` (GOSI-OBJ-03 | beginner)

What is the primary transport difference between HTTP/1.1, HTTP/2 (RFC 9113), and HTTP/3 (RFC 9114)?

- **A**: HTTP/2 multiplexes binary streams over one TCP+TLS connection, while HTTP/3 runs over QUIC/UDP to eliminate TCP head-of-line blocking.
- **B**: HTTP/3 disables TLS encryption.
- **C**: HTTP/1.1 uses UDP port 53.
- **D**: HTTP/2 only transfers PNG images.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    HTTP/2 introduces binary stream multiplexing + HPACK over TCP; HTTP/3 moves multiplexing onto QUIC (UDP/443) with built-in TLS 1.3.

    - **Why B is incorrect**: HTTP/3 mandates TLS 1.3 inside QUIC.
    - **Why C is incorrect**: HTTP/1.1 runs over TCP (typically ports 80/443).
    - **Why D is incorrect**: HTTP/2 transfers arbitrary MIME types.

## 4. `M04-Q004` (GOSI-OBJ-03 | intermediate)

A REST collector receives `HTTP/1.1 302 Found` with `Location: https://external-auth.example/login`. Why should redirect following be inspected before fetching blindly?

- **A**: 302 responses contain encrypted SQLite databases.
- **B**: Blindly auto-following redirects can send `Authorization` or cookies to unexpected third-party domains or silently collect HTML login pages as false data.
- **C**: 302 always indicates server hardware failure.
- **D**: curl crashes on 302 unless `--insecure` is passed.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Inspecting `Location` prevents unintended cross-domain hops, token leaks, and Soft-404/login-wall contamination in JSON pipelines.

    - **Why A is incorrect**: 302 is a standard redirect status code.
    - **Why C is incorrect**: 5xx codes indicate server failures, not 302.
    - **Why D is incorrect**: curl handles 302 cleanly; `-L` controls whether it auto-follows.

## 5. `M04-Q005` (GOSI-OBJ-03 | intermediate)

A Python `urllib.request` script sends `Accept-Encoding: gzip` and tries `.read().decode('utf-8')`, crashing with `UnicodeDecodeError: 'utf-8' codec can't decode byte 0x8b`. What happened?

- **A**: The server returned gzip-compressed bytes (`1f 8b` magic header) which `urllib.request` does not auto-decompress.
- **B**: The server returned a PNG image.
- **C**: UTF-8 does not support JSON.
- **D**: TLS decryption failed.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Unlike `requests` or `httpx`, Python's low-level `urllib.request` returns raw compressed HTTP body bytes (`0x1f 0x8b` gzip header) unless explicitly decompressed with `gzip.decompress()`.

    - **Why B is incorrect**: PNG headers start with `0x89 50 4e 47`, whereas `0x1f 0x8b` is gzip.
    - **Why C is incorrect**: RFC 8259 JSON is natively UTF-8.
    - **Why D is incorrect**: TLS errors raise `SSLError` before body decoding.

## 6. `M04-Q006` (GOSI-OBJ-03 | beginner)

Which HTTP status code indicates an explicit server-side rate-limit throttle (`Too Many Requests`) and is frequently paired with a `Retry-After` header?

- **A**: `204`
- **B**: `304`
- **C**: `401`
- **D**: `429`

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    HTTP `429 Too Many Requests` signals rate limiting; well-behaved collectors pause for `Retry-After` seconds or use exponential backoff.

    - **Why A is incorrect**: `204` is No Content success.
    - **Why B is incorrect**: `304` is Not Modified cache validation.
    - **Why C is incorrect**: `401` indicates missing or invalid authentication credentials.

## 7. `M04-Q007` (GOSI-OBJ-03 | intermediate)

Why should analysts prefer DOM parsers (`BeautifulSoup`, `lxml`) over regular expressions when extracting fields from arbitrary HTML?

- **A**: Nested tags, varying attribute order, comments, and multiline whitespace break brittle regexes, whereas DOM parsers construct a structural tag tree.
- **B**: Regexes cannot match `<a` characters.
- **C**: BeautifulSoup executes arbitrary JavaScript automatically.
- **D**: HTML files cannot be opened in UTF-8 without `lxml`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    HTML is not a regular language; tree parsers handle nested elements, unquoted attributes, and CSS/XPath queries reliably.

    - **Why B is incorrect**: Regexes match characters normally but fail on arbitrary nesting.
    - **Why C is incorrect**: BeautifulSoup parses static HTML only and does not execute JS.
    - **Why D is incorrect**: HTML text is plain UTF-8 readable by any text utility.

## 8. `M04-Q008` (GOSI-OBJ-03 | intermediate)

A webpage uses randomized CSS class names (`class="x9a2f"`), making `.x9a2f` brittle, yet a stable label `<th>Registration ID</th>` sits beside `<td>REG-77410</td>`. Which selector approach handles sibling navigation cleanly?

- **A**: XPath via `lxml` (`//th[contains(.,'Registration ID')]/following-sibling::td[1]`)
- **B**: `grep -c`
- **C**: `osint-hash`
- **D**: `tar -xzf`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    XPath supports text predicates and sibling/parent axis traversal (`following-sibling::`), surviving obfuscated CSS class changes.

    - **Why B is incorrect**: `grep -c` only counts matching lines.
    - **Why C is incorrect**: `osint-hash` computes cryptographic digests.
    - **Why D is incorrect**: `tar` unpacks archives.

## 9. `M04-Q009` (GOSI-OBJ-03 | beginner)

What advantage does `<script type="application/ld+json">` embedded inside an HTML page offer an OSINT data extractor?

- **A**: It supplies machine-readable Schema.org JSON metadata (organization name, URL, dates) directly without fragile HTML layout scraping.
- **B**: It automatically installs Playwright.
- **C**: It hides the website from `robots.txt`.
- **D**: It converts CSV into SQLite.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    JSON-LD blocks embedded for search SEO provide structured entities directly inside initial HTML (`osint-extract html` extracts `json_ld`).

    - **Why B is incorrect**: JSON-LD is passive static data.
    - **Why C is incorrect**: JSON-LD does not affect `robots.txt`.
    - **Why D is incorrect**: JSON-LD is a JSON embedding format, not a database converter.

## 10. `M04-Q010` (GOSI-OBJ-03 | intermediate)

In Python, `csv.DictReader` reads a Windows-exported CSV and raises `KeyError: 'entity_id'` even though the first column visibly says `entity_id`. What invisible prefix commonly causes this?

- **A**: A UTF-8 Byte Order Mark (`\ufeff`)—fixed by opening with `encoding="utf-8-sig"`
- **B**: A SHA-256 checksum header
- **C**: A gzip trailer
- **D**: An XML namespace declaration

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Excel/Windows UTF-8 CSV exports prepend `\xef\xbb\xbf` (`\ufeff`), turning the first column name into `'\ufeffentity_id'` unless opened with `utf-8-sig`.

    - **Why B is incorrect**: CSVs do not embed binary SHA-256 headers.
    - **Why C is incorrect**: Gzip compression fails completely as text, not just column 1.
    - **Why D is incorrect**: XML namespaces do not appear in CSV headers.

## 11. `M04-Q011` (GOSI-OBJ-03 | beginner)

Why is JSON Lines (`.jsonl` / NDJSON) preferred over a single giant JSON array `[...]` when storing 500,000 collected OSINT records on a 4 GB RAM laptop?

- **A**: Each line is an independent JSON object that can be streamed, appended, and filtered line-by-line with constant low memory.
- **B**: JSONL files are automatically encrypted with AES-256.
- **C**: JSON arrays cannot store numbers.
- **D**: JSONL requires no UTF-8 encoding.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Streaming `.jsonl` line-by-line avoids loading an entire multi-hundred-megabyte JSON array into RAM at once.

    - **Why B is incorrect**: JSONL is plaintext UTF-8.
    - **Why C is incorrect**: Standard JSON supports numbers cleanly.
    - **Why D is incorrect**: JSONL uses UTF-8 per RFC 8259.

## 12. `M04-Q012` (GOSI-OBJ-02 | intermediate)

Why must Python scripts NEVER pass untrusted YAML configuration or scraped XML through `yaml.load()` or entity-resolving XML parsers?

- **A**: `yaml.load()` can instantiate arbitrary Python objects (remote code execution), and unsafe XML parsers risk XXE / Billion-Laughs DoS; use `yaml.safe_load()` and hardened XML parsers.
- **B**: `yaml.safe_load()` is slower on 10-line files.
- **C**: XML files cannot contain attributes.
- **D**: YAML files strip SHA-256 hashes.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Unsafe YAML deserialization allows arbitrary object execution and unsafe XML entity expansion allows XXE/DoS.

    - **Why B is incorrect**: Safety against arbitrary code execution always outweighs microsecond differences.
    - **Why C is incorrect**: XML natively supports attributes.
    - **Why D is incorrect**: YAML parsing does not alter file hashes.

## 13. `M04-Q013` (GOSI-OBJ-03 | intermediate)

After loading an exported CSV of company IDs into Pandas with default settings, `00412` turned into integer `412`. How should analysts prevent leading-zero loss?

- **A**: Pass explicit string types (`dtype={"id": "string"}` or `dtype=str`) when reading CSVs.
- **B**: Multiply all IDs by 100.
- **C**: Save the CSV as `.docx`.
- **D**: Use `jq -r` on binary Excel `.xlsx` files.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Type inference coerces numeric-looking identifiers into integers, stripping leading zeros; explicit string `dtype` preserves exact identifier text.

    - **Why B is incorrect**: Multiplying corrupts non-zero-padded IDs.
    - **Why C is incorrect**: Word documents are not tabular stores.
    - **Why D is incorrect**: `jq` parses JSON, not `.xlsx` ZIP archives.

## 14. `M04-Q014` (GOSI-OBJ-02 | beginner)

Why should REST API keys and Bearer tokens be sent via HTTP headers (`Authorization: Bearer ...`) and loaded from environment variables rather than passed in URL query strings (`?api_key=...`) or hardcoded in scripts?

- **A**: URL query strings leak secrets into proxy/webserver access logs and browser history, and hardcoded keys leak if scripts enter Git.
- **B**: HTTP headers cannot cross TLS.
- **C**: Query strings only accept integers.
- **D**: Environment variables encrypt network traffic automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Keeping secrets out of URLs and source code prevents log/history exposure and accidental credential commits.

    - **Why B is incorrect**: Headers travel encrypted inside TLS alongside the path/query.
    - **Why C is incorrect**: Query strings accept arbitrary URL-encoded text.
    - **Why D is incorrect**: Env vars isolate secrets from code; TLS encrypts transit.

## 15. `M04-Q015` (GOSI-OBJ-03 | intermediate)

Why is cursor/keyset pagination (`?cursor=...`) more reliable than numeric offset pagination (`?page=4&limit=50`) when collecting a live updating OSINT API?

- **A**: Offset pages shift whenever new records are inserted mid-crawl, causing duplicates or skipped items, whereas cursors anchor deterministically.
- **B**: Offset pagination requires HTTP/3.
- **C**: Cursor pagination automatically removes duplicates from CSV files.
- **D**: Cursor tokens bypass authentication.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Cursor pagination bookmarks the exact position in the ordered stream so live insertions above the bookmark do not shift subsequent pages.

    - **Why B is incorrect**: Both pagination styles work over HTTP/1.1, HTTP/2, and HTTP/3.
    - **Why C is incorrect**: Pagination governs API traversal, not local CSV cleaning.
    - **Why D is incorrect**: Authenticated endpoints still enforce tokens on cursor requests.

## 16. `M04-Q016` (GOSI-OBJ-03 | intermediate)

In `LAB-04-03`, an API client encounters `401 Unauthorized` on the first request and `429 Too Many Requests` (`Retry-After: 2`) on a later authenticated request. What is the correct retry behavior?

- **A**: Fail immediately on `401` (bad/missing credentials will not heal by hammering) and sleep `>= 2s` before retrying `429`.
- **B**: Retry `401` 20 times in a tight loop and abort immediately on `429`.
- **C**: Ignore both status codes and parse the error JSON as records.
- **D**: Switch HTTP to FTP.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Transient throttle/availability statuses (`429`, `502`, `503`, `504`) justify bounded `Retry-After`/backoff retries, whereas `401`/`403`/`404` indicate permanent failure.

    - **Why B is incorrect**: Retrying bad auth locks accounts; aborting on `429` fails valid paginated collection.
    - **Why C is incorrect**: Parsing error payloads as records injects garbage into datasets.
    - **Why D is incorrect**: REST APIs do not serve over FTP.

## 17. `M04-Q017` (GOSI-OBJ-03 | beginner)

Which Python HTTP client provides native `asyncio` support (`AsyncClient`), optional HTTP/2 (`http2=True`), and defaults to `follow_redirects=False`?

- **A**: `HTTPX`
- **B**: `sqlite3`
- **C**: `BeautifulSoup`
- **D**: `ExifTool`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `HTTPX` supports sync + async clients, HTTP/2, and safer default `follow_redirects=False`.

    - **Why B is incorrect**: `sqlite3` is an embedded relational database.
    - **Why C is incorrect**: `BeautifulSoup` parses HTML/XML strings.
    - **Why D is incorrect**: `ExifTool` inspects file metadata.

## 18. `M04-Q018` (GOSI-OBJ-03 | intermediate)

Before launching Playwright to scrape a JavaScript-rendered webpage, what faster, lighter step should an investigator perform in Browser DevTools?

- **A**: Inspect the `Network -> Fetch/XHR` panel to see if the frontend calls a clean JSON endpoint that can be queried directly via HTTP.
- **B**: Disable TLS verification.
- **C**: Run `rm -rf` on `/tmp`.
- **D**: Convert the webpage to `.wav` audio.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Checking DevTools XHR/Fetch often uncovers structured JSON APIs directly, saving hundreds of MB of headless browser RAM (`LAB-04-04`).

    - **Why B is incorrect**: Never disable TLS verification.
    - **Why C is incorrect**: Deleting `/tmp` does not inspect dynamic requests.
    - **Why D is incorrect**: Audio conversion has no relevance to DOM hydration.

## 19. `M04-Q019` (GOSI-OBJ-03 | intermediate)

In Playwright Python, why is `page.wait_for_selector("#dyn-table tbody tr")` preferred over `time.sleep(3)`?

- **A**: It waits deterministically until the target DOM element actually renders (up to timeout), avoiding race failures on slow links and wasted delays on fast links.
- **B**: `time.sleep(3)` deletes cookies.
- **C**: `wait_for_selector` bypasses CAPTCHAs automatically.
- **D**: Playwright throws a syntax error if `time` is imported.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Event/selector-driven waits eliminate flaky fixed sleeps while keeping collection reliable.

    - **Why B is incorrect**: `time.sleep` pauses execution without touching cookies.
    - **Why C is incorrect**: Playwright never bypasses CAPTCHAs (and bypassing gates is prohibited).
    - **Why D is incorrect**: Python allows importing `time`, though deterministic Playwright waits are superior.

## 20. `M04-Q020` (GOSI-OBJ-03 | intermediate)

Running `grep -Eo '\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b' report.txt` extracts `999.12.34.56` and `2.14.0.1`. What limitation of regex extraction does this demonstrate?

- **A**: Syntactic regex patterns cannot validate semantic IPv4 bounds (`0–255`) or distinguish real IPs from software version numbers without post-validation (`ipaddress`).
- **B**: `grep -E` failed to escape dots properly.
- **C**: `999.12.34.56` is a valid RFC 5737 documentation IP.
- **D**: `\b` matches newlines only.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Regex extracts candidate syntax only; semantic validation (`ipaddress.ip_address`) and context inspection are required to discard invalid octets (`999`) and version strings.

    - **Why B is incorrect**: In the command shown, `\.` is properly escaped.
    - **Why C is incorrect**: IPv4 octets cannot exceed `255`.
    - **Why D is incorrect**: `\b` is a zero-width word boundary.

## 21. `M04-Q021` (GOSI-OBJ-03 | intermediate)

Why does `ripgrep` (`rg`) handle untrusted multi-megabyte text dumps more safely than naive Python backtracking regexes containing nested quantifiers like `(a+)+b`?

- **A**: `ripgrep` uses a finite-automaton regex engine with linear time bounds immune to exponential ReDoS backtracking.
- **B**: `ripgrep` ignores regular expressions completely.
- **C**: `ripgrep` uploads files to a cloud regex server.
- **D**: `ripgrep` converts text into DuckDB tables first.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Finite-automaton regex engines evaluate patterns in $O(N)$ linear time without exponential catastrophic backtracking.

    - **Why B is incorrect**: `rg` is a full regex search tool.
    - **Why C is incorrect**: `rg` runs 100% locally.
    - **Why D is incorrect**: `rg` scans raw files directly without database loading.

## 22. `M04-Q022` (GOSI-OBJ-03 | beginner)

Why does `awk -F',' '{print $2}' entities.csv` produce shifted output on row `"ENT-001","Northwind, Inc.","Active"`?

- **A**: Basic `awk -F','` splits naively on every comma character, breaking on the comma inside `"Northwind, Inc."`.
- **B**: `awk` cannot print `$2` when `$1` contains hyphens.
- **C**: CSV files must use `#` instead of commas.
- **D**: UTF-8 strings cannot be printed by `awk`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Simple `-F','` splitting ignores RFC 4180 quote escaping; use Python `csv`, `osint-csv-clean`, SQLite, or DuckDB for quoted CSVs.

    - **Why B is incorrect**: Hyphens inside fields do not affect `$2`.
    - **Why C is incorrect**: RFC 4180 CSVs use commas with double-quote escaping.
    - **Why D is incorrect**: Modern `awk` handles UTF-8 text.

## 23. `M04-Q023` (GOSI-OBJ-03 | intermediate)

Running `osint-time "04/11/2025"` without `--date-order` exits with an error: `Ambiguous slash date '04/11/2025': specify --date-order dmy or mdy explicitly`. Why is failing loudly safer than guessing?

- **A**: `04/11/2025` means November 4 in European/UK registries (`dmy`) vs. April 11 in US registries (`mdy`); guessing silently corrupts investigative timelines by 7 months.
- **B**: Unix timestamps cannot represent November.
- **C**: ISO 8601 forbids the year 2025.
- **D**: Slash dates are always invalid HTML.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Explicitly requiring `--date-order dmy|mdy` prevents silent 7-month timeline corruption when both day and month are <= 12.

    - **Why B is incorrect**: Unix timestamps cover all dates cleanly.
    - **Why C is incorrect**: ISO 8601 formats `2025-11-04` and `2025-04-11` unambiguously.
    - **Why D is incorrect**: Date formatting is an analytical ambiguity issue, not HTML validity.

## 24. `M04-Q024` (GOSI-OBJ-03 | intermediate)

In `LAB-04-02`, `osint-csv-clean vendors.csv --dedup-key entity_id` outputs `Cleaned 3 -> 2 rows (dups=1, conflicts=1)`. What caused `conflicts=1`?

- **A**: Two rows shared `entity_id = ENT-002` while carrying different non-empty `status` values (`Active` vs. `Review`).
- **B**: The CSV file had two header rows.
- **C**: One row contained a `null` value.
- **D**: The file was encoded in UTF-8.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `osint-csv-clean` fills blank cells cleanly while flagging contradictory non-empty values on matching dedup keys so analysts don't miss conflicting evidence.

    - **Why B is incorrect**: Standard CSVs have one header row.
    - **Why C is incorrect**: Blank/`N/A` values filled by a matching row are not counted as conflicting non-empty disagreements.
    - **Why D is incorrect**: UTF-8 encoding does not count as a data conflict.

## 25. `M04-Q025` (GOSI-OBJ-03 | intermediate)

On a 4 GB RAM laptop, an analyst needs to run `GROUP BY` aggregations and analytical joins over a 1.5 GB CSV file (several million rows). Which engine handles this most efficiently without exhausting RAM?

- **A**: DuckDB (`read_csv_auto()` vectorized columnar execution)
- **B**: Loading the entire CSV into LibreOffice Calc
- **C**: Parsing into a single Python list of dictionaries via `json.loads`
- **D**: `grep -rn` in Bash

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    DuckDB streams columnar chunks with out-of-core spilling, executing multi-million-row analytical SQL queries cleanly within strict RAM limits.

    - **Why B is incorrect**: Desktop spreadsheets freeze or truncate past ~1M rows.
    - **Why C is incorrect**: In-memory Python object lists consume many GB of RAM.
    - **Why D is incorrect**: `grep` cannot perform relational joins or SQL `GROUP BY`.

## 26. `M04-Q026` (GOSI-OBJ-03 | beginner)

Why should `CREATE INDEX` be run on join/lookup columns (`entity_id`) in a 100,000-row SQLite database?

- **A**: Indexes turn linear full-table scans into fast logarithmic B-tree lookups during `WHERE` filters and `JOIN`s.
- **B**: Indexes automatically strip HTML tags.
- **C**: SQLite refuses to execute `SELECT` without an index.
- **D**: Indexes encrypt column contents.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    B-tree indexes avoid $O(N \times M)$ nested full-table scans on joins and lookups.

    - **Why B is incorrect**: Indexes do not modify column values.
    - **Why C is incorrect**: SQLite runs `SELECT` without indexes, just much more slowly at scale.
    - **Why D is incorrect**: Indexes speed lookups rather than encrypting data.

## 27. `M04-Q027` (GOSI-OBJ-02 | intermediate)

A script inserts scraped company names into SQLite using `cursor.execute(f"SELECT * FROM orgs WHERE name = '{scraped_name}'")` and crashes when `scraped_name` is `"O'Connor Supply"`. What caused this and how is it fixed?

- **A**: Unescaped string interpolation caused a SQL syntax error and SQL injection risk; fix with parameterized placeholders (`cursor.execute("... WHERE name = ?", (scraped_name,))`).
- **B**: SQLite forbids apostrophes inside UTF-8 text.
- **C**: The database needs DuckDB instead.
- **D**: Apostrophes require Base64 encoding.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Always pass scraped inputs via SQLite `?` parameterized bindings—never string formatting.

    - **Why B is incorrect**: SQLite stores apostrophes cleanly when parameterized.
    - **Why C is incorrect**: DuckDB also requires parameterized queries rather than f-strings.
    - **Why D is incorrect**: Parameterization handles arbitrary text cleanly without Base64.

## 28. `M04-Q028` (GOSI-OBJ-01 | intermediate)

Which three lineage attributes should every normalized record in an OSINT database retain (`LAB-04-06`)?

- **A**: `source_url`, `source_sha256`, and `collected_utc`
- **B**: `local_user`, `ram_gb`, and `screen_width`
- **C**: `proxy_password`, `mac_address`, and `pid`
- **D**: `font_list`, `webgl_vendor`, and `cursor_color`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Recording canonical `source_url`, raw `source_sha256`, and `collected_utc` links every analytical row back to immutable raw evidence.

    - **Why B is incorrect**: Local workstation specs are irrelevant to evidence lineage.
    - **Why C is incorrect**: Credentials and local hardware IDs do not belong in analytic tables.
    - **Why D is incorrect**: Browser fingerprint attributes are not evidence provenance.

## 29. `M04-Q029` (GOSI-OBJ-03 | intermediate)

In `LAB-04-05`, cleaning 100,000 synthetic records produced `rows_written = 95000`, `duplicates_collapsed = 5000`, and `invalid_ts > 0`. What should the analyst do with rows whose `updated_raw` equals `'not-a-date'`?

- **A**: Preserve the entity record with `updated_utc = NULL/''` and increment an explicit invalid-timestamp audit counter rather than silently inventing today's date or dropping the entity silently.
- **B**: Replace `'not-a-date'` with `datetime.now()` silently.
- **C**: Delete the entire 100,000-row dataset.
- **D**: Convert `'not-a-date'` into `'1970-01-01'` without logging.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Never fabricate timestamps (`now()` or `1970-01-01`) during cleaning; keep null/empty dates explicitly and record audit metrics.

    - **Why B is incorrect**: Injecting `now()` creates false recency on historical entities.
    - **Why C is incorrect**: One malformed field does not invalidate 95,000 valid identifiers.
    - **Why D is incorrect**: Fabricating epoch `1970` misleads timeline queries.

## 30. `M04-Q030` (GOSI-OBJ-03 | beginner)

What does `jq -r '.entities[] | [.id, .name] | @csv' entities.json` output?

- **A**: Properly CSV-quoted rows containing `id` and `name` for each object inside the `.entities` array, without outer JSON string quotes (`-r`).
- **B**: A SQLite `.sqlite` file.
- **C**: The SHA-256 hash of `entities.json`.
- **D**: XML `<entity>` tags.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `jq`'s `@csv` formatter combined with `-r` (raw output) emits RFC-compliant CSV lines from JSON arrays.

    - **Why B is incorrect**: `jq` outputs text/JSON/CSV, not binary SQLite files.
    - **Why C is incorrect**: `jq` does not compute SHA-256.
    - **Why D is incorrect**: `@csv` formats comma-separated text, not XML.

## 31. `M04-Q031` (GOSI-OBJ-03 | intermediate)

An automated scraper checks `if resp.status_code == 200:` and saves the body, yet 30 saved files actually contain an HTML 'Please enable JavaScript / Rate Limit' interstitial instead of JSON. What validation check was missing?

- **A**: Validating `Content-Type: application/json` and parsing/checking required JSON schema fields before accepting the response as valid.
- **B**: Disabling TLS.
- **C**: Checking only `len(body) > 0`.
- **D**: Using HTTP/1.0.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Soft errors often return HTTP `200 OK` HTML; verify `Content-Type` and schema fields (`"records" in payload`) prior to ingestion.

    - **Why B is incorrect**: TLS has nothing to do with Soft-200 HTML bodies.
    - **Why C is incorrect**: An HTML error page has `len(body) > 0` and still passes naive length checks.
    - **Why D is incorrect**: Protocol version does not stop Soft-200 responses.

## 32. `M04-Q032` (GOSI-OBJ-03 | intermediate)

What does `osint-json-norm` do when flattening `{"id": "E1", "meta": {"tier": 1, "tags": ["a", "b"]}}`?

- **A**: Produces `{"id": "E1", "meta.tier": 1, "meta.tags": "a; b"}` so nested dictionaries and primitive lists map cleanly into flat tabular columns.
- **B**: Deletes the `meta` sub-object.
- **C**: Converts JSON into XML.
- **D**: Sorts rows alphabetically by `tags`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Dot-path flattening preserves nested scalar attributes and joins primitive lists into readable delimited fields for CSV/SQL ingestion.

    - **Why B is incorrect**: Flattening preserves nested fields rather than discarding them.
    - **Why C is incorrect**: `osint-json-norm` outputs JSONL or CSV.
    - **Why D is incorrect**: Flattening alters structure, not record ordering.

## 33. `M04-Q033` (GOSI-OBJ-03 | beginner)

What is "Mojibake" (such as `MÃ¼nchen` appearing instead of `München`)?

- **A**: Character encoding corruption caused when UTF-8 multi-byte sequences are misdecoded as Latin-1/Windows-1252 and re-encoded.
- **B**: A GnuPG encryption header.
- **C**: A HTTP/3 header compression algorithm.
- **D**: An SQLite primary key index.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Decoding UTF-8 bytes with single-byte Latin-1/CP1252 maps `0xC3 0xBC` (`ü`) into `Ã¼`; standardize encoding inspection at ingestion.

    - **Why B is incorrect**: GnuPG outputs ASCII armor or binary packets, not `Ã¼` text artifacts.
    - **Why C is incorrect**: HTTP/3 uses QPACK.
    - **Why D is incorrect**: SQLite stores UTF-8 cleanly.

## 34. `M04-Q034` (GOSI-OBJ-02 | intermediate)

Why is CSV Formula Injection (`=CMD|...` or `+1+1` inside a scraped CSV cell) an operational safety concern?

- **A**: Opening untrusted CSVs directly in desktop Excel/LibreOffice can execute embedded spreadsheet formulas or external DDE/hyperlink calls.
- **B**: Spreadsheets cannot save UTF-8.
- **C**: It alters the remote server's DNS records.
- **D**: Python `csv.DictReader` executes Excel formulas automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    GUI spreadsheets evaluate cells starting with `=`, `+`, `-`, or `@`; always triage untrusted CSVs in CLI/Python/SQLite first.

    - **Why B is incorrect**: Spreadsheets can export UTF-8, though often with BOM or type coercion.
    - **Why C is incorrect**: Local CSV files do not touch DNS.
    - **Why D is incorrect**: Python's `csv` module reads strings passively and never executes formulas.

## 35. `M04-Q035` (GOSI-OBJ-03 | intermediate)

In `Scrapy`, an analyst sets `CONCURRENT_REQUESTS = 64` and `ROBOTSTXT_OBEY = False` against a small municipal open-data portal. What two operational failures occur?

- **A**: Disregards crawl exclusion preferences and floods a modest public server, risking service disruption and rapid IP/WAF blocking.
- **B**: Forces the portal to switch to DuckDB.
- **C**: Encrypts all HTML pages with GnuPG.
- **D**: Guarantees zero duplicate records.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Polite OSINT collection obeys `ROBOTSTXT_OBEY = True`, low per-domain concurrency (`1–2`), and `AUTOTHROTTLE_ENABLED = True`.

    - **Why B is incorrect**: Client concurrency does not alter server databases.
    - **Why C is incorrect**: Scrapy settings do not encrypt HTML.
    - **Why D is incorrect**: Concurrency has no impact on upstream duplicates.

## 36. `M04-Q036` (GOSI-OBJ-03 | beginner)

What does `sed -n '1,15p' bulk-100k.csv` accomplish on a 100,000-row CSV file?

- **A**: Prints only lines 1 through 15 cleanly to inspect headers and formatting without loading the whole file or modifying it.
- **B**: Deletes lines 1 through 15 from disk.
- **C**: Sorts all 100,000 rows alphabetically.
- **D**: Converts CSV to JSONL.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `-n` suppresses default printing and `'1,15p'` prints only the first 15 lines in read-only streaming mode.

    - **Why B is incorrect**: Without `-i`, `sed` never edits files on disk.
    - **Why C is incorrect**: `sed` streams line-by-line without sorting.
    - **Why D is incorrect**: `sed` does not parse CSV to JSONL.

## 37. `M04-Q037` (GOSI-OBJ-03 | intermediate)

Why does sending `Accept: application/json` in an HTTP `GET` request sometimes return clean structured data from a URL that normally serves HTML to a web browser?

- **A**: Server-side HTTP content negotiation inspects the `Accept` header and serves JSON representation when supported.
- **B**: `Accept` bypasses OAuth authentication.
- **C**: `Accept: application/json` forces HTML5 parsing inside `curl`.
- **D**: Servers always ignore `Accept` headers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Content negotiation (RFC 9110) lets clients declare preferred MIME types via `Accept`, which REST endpoints frequently honor.

    - **Why B is incorrect**: Content negotiation does not bypass authentication.
    - **Why C is incorrect**: `curl` outputs raw response bytes without an HTML5 parser.
    - **Why D is incorrect**: REST frameworks commonly route responses based on `Accept`.

## 38. `M04-Q038` (GOSI-OBJ-03 | intermediate)

A Playwright script captures 50 pages inside a loop on a 4 GB RAM laptop, and memory grows until the OS kills the process. Which cleanup bug usually causes this?

- **A**: Opening new browser instances or pages repeatedly without calling `page.close()` / `browser.close()` or blocking unneeded heavy media.
- **B**: Passing `timeout=10000`.
- **C**: Running in headless mode.
- **D**: Saving outputs as JSONL.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Leaked Chromium renderer processes exhaust 4–8 GB RAM quickly; always close pages/contexts deterministically via `with sync_playwright()`.

    - **Why B is incorrect**: Timeouts prevent hangs rather than leaking memory.
    - **Why C is incorrect**: Headless mode uses *less* RAM than full GUI.
    - **Why D is incorrect**: JSONL writing uses constant tiny memory.

## 39. `M04-Q039` (GOSI-OBJ-03 | advanced)

A SQLite query `SELECT entity_id, COUNT(*) c FROM records GROUP BY entity_id HAVING c > 1` returns `ENT-002 | 2`, and `SELECT DISTINCT status FROM records WHERE entity_id = 'ENT-002'` returns `Active` and `Dissolved`. What does this indicate?

- **A**: Two records for `ENT-002` hold contradictory statuses—requiring timestamp/source-authority inspection rather than blind deletion.
- **B**: SQLite corrupted its B-tree index.
- **C**: Both rows are guaranteed to be `Active`.
- **D**: `HAVING c > 1` filters out duplicates.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    SQL `GROUP BY ... HAVING c > 1` surfaces duplicate keys so analysts can audit contradictory attributes (`Active` vs. `Dissolved`) against provenance timestamps.

    - **Why B is incorrect**: Returning multiple values reflects the ingested data, not database corruption.
    - **Why C is incorrect**: Two distinct status strings prove disagreement.
    - **Why D is incorrect**: `HAVING c > 1` selects *only* keys appearing more than once.

## 40. `M04-Q040` (GOSI-OBJ-03 | beginner)

What does `HTTP 304 Not Modified` returned in response to an `If-None-Match` header tell a periodic OSINT collector?

- **A**: The remote resource's ETag has not changed since the previous fetch, saving bandwidth and confirming unchanged state.
- **B**: The resource was permanently deleted.
- **C**: The collector's API key expired.
- **D**: The server switched to XML.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Conditional caching (`If-None-Match` / `If-Modified-Since`) returns `304` with empty body when content is unchanged, avoiding redundant downloads.

    - **Why B is incorrect**: Deleted resources return `404` or `410`.
    - **Why C is incorrect**: Expired credentials return `401`.
    - **Why D is incorrect**: `304` does not indicate a format change.

## 41. `M04-Q041` (GOSI-OBJ-03 | intermediate)

In Python, why is `unicodedata.normalize("NFC", text)` applied during OSINT text normalization?

- **A**: Two visually identical Unicode strings (e.g., composed `'é'` vs. `'e' + combining acute`) differ at the byte level unless normalized to one canonical form before exact matching.
- **B**: NFC converts text into SHA-256.
- **C**: NFC translates non-English text into English.
- **D**: NFC removes all punctuation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Composed vs. decomposed Unicode representations fail `==` string equality and SQL joins until normalized via `NFC` (or `NFKC`).

    - **Why B is incorrect**: Unicode normalization transforms codepoints, not cryptographic hashes.
    - **Why C is incorrect**: Normalization does not translate languages.
    - **Why D is incorrect**: NFC preserves punctuation and diacritics cleanly in canonical form.

## 42. `M04-Q042` (GOSI-OBJ-03 | intermediate)

In DuckDB, what does `SELECT status, COUNT(*) FROM read_csv_auto('bulk-100k.csv') GROUP BY status` execute?

- **A**: Streams `bulk-100k.csv` directly via DuckDB's vectorized columnar reader and counts records per `status` without creating an intermediate Pandas DataFrame.
- **B**: Uploads the CSV to an external DuckDB cloud server.
- **C**: Modifies `bulk-100k.csv` in place.
- **D**: Drops duplicate rows permanently from disk.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    DuckDB runs in-process locally and reads CSV/Parquet/JSONL files directly with minimal memory overhead.

    - **Why B is incorrect**: DuckDB is embedded and local—zero external cloud transfer.
    - **Why C is incorrect**: `SELECT` is strictly read-only.
    - **Why D is incorrect**: `GROUP BY` aggregates query output without mutating the source CSV.

## 43. `M04-Q043` (GOSI-OBJ-03 | beginner)

What does exponential backoff with jitter do after receiving transient `503 Service Unavailable` or `429` responses?

- **A**: Increases retry wait intervals exponentially (`base * 2^attempt`) plus small random jitter so concurrent workers do not hammer a recovering server simultaneously.
- **B**: Doubles request rate per second.
- **C**: Rotates user accounts automatically.
- **D**: Converts JSON responses into CSV.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Exponential backoff gives overloaded services breathing room while jitter prevents synchronized 'thundering herd' retry spikes.

    - **Why B is incorrect**: Backoff *reduces* request frequency, never doubles it.
    - **Why C is incorrect**: Backoff manages timing, not account rotation.
    - **Why D is incorrect**: Retry logic does not change serialization format.

## 44. `M04-Q044` (GOSI-OBJ-03 | intermediate)

An analyst runs `osint-collect --url https://api.example/records --dry-run`. What happens?

- **A**: Validates the URL, rate-limit, and timeout configuration locally and prints the planned action without sending any network packets.
- **B**: Downloads 25 pages of data into `raw/`.
- **C**: Deletes existing `manifest.json`.
- **D**: Launches Chromium.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `--dry-run` performs pre-flight configuration validation safely offline before touching any target network endpoint.

    - **Why B is incorrect**: Dry-run skips network I/O.
    - **Why C is incorrect**: Dry-run never deletes existing manifests.
    - **Why D is incorrect**: `osint-collect` is an HTTP client, not a browser launcher.

## 45. `M04-Q045` (GOSI-OBJ-03 | intermediate)

In `LAB-04-06`, `osint-pipeline` records `raw_files_manifested = 3` and `normalized_record_count = 5`. Which raw artifacts were hashed into `raw/manifest.json`?

- **A**: `page-001.json`, `page-002.json` (from paginated API), and `organization-page.html` (from `/org`)
- **B**: Only `analytics.sqlite`
- **C**: Only `investigation-report.md`
- **D**: Temporary Python `.pyc` files

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `osint-pipeline` preserves every raw API page and raw HTML page inside `raw/` and hashes them into `raw/manifest.json` before normalizing.

    - **Why B is incorrect**: `analytics.sqlite` is the derived downstream store, not raw input.
    - **Why C is incorrect**: Reports summarize findings after manifest creation.
    - **Why D is incorrect**: Compiled bytecode is never evidence.

## 46. `M04-Q046` (GOSI-OBJ-03 | intermediate)

What is the "Norway Problem" when parsing YAML 1.1 configuration files containing two-letter ISO country codes?

- **A**: Unquoted `NO` (for Norway) is parsed as boolean `False` instead of string `"NO"` unless quoted or parsed under YAML 1.2.
- **B**: YAML rejects UTF-8 Nordic letters.
- **C**: YAML limits files to 100 lines.
- **D**: YAML reverses array order.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    YAML 1.1 treats unquoted `NO`/`YES`/`ON`/`OFF` as booleans; always quote country codes (`"NO"`) and use `yaml.safe_load()`.

    - **Why B is incorrect**: YAML supports UTF-8 characters.
    - **Why C is incorrect**: YAML has no 100-line cap.
    - **Why D is incorrect**: YAML sequences preserve order.

## 47. `M04-Q047` (GOSI-OBJ-03 | intermediate)

What does `osint-time "1794744000"` convert?

- **A**: A 10-digit Unix epoch seconds integer into canonical UTC ISO 8601 (`YYYY-MM-DDTHH:MM:SSZ`).
- **B**: A telephone number into E.164 format.
- **C**: An IPv4 integer into CIDR notation.
- **D**: A 10-digit registration ID into SHA-256.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `osint-time` converts 10-digit seconds and 13-digit millisecond Unix epochs, RFC 2822 strings, and ISO 8601 dates into normalized UTC `Z` timestamps.

    - **Why B is incorrect**: Phone normalization uses `phonenumbers` (Module 05).
    - **Why C is incorrect**: IP parsing uses `ipaddress` (Module 08).
    - **Why D is incorrect**: Hashing uses `osint-hash`.

## 48. `M04-Q048` (GOSI-OBJ-03 | beginner)

Which Python standard-library module provides built-in `HTMLParser` without installing third-party packages, used internally by `osint-extract html`?

- **A**: `html.parser`
- **B**: `sqlite3`
- **C**: `hashlib`
- **D**: `zipfile`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Python's stdlib `html.parser.HTMLParser` parses HTML tags, attributes, tables, and `<script>` blocks cleanly with zero external dependencies.

    - **Why B is incorrect**: `sqlite3` manages relational databases.
    - **Why C is incorrect**: `hashlib` computes cryptographic digests.
    - **Why D is incorrect**: `zipfile` reads/writes ZIP archives.

## 49. `M04-Q049` (GOSI-OBJ-01 | intermediate)

Why should automated OSINT collectors never implement CAPTCHA-solving services or anti-bot WAF evasion?

- **A**: CAPTCHA and access-control gates signal explicit protective boundaries imposed by the resource owner; circumventing them violates ethics, platform terms, and potentially computer-access laws.
- **B**: CAPTCHAs only protect `robots.txt`.
- **C**: Bypassing CAPTCHAs corrupts SQLite B-trees.
- **D**: Playwright automatically disables all CAPTCHAs legally.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Bypassing anti-bot or access-control mechanisms breaches OSINT ethical boundaries (`ETHICS.md`)—stop and report the access block instead.

    - **Why B is incorrect**: CAPTCHAs gate endpoints/forms rather than `robots.txt`.
    - **Why C is incorrect**: Ethics/authorization—not SQLite—governs access boundaries.
    - **Why D is incorrect**: Playwright does not grant permission to bypass anti-bot controls.

## 50. `M04-Q050` (GOSI-OBJ-03 | intermediate)

In `LAB-04-01`, `curl -sS -I http://127.0.0.1:8781/legacy-notice` prints `HTTP/1.1 302 Found` and `Location: /api/v1/records`. Why is seeing `302` *without* `-L` helpful during initial endpoint reconnaissance?

- **A**: It reveals the exact redirect target path (`/api/v1/records`) and allows verifying whether the destination remains inside authorized scope before requesting it.
- **B**: It downloads the entire JSON body twice.
- **C**: It proves `/api/v1/records` requires a client certificate.
- **D**: It clears browser `localStorage`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Inspecting `HEAD`/`-I` without auto-redirect exposes redirect chains and target scope cleanly prior to payload retrieval.

    - **Why B is incorrect**: `-I` sends `HEAD` without downloading bodies.
    - **Why C is incorrect**: A `Location` header reveals the target URI, not mutual TLS requirements.
    - **Why D is incorrect**: `curl` has no browser `localStorage`.

