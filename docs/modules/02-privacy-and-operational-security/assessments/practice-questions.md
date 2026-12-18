# Module 02: Privacy and Operational Security Assessment

Total verified original practice questions: **40**.
Run interactively via CLI: `.venv/bin/osint-exam --module 02 --count 10`.

## 1. `M02-Q001` (GOSI-OBJ-02 | beginner)

Which statement accurately distinguishes privacy from anonymity in an OSINT investigation?

- **A**: Privacy hides your IP address from every network relay, while anonymity only encrypts files on disk.
- **B**: Privacy protects content confidentiality and minimizes data, whereas anonymity makes your identity unlinkable within a broader anonymity set.
- **C**: TLS encryption guarantees complete anonymity on any website.
- **D**: Anonymity and privacy are identical terms when using HTTPS.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Privacy protects what is transmitted or stored (e.g., TLS or GnuPG), whereas anonymity hides who is acting by blending traffic into a large, uniform anonymity set.

    - **Why A is incorrect**: Hiding IP addresses across relays relates to anonymity routing, whereas disk encryption protects data confidentiality/privacy.
    - **Why C is incorrect**: TLS encrypts payload contents between client and server, but the server still observes your source IP and SNI.
    - **Why D is incorrect**: HTTPS provides transport privacy/integrity, not source-IP anonymity.

## 2. `M02-Q002` (GOSI-OBJ-02 | intermediate)

During confidential pre-merger due diligence, an analyst queries obscure internal-looking subdomains directly against the target company's authoritative nameserver from a VPN IP. Even without exposing the analyst's personal name, what critical asset was exposed?

- **A**: The analyst's local workstation MAC address
- **B**: The investigative interest and specific selector scope being researched
- **C**: The analyst's GnuPG private key
- **D**: The VPN provider's source code

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Threat modeling protects investigative intent and selectors as critical assets; querying unique hostnames on target-controlled DNS alerts the target to active scrutiny.

    - **Why A is incorrect**: Layer-2 MAC addresses are not routed across the internet past the local subnet.
    - **Why C is incorrect**: DNS queries do not transmit local GnuPG keys.
    - **Why D is incorrect**: Querying an authoritative DNS server does not expose VPN server code.

## 3. `M02-Q003` (GOSI-OBJ-02 | beginner)

What is the correct sequence of the five-step Operational Security (OPSEC) lifecycle?

- **A**: Apply countermeasures, buy VPN, analyze threats, delete logs, identify assets
- **B**: Identify critical information, analyze threats, analyze vulnerabilities, assess risk, apply countermeasures
- **C**: Assess risk, collect data, identify critical information, analyze vulnerabilities, ignore feedback
- **D**: Install Tor Browser, scan ports, analyze threats, encrypt disk, publish report

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    The five-step OPSEC process starts by defining critical information, then evaluates threats, vulnerabilities, and risk before selecting proportionate countermeasures.

    - **Why A is incorrect**: Selecting tools before identifying critical assets and threats leads to mismatched or incomplete protections.
    - **Why C is incorrect**: Risk cannot be assessed accurately prior to identifying critical information and vulnerabilities.
    - **Why D is incorrect**: Port scanning without authorization violates OSINT scope and skips structured threat modeling.

## 4. `M02-Q004` (GOSI-OBJ-02 | intermediate)

While working inside an isolated research VM routed through a VPN, an analyst pastes a target URL directly into a corporate Slack channel to bookmark it. Why is this an OPSEC failure?

- **A**: Slack converts HTTPS links into plaintext FTP links.
- **B**: Chat platforms' server-side link-unfurl bots immediately fetch the URL from corporate/cloud IPs, exposing investigative interest and firing HTTP tokens.
- **C**: Pasting a URL into Slack automatically disables the VM's disk encryption.
- **D**: Slack broadcasts pasted messages over local Wi-Fi mDNS.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Link-preview crawlers operated by chat apps connect directly to the pasted URL from cloud servers, alerting targets or firing canary tokens outside your VM.

    - **Why A is incorrect**: Chat services do not downgrade HTTPS URLs to FTP.
    - **Why C is incorrect**: Host chat messages do not disable hypervisor or OS disk encryption.
    - **Why D is incorrect**: Chat messages are sent over TLS to the chat server, not local mDNS.

## 5. `M02-Q005` (GOSI-OBJ-02 | intermediate)

An analyst runs `curl -A 'Mozilla/5.0 (Windows NT 10.0)' https://target.example` from Python/curl against a modern WAF. Why can the server still identify the request as automated CLI tooling?

