# Tool Guide: Python Email Parsing (`email` stdlib & Mail Header Analysis)

- **Official Documentation:** https://docs.python.org/3/library/email.html
- **License:** Python Software Foundation License (Built into Python Standard Library)
- **Maintenance Status:** Core Python stdlib (Last verified: `2026-12-17`)
- **Associated Module & Labs:** Module 05 (`05-04`), Module 08 (Email Header Analysis), `LAB-05-03`

## 1. Purpose & Architecture
Python's `email.parser` and `email.policy.default` decode RFC 5322 / MIME `.eml` messages locally without rendering untrusted HTML, fetching remote tracking pixels, or executing attachments—making them ideal for safe OPSEC-compliant inspection of phishing lures, BEC invoices, and public contact disclosures.

## 2. Practical Verification Command (`Local processing`)
```bash
# Command Type: Local processing (safe offline MIME header extraction)
.venv/bin/python -c '
import email.utils
for raw in ["\"Support\" <help+acct9@Northwind-Civic.EXAMPLE>", "spoof@xn--nrthwind-s9a.example"]:
    disp, addr = email.utils.parseaddr(raw)
    local, dom = addr.rsplit("@", 1)
    base_local = local.split("+", 1)[0]
    print(f"raw={raw} -> base={base_local}@{dom.lower()}")
'
```
- **What it does**: Separates untrusted display names from `addr`, isolates RFC 5233 `+tag` sub-addresses, and lowercases domain names without making DNS or HTTP requests.

## 3. Common Mistakes & When NOT to Use
- **Regex Email Anti-Pattern**: Hand-rolled regexes routinely fail quoted local-parts, IDN/Punycode domains, or display-name injection (`"a@real.example" <b@spoof.example>`). Always call `email.utils.parseaddr()` or `getaddresses()` first!
- **Body Rendering Risk**: Never write extracted `text/html` parts to a live browser without air-gapping (`02-09`)—even viewing raw HTML locally can leak IP addresses via `<img src="https://tracker.example/pixel.png">` if opened online.
