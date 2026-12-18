# Lesson 08-10: TLS and X.509 Certificate Architecture

**Lesson ID:** `08-10` | **Estimated Study Duration:** 100 minutes | **Prerequisites:** `04-02`, `08-05` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Explain the role of TLS 1.2/1.3 handshakes (`SNI`, server certificate delivery, public-key verification) in external infrastructure profiling.
2. Parse and verify X.509 v3 certificate fields (`Subject`, `Issuer`, `Serial Number`, `Validity`, `SAN`, `Basic Constraints`, `Key Usage`) using `OpenSSL` and `osint-x509`.
3. Distinguish certificate trust-chain failures (`self-signed`, `expired`, `missing intermediate`) and Certificate Authority revocation states (`CRL`, `OCSP`).

---

## 1. TLS Architecture & Where OSINT Observes Certificates
**Transport Layer Security (`TLS 1.2` `RFC 5246` / `TLS 1.3` `RFC 8446`)** establishes confidentiality, integrity, and server identity before transmitting HTTP traffic. During the handshake:
1. Client sends `ClientHello` carrying **Server Name Indication (`SNI`)**—telling a multi-tenant web server on `198.51.100.10` which hostname certificate to present (`portal.org.example` vs `cdn-tenant.example`).
2. Server responds with its **X.509 v3 Leaf Certificate** plus intermediate CA chain. Notice a key difference between versions: in TLS 1.2, the server certificate travels in cleartext; **TLS 1.3 encrypts the server certificate frame** so passive network wires only observe the SNI (unless Encrypted Client Hello `ECH` is enabled), meaning *direct TLS clients or public CT logs* become essential for certificate inspection!

![X.509 Certificate Chain and CT Merkle Tree](../assets/tls-x509-and-ct-merkle-tree.svg)

## 2. X.509 Certificate Anatomy (`RFC 5280`)

| X.509 Field / Extension | Meaning | Investigative & Forensic Significance |
|---|---|---|
| **Issuer** | Signing Certificate Authority `DN` | Shows Automated DV (`Let's Encrypt`, `Google Trust Services`) vs Paid OV/EV CAs |
| **Subject (`CN` / `O`)** | Primary entity identity (`O=` only validated in OV/EV!) | Domain-Validated (`DV`) certs lack `O=` organization claims entirely; never trust `CN=` over `SAN`! |
| **Subject Alternative Name (`SAN`)** | Explicit DNS hostnames / wildcards / IPs (`RFC 6125`) | Modern browsers ignore `CN` and validate solely against `SAN` entries |
| **Serial Number** | Unique integer assigned by the issuing CA | Uniquely identifies an issuance event (`issuer + serial`) for deduplication/revocation |
| **NotBefore / NotAfter** | UTC validity lifetime (max ~398 days public TLS) | Shows deployment activation timestamps and 90-day ACME renewal cadence |
| **Basic Constraints** | `CA:TRUE` / `CA:FALSE`, `pathlen` | Leaf server certs MUST have `CA:FALSE`; `CA:TRUE` distinguishes Root/Intermediate signers |
| **Authority Info Access (`AIA`) / OCSP** | Issuer URL & OCSP responder endpoint | Used by clients to verify live certificate revocation (`Good`, `Revoked`, `Unknown`) |

## 3. Local OpenSSL Chain Inspection (`Local processing`)

```bash
# Local processing: verify a saved local lab CA -> Intermediate -> Leaf chain offline
openssl x509 -in 08-network-and-infrastructure-osint/datasets/synthetic_certs/leaf_portal.pem -noout -text | grep -A 6 "Subject Alternative Name"
.venv/bin/osint-x509 \
  --cert 08-network-and-infrastructure-osint/datasets/synthetic_certs/leaf_portal.pem \
  --ca-bundle 08-network-and-infrastructure-osint/datasets/synthetic_certs/ca_chain.pem
```

**Expected Output Summary:** Prints parsed `subject`, `issuer`, `serial_number`, `validity_utc`, `san_entries`, `sha256_fingerprint`, and `openssl_verify_ok: true` cleanly against the bundled local trust root.

## 4. Direct Interaction Note & Analytical Limitations
- **Direct Query (`External network request`)**: `openssl s_client -connect host.example:443 -servername host.example </dev/null` initiates a live TCP+TLS handshake with the target server and writes an entry into target access logs.
- **Limitation 1 — DV Automation**: Any actor controlling DNS validation (`HTTP-01` or `DNS-01`) for a freshly registered lookalike domain (`org-support.test`) obtains a valid green-padlock `DV` TLS certificate in 15 seconds. Valid TLS **never implies trustworthiness**.
- **Limitation 2 — Shared Certs**: SaaS platforms bundle unrelated customer domains into a single 50-SAN `Multi-Tenant CDN` certificate (`08-11`).

## 5. Key Takeaways & References
- Trust `SAN` over `CN`, inspect `Issuer + NotBefore` to distinguish ACME automation from enterprise OV/EV certs, and remember Domain Validated TLS proves *DNS/HTTP challenge control*, not benign intent.
- IETF `RFC 5280` (`X.509 PKI`, [https://datatracker.ietf.org/doc/html/rfc5280](https://datatracker.ietf.org/doc/html/rfc5280)) & OpenSSL Docs ([https://docs.openssl.org/](https://docs.openssl.org/))
- **Next Lesson:** [08-11: Certificate Transparency and Correlation](08-11-certificate-transparency-and-correlation.md)