- **A**: curl always appends '(via curl)' to the User-Agent string automatically.
- **B**: The TLS ClientHello handshake fingerprint (ciphers, extensions, ALPN ordering) and missing browser header patterns contradict the spoofed Windows User-Agent.
- **C**: TCP SYN packets carry the Python script filename.
- **D**: HTTPS encrypts the User-Agent so the server guesses curl by default.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    TLS fingerprinting (e.g., JA3/JA4) inspects the unencrypted ClientHello cipher and extension profile, exposing a mismatch between a CLI TLS stack and a Windows browser User-Agent.

    - **Why A is incorrect**: Setting `-A` replaces User-Agent verbatim; curl does not append '(via curl)'.
    - **Why C is incorrect**: TCP SYN headers contain network/transport fields, not local filenames.
    - **Why D is incorrect**: Inside TLS, the server decrypts HTTP headers normally; it does not guess blindly.

## 6. `M02-Q006` (GOSI-OBJ-02 | intermediate)

In browser fingerprinting, approximately how many bits of independent entropy are required to uniquely distinguish one browser among 8 billion users?

- **A**: 8 bits
- **B**: 16 bits
- **C**: 33 bits
- **D**: 128 bits

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    2^33 is roughly 8.59 billion, meaning ~33 bits of combined independent entropy from headers, fonts, GPU, and locale suffices to single out an individual browser globally.

    - **Why A is incorrect**: 8 bits distinguishes only 256 states (2^8).
    - **Why B is incorrect**: 16 bits distinguishes only 65,536 states (2^16).
    - **Why D is incorrect**: 128 bits is vastly larger than global human population (~33 bits).

## 7. `M02-Q007` (GOSI-OBJ-02 | intermediate)

Which HTTP header mechanism in Chromium-based browsers can expose CPU architecture (`arm`) and OS platform (`macOS`) after a server responds with `Accept-CH` even if the legacy `User-Agent` header is frozen or spoofed?

- **A**: X-Forwarded-For
- **B**: User-Agent Client Hints (`Sec-CH-UA-Arch`, `Sec-CH-UA-Platform`)
- **C**: Strict-Transport-Security
- **D**: Content-Security-Policy

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    User-Agent Client Hints (`Sec-CH-UA-*`) transmit structured OS, architecture, and version metadata when opted in by the server via `Accept-CH`.

    - **Why A is incorrect**: X-Forwarded-For is added by upstream HTTP proxies/CDNs, not browser Client Hints.
    - **Why C is incorrect**: Strict-Transport-Security is a server response header enforcing HTTPS.
    - **Why D is incorrect**: Content-Security-Policy restricts resource origins on the page rather than reporting client CPU architecture.

## 8. `M02-Q008` (GOSI-OBJ-02 | beginner)

How does Canvas fingerprinting differentiate two browsers running the exact same version of Firefox on different hardware?

- **A**: By reading `/etc/passwd` through HTML5 file APIs
- **B**: By drawing off-screen text/graphics and reading pixel output variations caused by differing OS font rasterizers and GPU drivers
- **C**: By installing a persistent kernel driver via WebAssembly
- **D**: By querying the local DHCP server over HTML canvas

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Subtle differences in OS font rendering (DirectWrite, CoreText, FreeType), anti-aliasing, and graphics drivers yield distinct pixel bytes from `canvas.toDataURL()`.

    - **Why A is incorrect**: Browsers strictly sandbox local filesystem access; Canvas cannot read `/etc/passwd`.
    - **Why C is incorrect**: WebAssembly runs inside the browser sandbox and cannot install kernel drivers.
    - **Why D is incorrect**: Canvas is a 2D/3D graphics rendering API, not a DHCP protocol client.

## 9. `M02-Q009` (GOSI-OBJ-02 | intermediate)

An analyst opens an internal corporate case index (`https://wiki.internal.example/case-42`) and clicks an external link to `https://target-site.example/`. Which HTTP request header can leak the internal case URL to `target-site.example`?

- **A**: Accept-Encoding
- **B**: Referer
- **C**: ETag
- **D**: Host

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    The `Referer` header carries the originating page URL across clicked links unless restricted by `Referrer-Policy` or opened cleanly in a new isolated tab.

    - **Why A is incorrect**: Accept-Encoding lists compression formats like gzip or br.
    - **Why C is incorrect**: ETag is a server cache validator response header, not the originating navigation URL.
    - **Why D is incorrect**: Host identifies the destination server (`target-site.example`), not the source page.

## 10. `M02-Q010` (GOSI-OBJ-02 | beginner)

Why does opening two unrelated OSINT targets in two tabs of the SAME Private/Incognito browser window still allow tracking correlation?

- **A**: Private mode disables TLS encryption.
- **B**: All tabs in the same private session share one ephemeral cookie jar, cache, and storage pool until every private window is closed.
- **C**: Private mode automatically uploads cookies to public search engines.
- **D**: Private mode forces WebGL to broadcast your MAC address.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Private browsing isolates state from your normal profile, not between tabs within the same private session—use separate browser containers or separate profiles per case.

    - **Why A is incorrect**: TLS functions identically in private and normal browser windows.
    - **Why C is incorrect**: Private windows do not upload cookies to search engines.
    - **Why D is incorrect**: WebGL does not access or broadcast Layer-2 MAC addresses.

