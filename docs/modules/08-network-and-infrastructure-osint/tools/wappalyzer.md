# Tool Guide: `Wappalyzer` (Web Technology Profiling)

- **Official Documentation**: [Wappalyzer Documentation](https://www.wappalyzer.com/docs/) | **License**: Commercial SaaS/Extension (Legacy MIT rule corpus archived publicly; freemium SaaS API limits) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Direct network interaction` (when browsing live sites with extension) OR `Local processing` (matching saved HTML/headers offline).

## How Stack Fingerprinting Works
Technology profilers evaluate regular expressions over HTTP response headers (`X-Powered-By`, `Server`), DOM HTML tags (`<script src="...">`, `<meta name="generator">`), cookies (`PHPSESSID`), and global JavaScript variable objects.

## Limitations
Reverse proxies, bundled webpack hashes, static site generators (`MkDocs`, `Hugo`), and security hardening strip version numbers or produce false-positive CSS/JS matches (`08-13`). Always treat inferred framework versions as unverified clues pending authorized patch verification.
