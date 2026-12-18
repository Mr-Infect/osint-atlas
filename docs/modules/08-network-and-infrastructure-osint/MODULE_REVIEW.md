# Module 08 — Self-Assessment & Mastery Review

Before moving to Module 09 or taking the full `GOSI` mock exam, confirm you can accomplish each item below without notes:

- [ ] Classify `dig`, `whois`, `crt.sh`, passive DNS, `curl -I`, `openssl s_client`, and `PortScan` accurately across Passive / Direct Interaction / Authorized Scope / Out-of-Scope boundaries.
- [ ] Calculate network ID, broadcast IP, usable host range, and total hosts manually for any IPv4 `/N` CIDR block and expand/compress IPv6 `2001:db8::/32` notation accurately.
- [ ] Trace DNS resolution across Stub -> Recursive -> Root -> `.org` TLD -> Authoritative nameserver, and read `SOA` serial/TTL values, `CAA` flags, and `DNSKEY`/`DS` delegation chains.
- [ ] Explain why `clientTransferProhibited` differs from `serverHold`, and identify GDPR/RDAP redaction gaps versus actual registrant control.
- [ ] Read an `AS_PATH` list left-to-right (origin at rightmost ASN), spot unexpected transit detours, and distinguish `Valid`, `Invalid ASN`, and `Invalid Length` RPKI ROV states.
- [ ] Parse OpenSSL X.509 chain verification output and inspect a 25-domain CDN SAN certificate without assuming shared corporate ownership among unrelated tenants.
- [ ] Reconstruct an SMTP delivery route bottom-to-top inside `.eml` `Received:` headers, pinpoint where external untrusted hops enter, and explain why `SPF=pass` without `From:` alignment fails `DMARC`.
- [ ] Complete `LAB-08-01` through `LAB-08-08` and score 90%+ on the 60 questions in `assessments/module-08-questions.json`.