## 11. `M02-Q011` (GOSI-OBJ-02 | intermediate)

How does browser Storage Partitioning (e.g., Firefox Total Cookie Protection) neutralize traditional third-party tracking cookies?

- **A**: By deleting every first-party login cookie every 5 seconds
- **B**: By keying third-party cookies and storage to the `(top-level site, embedded origin)` pair so each site receives a separate isolated jar
- **C**: By rewriting all JavaScript `localStorage` calls into random SHA-256 errors
- **D**: By blocking all HTTPS connections on port 443

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Partitioning gives an embedded third-party domain a distinct storage jar per top-level site visited, preventing cross-site tracking while preserving embedded widget functionality.

    - **Why A is incorrect**: First-party logins remain intact under storage partitioning.
    - **Why C is incorrect**: localStorage continues to work normally within its partitioned origin.
    - **Why D is incorrect**: Blocking port 443 would break the entire modern web.

## 12. `M02-Q012` (GOSI-OBJ-02 | intermediate)

An investigator clears all browser cookies (`document.cookie`), yet a local tracking server still recognizes the returning browser via `If-None-Match: "etag-1234"`. What mechanism persisted the identifier?

- **A**: HTTP cache `ETag` conditional validation
- **B**: DNSSEC RRSIG records
- **C**: ICMP Echo requests
- **D**: SSH agent forwarding

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    If browser HTTP cache is retained when cookies alone are cleared, the browser sends the server-assigned `ETag` back inside `If-None-Match` headers on subsequent asset requests.

    - **Why B is incorrect**: DNSSEC signatures validate DNS zones and are not HTTP client tracking headers.
    - **Why C is incorrect**: ICMP Echo is a network ping packet unrelated to browser HTTP cache.
    - **Why D is incorrect**: SSH agent forwarding is an SSH authentication feature.

## 13. `M02-Q013` (GOSI-OBJ-02 | advanced)

What is CNAME cloaking in web tracking?

- **A**: Disguising a third-party tracker endpoint under a target's own subdomain via a DNS CNAME record so cookies appear first-party
- **B**: Encrypting cookies inside DNS TXT records
- **C**: Using Tor onion addresses for CDN static images
- **D**: Blocking all third-party scripts with Content-Security-Policy

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    CNAME cloaking points a first-party subdomain (e.g., `metrics.site.example`) via DNS CNAME to a third-party analytics vendor, bypassing naive third-party cookie restrictions.

    - **Why B is incorrect**: DNS TXT records do not store browser HTTP session cookies.
    - **Why C is incorrect**: CNAME cloaking operates on standard public DNS records, not Tor onion services.
    - **Why D is incorrect**: CSP is a defensive browser policy, not a tracking evasion method.

## 14. `M02-Q014` (GOSI-OBJ-02 | intermediate)

Why must an analyst use `curl --socks5-hostname 127.0.0.1:9050` instead of `curl --socks5 127.0.0.1:9050` when routing requests through Tor or a SOCKS5 tunnel?

- **A**: `--socks5` disables TLS certificate validation.
- **B**: `--socks5` resolves DNS hostnames locally before connecting to the proxy (leaking queries to the host DNS resolver), whereas `--socks5-hostname` delegates DNS resolution to the proxy.
- **C**: `--socks5-hostname` automatically strips EXIF metadata from downloaded JPEGs.
- **D**: `--socks5` only works on Windows systems.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Plain `--socks5` performs local `getaddrinfo()` DNS resolution on the host before forwarding the resolved IP; `--socks5-hostname` sends the hostname inside the SOCKS5 handshake.

    - **Why A is incorrect**: TLS verification is controlled by `-k`/`--insecure`, not `--socks5`.
    - **Why C is incorrect**: curl does not parse or strip JPEG EXIF segments.
    - **Why D is incorrect**: Both flags work across Linux, macOS, and Windows.

## 15. `M02-Q015` (GOSI-OBJ-02 | intermediate)

You inspect a captured WebRTC ICE candidate dump and observe `candidate:2 1 udp 1686052607 198.51.100.25 61204 typ srflx`. What does `typ srflx` indicate?

- **A**: A private RFC 1918 LAN IP read from the local NIC
- **B**: A Server-Reflexive public IP discovered via a STUN UDP request—which bypasses TCP-only HTTP proxies
- **C**: A Tor exit relay address
- **D**: An invalid loopback address

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    `srflx` (Server Reflexive) represents the NAT-translated public WAN IP seen by an external STUN server over UDP, exposing real location even behind a TCP HTTP proxy.

    - **Why A is incorrect**: Local interface addresses are labeled `typ host`.
    - **Why C is incorrect**: Tor Browser disables/restricts WebRTC; `srflx` indicates direct STUN discovery.
    - **Why D is incorrect**: 198.51.100.25 is an RFC 5737 documentation public-format IPv4 address, not 127.0.0.1 loopback.

## 16. `M02-Q016` (GOSI-OBJ-02 | beginner)

When inspecting an offline packet capture with `tcpdump -nn -r capture.pcap`, what OPSEC and diagnostic purpose does `-nn` serve?

- **A**: Decrypts AES-256 TLS payloads automatically
- **B**: Disables hostname and port name resolution so tcpdump does not emit outbound DNS PTR queries while reading the trace
- **C**: Deletes all UDP packets from the capture file
- **D**: Routes tcpdump output through Tor

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Without `-n`/`-nn`, tcpdump attempts reverse DNS lookups for every IP in the capture, leaking target IPs to your local DNS resolver during offline analysis.

    - **Why A is incorrect**: tcpdump does not decrypt TLS sessions.
    - **Why C is incorrect**: `-nn` affects display formatting/resolution only and never edits files.
    - **Why D is incorrect**: tcpdump reads local sockets/files and does not route traffic through Tor.

## 17. `M02-Q017` (GOSI-OBJ-02 | intermediate)

Which statement accurately describes the security limitation of DNS over HTTPS (DoH, RFC 8484)?

- **A**: DoH hides your source IP address from every website you subsequently connect to.
- **B**: DoH encrypts DNS queries between your client and the chosen DoH resolver, but shifts query visibility to that resolver and does not anonymize subsequent HTTPS connections.
- **C**: DoH prevents WebRTC STUN leaks automatically.
- **D**: DoH uses UDP port 53 without TLS.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    DoH protects DNS queries from local LAN/ISP passive sniffing on port 443, but the DoH provider sees your queries and target web servers still see your IP/TLS ClientHello.

    - **Why A is incorrect**: Web connections still establish direct TCP/TLS sockets from your IP unless routed through a VPN or Tor.
    - **Why C is incorrect**: WebRTC STUN uses separate UDP peer-connection channels unaffected by DoH.
    - **Why D is incorrect**: DoH operates over HTTPS (TCP/443 or HTTP/3), whereas plaintext DNS uses port 53.

## 18. `M02-Q018` (GOSI-OBJ-02 | intermediate)

In a standard three-hop Tor circuit (Guard -> Middle -> Exit), which relay knows BOTH your real IP address and the destination website hostname?

- **A**: The Guard relay
- **B**: The Middle relay
- **C**: The Exit relay
- **D**: None of the individual relays

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Onion routing separates trust: the Guard knows your IP (not destination), the Middle knows neither, and the Exit knows destination (not your IP).

    - **Why A is incorrect**: The Guard sees your IP and encrypted layers destined for the Middle relay, not the final target.
    - **Why B is incorrect**: The Middle sees only Guard and Exit relay hops.
    - **Why C is incorrect**: The Exit sees the destination connection, not the originating client's IP.

## 19. `M02-Q019` (GOSI-OBJ-02 | intermediate)

An analyst needs to perform 10,000 automated REST API queries against an authorized public registry where rate limits apply and Tor exits are blocked. Which network architecture fits best?

- **A**: Tor Browser clicking manually 10,000 times
- **B**: An isolated research VM or dedicated cloud research host over a standard authorized connection with explicit rate limiting
- **C**: Scripting curl over Tor circuits at 100 requests per second
- **D**: Disabling TLS and running over raw telnet

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    High-volume authorized API collection belongs in a dedicated research VM/host honoring rate limits, avoiding harm to volunteer Tor exit bandwidth.

    - **Why A is incorrect**: Manual clicking does not scale to 10,000 structured queries.
    - **Why C is incorrect**: High-rate scraping over Tor harms volunteer network capacity and triggers immediate exit IP blocks.
    - **Why D is incorrect**: API endpoints require HTTPS; disabling TLS breaks security and fails authentication.

## 20. `M02-Q020` (GOSI-OBJ-02 | beginner)

Why should an investigator leave Tor Browser at its default letterboxed window dimensions rather than maximizing it to full-screen on a 4K monitor?

- **A**: Tor Browser crashes at 4K resolution.
- **B**: Maximizing exposes your exact monitor viewport resolution, shrinking your anonymity set and aiding fingerprinting.
- **C**: Letterboxing accelerates onion circuit speed.
- **D**: Full-screen mode disables onion encryption.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Tor Browser uses rounded letterboxed window sizes so all users report uniform viewport dimensions; maximizing reveals unique screen geometry.

    - **Why A is incorrect**: Maximizing does not crash Tor Browser; it undermines fingerprint uniformity.
    - **Why C is incorrect**: Window size has no impact on Tor relay latency.
    - **Why D is incorrect**: Encryption remains active regardless of window geometry.

## 21. `M02-Q021` (GOSI-OBJ-02 | intermediate)

What is a key security limitation of standard Linux Docker containers compared to Type-2 VirtualBox VMs when opening risky browser pages or untrusted binaries?

- **A**: Docker containers cannot mount read-only volumes.
- **B**: Containers share the host Linux kernel directly, offering a weaker isolation boundary against kernel exploits than a VM with its own guest kernel.
- **C**: VirtualBox VMs cannot take snapshots.
- **D**: Docker containers automatically open host SSH ports to the internet.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Containers isolate processes via namespaces and cgroups atop a shared host kernel, whereas a hypervisor VM runs a separate guest OS kernel.

    - **Why A is incorrect**: Docker explicitly supports `:ro` read-only mounts and `--read-only` root filesystems.
    - **Why C is incorrect**: Snapshots are one of VirtualBox's core isolation strengths.
    - **Why D is incorrect**: Containers do not expose host SSH ports by default.

## 22. `M02-Q022` (GOSI-OBJ-02 | intermediate)

In `docker run --rm --network=none --read-only --cap-drop=ALL -v "$PWD/evidence:/evidence:ro" python:3.12-slim ...`, what does `--network=none` guarantee?

- **A**: Traffic routes automatically over Tor.
- **B**: The container has no external network interfaces, blocking any outbound DNS, HTTP, or SMB tracking callback from inspected files.
- **C**: The container runs with root kernel privileges.
- **D**: The host Wi-Fi adapter is permanently disabled.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    `--network=none` isolates the container's network namespace to loopback only, preventing parsed files from phoning home.

    - **Why A is incorrect**: `--network=none` disables external networking entirely; it does not start Tor.
    - **Why C is incorrect**: `--cap-drop=ALL` reduces capabilities rather than granting kernel privileges.
    - **Why D is incorrect**: Container network namespaces do not modify the host's physical Wi-Fi state.

## 23. `M02-Q023` (GOSI-OBJ-02 | beginner)

When configuring a VirtualBox VM for investigating suspicious links, why must Shared Clipboard and Drag-and-Drop be set to Disabled?

- **A**: To double VM RAM speed
- **B**: To prevent accidental pasting of host secrets into the VM and stop malicious guest scripts from snooping host clipboard contents
- **C**: To enable USB passthrough automatically
- **D**: To convert NAT networking into Tor routing

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    A bidirectional shared clipboard bridges the host-guest isolation boundary, risking secret leakage into the VM or clipboard hijacking from inside it.

    - **Why A is incorrect**: Clipboard settings have negligible effect on RAM speed.
    - **Why C is incorrect**: USB passthrough is a separate setting that should also remain restricted.
    - **Why D is incorrect**: Clipboard sharing does not alter virtual network routing.

## 24. `M02-Q024` (GOSI-OBJ-02 | intermediate)

An analyst needs to inspect a suspicious `.docx` file downloaded from a threat forum for hidden macros and external XML template URLs without launching LibreOffice or Word. Which toolkit is purposefully built for this static triage?

- **A**: REMnux (`olevba` / `oledump` inside an isolated VM or container)
- **B**: Google Docs cloud import
- **C**: Wireshark live capture on `wlan0`
- **D**: KeePassXC

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    REMnux provides static document triage tools (`olevba`, `pdfid`, `exiftool`) safe for inspecting malicious Office/PDF artifacts offline without executing macros or external links.

    - **Why B is incorrect**: Uploading an unvetted target file to a cloud office viewer leaks the file externally and may execute remote references.
    - **Why C is incorrect**: Wireshark captures packets rather than statically parsing `.docx` XML structures.
    - **Why D is incorrect**: KeePassXC is a password vault, not a document malware triage suite.

## 25. `M02-Q025` (GOSI-OBJ-02 | intermediate)

Why does running `exiftool -all= report.pdf` fail to guarantee permanent removal of sensitive `/Author` or `/Creator` metadata from a PDF file?

- **A**: ExifTool does not support PDF files at all.
- **B**: ExifTool writes incremental updates to PDFs, leaving previous metadata objects recoverable inside raw file bytes unless linearized or re-rendered.
- **C**: PDF metadata is stored in the BIOS.
- **D**: `-all=` only deletes image height and width.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Because ExifTool updates PDFs incrementally, deleted tags remain embedded in earlier PDF objects within the raw byte stream until flattened/linearized (e.g., via `qpdf` or clean re-render).

    - **Why A is incorrect**: ExifTool can read and incrementally edit PDF metadata, though with that documented caveat.
    - **Why C is incorrect**: PDF metadata resides inside the PDF file structure itself.
    - **Why D is incorrect**: `-all=` targets writable metadata tags, not image dimensions.

## 26. `M02-Q026` (GOSI-OBJ-02 | beginner)

During an investigation, you capture a JPEG photograph from a public source that contains GPS coordinates and camera serial tags. Should you run `osint-redact` on the file inside `evidence/raw/`?

- **A**: Yes, always strip all collected evidence immediately to save disk space.
- **B**: No—preserve raw collected evidence untouched with its SHA-256 hash; only strip metadata on copies or outgoing reports you author.
- **C**: Yes, because SHA-256 hashes require empty EXIF headers.
- **D**: Only after renaming the JPEG extension to `.txt`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Original collected evidence may hold crucial investigative metadata and must stay immutable under chain of custody; metadata stripping applies to derived outgoing deliverables.

    - **Why A is incorrect**: Destroying metadata on collected evidence erases investigative leads and breaks SHA-256 provenance.
    - **Why C is incorrect**: SHA-256 hashes any byte sequence regardless of EXIF presence.
    - **Why D is incorrect**: Renaming extensions creates deceptive mismatches without protecting privacy.

## 27. `M02-Q027` (GOSI-OBJ-03 | intermediate)

Which PNG chunk types commonly store screenshot tool annotations, author strings, or creation timestamps that `osint-redact` removes?

- **A**: `IHDR` and `IDAT`
- **B**: `tEXt`, `iTXt`, `zTXt`, `eXIf`, and `tIME`
- **C**: `IEND` only
- **D**: `APP1` and `APP13`

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    PNG stores textual and metadata attributes in ancillary chunks (`tEXt`, `iTXt`, `zTXt`, `eXIf`, `tIME`), while `IHDR`/`IDAT`/`IEND` hold essential pixel structure.

    - **Why A is incorrect**: `IHDR` and `IDAT` are critical image header and pixel data chunks—stripping them breaks the image.
    - **Why C is incorrect**: `IEND` is the required end-of-file marker chunk.
    - **Why D is incorrect**: `APP1`/`APP13` are JPEG marker segments, not PNG chunk types.

## 28. `M02-Q028` (GOSI-OBJ-02 | intermediate)

While inspecting a downloaded `.docx` archive offline with `unzip -p`, you discover `TargetMode="External"` pointing to `https://track.example/template.dotx` inside `word/_rels/settings.xml.rels`. What risk does this indicate?

- **A**: The `.docx` file is simply compressed with ZIP64.
- **B**: Opening the document in Word/LibreOffice on a networked host can automatically trigger an external fetch (canary token or remote template payload), exposing your IP and viewer.
- **C**: The document has no text content.
- **D**: The file was encrypted with GnuPG.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    External OOXML relationships cause Office viewers to issue automatic outbound HTTP/SMB requests on document open, acting as a tracking beacon or payload delivery vector.

    - **Why A is incorrect**: `TargetMode="External"` specifies remote URL/UNC retrieval, not compression algorithms.
    - **Why C is incorrect**: Relationship files manage linked resources independently of body text.
    - **Why D is incorrect**: GnuPG-encrypted blobs cannot be unpacked directly as XML by `unzip`.

## 29. `M02-Q029` (GOSI-OBJ-02 | intermediate)

Running `osint-dnslog` flags: `[HIGH] 2026-12-16T08:00:08Z a9f3c7e1b4d8290f6c5a.canary.example -> High-entropy subdomain label matches DNS canary pattern`. What does this finding signify?

- **A**: The DNS resolver returned NXDOMAIN due to a typo.
- **B**: A unique, random-looking token subdomain was resolved—characteristic of a DNS canary token alerting the domain's operator when an artifact was opened or prefetched.
- **C**: DNSSEC validation succeeded.
- **D**: The query was encrypted with DoH.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    DNS canary tokens encode unique per-artifact identifiers as high-entropy first-label subdomains so any stub/recursive DNS resolution triggers an alert on the authoritative server.

    - **Why A is incorrect**: High Shannon entropy labels are programmatically generated IDs, not normal typos.
    - **Why C is incorrect**: Subdomain entropy does not indicate DNSSEC cryptographic status.
    - **Why D is incorrect**: DNS canary lookups can fire over Do53 or DoH alike—the domain's authoritative server still sees the query.

## 30. `M02-Q030` (GOSI-OBJ-02 | beginner)

What does "defanging" a URL (`hxxps://canary[.]example/token`) accomplish when documenting suspicious links in Markdown notes or team chat?

- **A**: Encrypts the URL with AES-256
- **B**: Prevents editors, browsers, and chat unfurl bots from rendering the string as a clickable/auto-fetched live hyperlink
- **C**: Deletes the remote server's DNS record
- **D**: Converts HTTP into SOCKS5

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Defanging breaks automatic URL parsers so neither accidental clicks nor messaging link-preview bots send outbound traffic to suspicious hosts.

    - **Why A is incorrect**: Defanging is textual neutralization, not cryptographic encryption.
    - **Why C is incorrect**: Text formatting in local notes has zero effect on remote DNS records.
    - **Why D is incorrect**: Defanging does not configure proxy routing.

## 31. `M02-Q031` (GOSI-OBJ-02 | intermediate)

Why should an investigator package evidence into `evidence.tar.gz` before encrypting with `gpg --symmetric --cipher-algo AES256`, and also attach `gpg --detach-sign --armor manifest.json`?

- **A**: Tarballs conceal internal directory/file names under encryption, and detached OpenPGP signatures prove both who signed the SHA-256 manifest and that it wasn't altered.
- **B**: GnuPG cannot encrypt files smaller than 10 MB without tar.
- **C**: AES-256 automatically computes SHA-256 manifests without running `osint-manifest`.
- **D**: Detached signatures allow anyone without the passphrase to decrypt `evidence.tar.gz.gpg`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Tar + GPG hides individual filenames inside one encrypted blob; a detached signature binds an analyst's private key to `manifest.json` for authenticity and integrity.

    - **Why B is incorrect**: GnuPG encrypts files of any size; tar bundles directories and obscures internal filenames.
    - **Why C is incorrect**: AES-256 provides confidentiality; manifests provide per-file SHA-256 integrity records.
    - **Why D is incorrect**: Detached signatures verify authenticity/integrity and do not grant decryption access.

## 32. `M02-Q032` (GOSI-OBJ-02 | beginner)

Which free, open-source, offline-first tool is best suited for storing compartmentalized research account passwords, TOTP 2FA secrets, and GnuPG passphrases locally?

- **A**: Plaintext `passwords.txt` synced to cloud drive
- **B**: KeePassXC (`.kdbx` encrypted with AES-256/ChaCha20 and Argon2id)
- **C**: Browser built-in password sync tied to a personal email
- **D**: Git commit messages

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    KeePassXC keeps encrypted `.kdbx` vaults strictly local using strong Argon2id key derivation without exposing secrets to cloud sync or personal accounts.

    - **Why A is incorrect**: Plaintext credential files in cloud folders risk immediate compromise.
    - **Why C is incorrect**: Personal browser sync blends personal identity with research compartments.
    - **Why D is incorrect**: Secrets must never enter Git commit history.

## 33. `M02-Q033` (GOSI-OBJ-02 | intermediate)

When verifying a signed evidence manifest with `gpg --verify manifest.json.asc manifest.json`, what must you verify beyond seeing the words `Good signature`?

- **A**: That the signing key's full cryptographic fingerprint matches the trusted analyst's known key
- **B**: That the file ends in `.txt`
- **C**: That the signature was created over plaintext HTTP
- **D**: That `manifest.json` was deleted afterward

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Any untrusted keypair can produce a mathematically valid `Good signature`; authenticity requires confirming the exact trusted key fingerprint.

    - **Why B is incorrect**: File extensions do not validate cryptographic identity.
    - **Why C is incorrect**: Signature verification is local and independent of HTTP.
    - **Why D is incorrect**: Both the manifest and `.asc` signature are needed for verification.

## 34. `M02-Q034` (GOSI-OBJ-02 | intermediate)

A practitioner creates two separate research accounts for two completely unrelated investigations, but registers both with their personal mobile phone number for SMS 2FA. What OPSEC failure occurred?

- **A**: Storage partitioning
- **B**: Cross-compartment hard linkage via a shared personally identifiable recovery selector
- **C**: Excessive data minimization
- **D**: Tor circuit isolation

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Platform anti-abuse graphs link accounts sharing a phone number or recovery email—and tie both compartments directly to the investigator's real identity.

    - **Why A is incorrect**: Storage partitioning isolates browser state and does not connect phone numbers.
    - **Why C is incorrect**: Supplying personal phone numbers violates rather than exemplifies data minimization.
    - **Why D is incorrect**: Tor circuit isolation does not hide shared account registration phone numbers.

## 35. `M02-Q035` (GOSI-OBJ-02 | beginner)

Which self-hosted open-source tool allows investigators to archive full web pages, screenshots, DOM HTML, and WARC snapshots locally—serving as a private alternative to commercial capture SaaS platforms?

- **A**: ArchiveBox
- **B**: tcpdump
- **C**: dig
- **D**: KeePassXC

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    ArchiveBox is an MIT-licensed self-hosted web archiver storing HTML, DOM, PDFs, screenshots, and WARC snapshots under local analyst control.

    - **Why B is incorrect**: tcpdump captures raw network packets rather than web DOM/PDF archives.
    - **Why C is incorrect**: dig performs DNS lookups.
    - **Why D is incorrect**: KeePassXC manages encrypted credentials.

## 36. `M02-Q036` (GOSI-OBJ-02 | intermediate)

Why does a professional OPSEC workflow mandate running `ip -brief addr show` and `cat /etc/resolv.conf` after a laptop wakes from sleep before resuming an active investigation?

- **A**: To clear Firefox `localStorage` automatically
- **B**: Because VPN tunnels frequently drop or fail to re-bind after sleep, risking silent fallback to residential Wi-Fi IP and ISP DNS resolvers
- **C**: To update Tor Browser's security slider
- **D**: Because sleep mode changes SHA-256 algorithms to MD5

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Sleep/wake network transitions can tear down tunnel interfaces (`tun0`/`wg0`) while background tabs reconnect directly over the physical interface unless kill-switches and post-wake checks are enforced.

    - **Why A is incorrect**: `ip addr` and `resolv.conf` are read-only network diagnostics and do not touch browser storage.
    - **Why C is incorrect**: Tor Browser security levels are configured inside the browser UI.
    - **Why D is incorrect**: System sleep never changes cryptographic hash algorithms.

## 37. `M02-Q037` (GOSI-OBJ-02 | intermediate)

While auditing a captured HTTP header file, `osint-headers` outputs `[MEDIUM] Accept-Language: Regional/multilingual preference adds fingerprint entropy: 'en-US,en;q=0.9,hi-IN;q=0.8'`. Why does this matter?

- **A**: Servers block every browser sending `q=0.9`.
- **B**: A multi-language priority list narrows down the user's geographic/linguistic profile and adds distinguishing entropy across sessions.
- **C**: Accept-Language contains the user's KeePassXC master password.
- **D**: Accept-Language triggers WebRTC UDP STUN requests.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Custom multi-locale `Accept-Language` preferences stand out against uniform `en-US,en;q=0.5` profiles and reveal regional background.

    - **Why A is incorrect**: Quality weights (`q=0.9`) are standard HTTP content negotiation syntax and are not blocked.
    - **Why C is incorrect**: KeePassXC secrets are never sent in HTTP headers.
    - **Why D is incorrect**: WebRTC is triggered by JavaScript `RTCPeerConnection`, not `Accept-Language`.

## 38. `M02-Q038` (GOSI-OBJ-02 | intermediate)

You need to verify whether a commercial VPN tunnel is leaking DNS queries on Linux. Which `dig` output clue immediately confirms DNS queries are bypassing the tunnel?

- **A**: The `ANSWER SECTION` lists an RFC 5737 IP address.
- **B**: The `;; SERVER:` footer shows your local ISP router or corporate gateway (e.g., `192.168.1.1#53`) instead of the VPN/isolated resolver.
- **C**: The DNS TTL value is `300`.
- **D**: The query type is `AAAA`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    The `;; SERVER:` line in `dig` reports the actual responder IP contacted; seeing your local ISP router while the VPN is up proves DNS traffic exited outside the tunnel.

    - **Why A is incorrect**: The returned IP answer reflects the queried domain, not the resolver path.
    - **Why C is incorrect**: TTL=300 is a normal 5-minute caching duration.
    - **Why D is incorrect**: AAAA simply queries IPv6 addresses.

## 39. `M02-Q039` (GOSI-OBJ-02 | advanced)

Why can visiting a plaintext `http://` (non-HTTPS) website over Tor still compromise confidentiality or integrity even though the 3-hop Tor circuit hides your source IP?

- **A**: Tor disables the Guard relay on `http://` URLs.
- **B**: Tor exit relays decrypt the final onion layer and can observe or tamper with unencrypted `http://` traffic between the exit node and the destination server.
- **C**: Plaintext HTTP forces WebRTC to reconnect directly to your ISP.
- **D**: Exit nodes receive your real physical MAC address over HTTP.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Tor encryption ends at the Exit relay; end-to-end TLS (`https://`) is still mandatory to protect payload confidentiality and integrity between the Exit relay and the target server.

    - **Why A is incorrect**: All Tor circuits still traverse Guard, Middle, and Exit hops.
    - **Why C is incorrect**: Tor Browser keeps WebRTC restricted regardless of HTTP vs. HTTPS.
    - **Why D is incorrect**: Exit relays never see your source IP or MAC address.

## 40. `M02-Q040` (GOSI-OBJ-02 | beginner)

Which step closes the loop on a high-sensitivity investigation conducted inside a VirtualBox research VM after evidence manifests have been signed and archived?

- **A**: Leave the VM running with all browser tabs open for future unrelated cases.
- **B**: Revert the VM to its clean baseline snapshot and purge decrypted temporary working copies.
- **C**: Upload the VM virtual disk to a public GitHub repository.
- **D**: Disable Full-Disk Encryption on the host.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Reverting to a clean baseline snapshot eliminates residual browser caches, cookies, and temporary files so subsequent unrelated investigations start uncontaminated.

    - **Why A is incorrect**: Reusing dirty browser/VM state across cases causes cross-case contamination.
    - **Why C is incorrect**: Publishing investigative VM disks violates confidentiality and privacy policies.
    - **Why D is incorrect**: Disabling host encryption weakens security at rest.

