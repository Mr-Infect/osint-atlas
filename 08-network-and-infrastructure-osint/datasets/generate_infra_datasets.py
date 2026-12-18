"""Deterministic generator for Module 08 synthetic infrastructure, PKI, and `.eml` datasets.

Uses ONLY RFC 2606 / RFC 6761 reserved domains and RFC 5737 / RFC 3849 documentation IPs.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def write_synthetic_infra() -> None:
    d = BASE_DIR / "synthetic_infra"
    d.mkdir(parents=True, exist_ok=True)

    (d / "dns_records.json").write_text(
        json.dumps(
            {
                "metadata": {"license": "CC-BY-SA-4.0", "scope": "synthetic_doc_only"},
                "records": [
                    {"qname": "org.example", "rrtype": "A", "ttl": 300, "rdata": "198.51.100.10"},
                    {"qname": "org.example", "rrtype": "AAAA", "ttl": 300, "rdata": "2001:db8:10::10"},
                    {"qname": "org.example", "rrtype": "NS", "ttl": 3600, "rdata": "ns1.org.example"},
                    {"qname": "org.example", "rrtype": "NS", "ttl": 3600, "rdata": "ns2.org.example"},
                    {"qname": "org.example", "rrtype": "MX", "ttl": 600, "rdata": "10 mx1.org.example"},
                    {"qname": "org.example", "rrtype": "CAA", "ttl": 3600, "rdata": '0 issue "ca.example.net"'},
                    {
                        "qname": "org.example",
                        "rrtype": "TXT",
                        "ttl": 300,
                        "rdata": "v=spf1 ip4:198.51.100.0/26 -all",
                    },
                    {
                        "qname": "_dmarc.org.example",
                        "rrtype": "TXT",
                        "ttl": 300,
                        "rdata": "v=DMARC1; p=reject; rua=mailto:dmarc@org.example",
                    },
                    {
                        "qname": "org.example",
                        "rrtype": "SOA",
                        "ttl": 3600,
                        "rdata": "ns1.org.example hostmaster.org.example 2026121001 7200 900 1209600 300",
                    },
                    {"qname": "org.example", "rrtype": "DNSKEY", "ttl": 3600, "rdata": "257 3 13 <ECDSAP256>"},
                    {"qname": "org.example", "rrtype": "RRSIG", "ttl": 300, "rdata": "A 13 2 300 20261224000000 ..."},
                    {
                        "qname": "status.org.example",
                        "rrtype": "CNAME",
                        "ttl": 120,
                        "rdata": "org-status.saas-vendor.test",
                        "target_nxdomain": True,
                    },
                    {
                        "qname": "portal.org.example",
                        "rrtype": "CNAME",
                        "ttl": 60,
                        "rdata": "edge-pop.cdn-edge.test",
                        "target_nxdomain": False,
                    },
                    {"qname": "10.100.51.198.in-addr.arpa", "rrtype": "PTR", "ttl": 600, "rdata": "portal-origin.org.example"},
                    {"qname": "_sip._tls.org.example", "rrtype": "SRV", "ttl": 600, "rdata": "10 5 5061 sip.org.example"},
                ],
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (d / "historical_dns.json").write_text(
        json.dumps(
            {
                "history": [
                    {
                        "qname": "portal.org.example",
                        "rrtype": "A",
                        "rdata": "198.51.100.10",
                        "first_seen": "2024-01-15T00:00:00Z",
                        "last_seen": "2025-11-30T23:59:59Z",
                    },
                    {
                        "qname": "portal.org.example",
                        "rrtype": "A",
                        "rdata": "203.0.113.50",
                        "first_seen": "2025-12-01T00:00:00Z",
                        "last_seen": "2026-12-15T00:00:00Z",
                    },
                    {
                        "qname": "legacy-campaign.test",
                        "rrtype": "A",
                        "rdata": "192.0.2.88",
                        "first_seen": "2023-03-01T00:00:00Z",
                        "last_seen": "2024-06-01T00:00:00Z",
                    },
                    {
                        "qname": "cafe-bakery.test",
                        "rrtype": "A",
                        "rdata": "192.0.2.88",
                        "first_seen": "2026-08-10T00:00:00Z",
                        "last_seen": "2026-12-15T00:00:00Z",
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (d / "rdap_records.json").write_text(
        json.dumps(
            {
                "records": [
                    {
                        "objectClassName": "domain",
                        "ldhName": "ORG.EXAMPLE",
                        "status": ["client transfer prohibited", "client delete prohibited"],
                        "events": [
                            {"eventAction": "registration", "eventDate": "2019-05-01T10:00:00Z"},
                            {"eventAction": "last changed", "eventDate": "2025-12-01T00:15:00Z"},
                            {"eventAction": "expiration", "eventDate": "2028-05-01T10:00:00Z"},
                        ],
                        "entities": [
                            {
                                "roles": ["registrar"],
                                "vcardArray": ["vcard", [["fn", {}, "text", "Example Corporate Registrar Ltd."]]],
                            },
                            {
                                "roles": ["registrant"],
                                "vcardArray": ["vcard", [["fn", {}, "text", "REDACTED FOR PRIVACY"]]],
                            },
                        ],
                        "notices": [{"title": "Data Redacted for Privacy (GDPR Policy)"}],
                    },
                    {
                        "objectClassName": "domain",
                        "ldhName": "ORG-ALERTS-PORTAL.TEST",
                        "status": ["server hold"],
                        "events": [
                            {"eventAction": "registration", "eventDate": "2026-12-10T03:45:00Z"},
                            {"eventAction": "expiration", "eventDate": "2027-12-10T03:45:00Z"},
                        ],
                        "entities": [
                            {
                                "roles": ["registrar"],
                                "vcardArray": ["vcard", [["fn", {}, "text", "Budget Bulk Domains Test"]]],
                            }
                        ],
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (d / "rir_ip_rdap.json").write_text(
        json.dumps(
            {
                "records": [
                    {
                        "objectClassName": "ip network",
                        "rir": "ARIN",
                        "handle": "NET-198-51-100-0-1",
                        "name": "DOC-ISP-BACKBONE",
                        "startAddress": "198.51.100.0",
                        "endAddress": "198.51.100.255",
                        "type": "DIRECT ALLOCATION",
                        "status": ["active"],
                        "events": [{"eventAction": "registration", "eventDate": "2020-02-01T00:00:00Z"}],
                        "entities": [
                            {"roles": ["abuse"], "vcardArray": ["vcard", [["fn", {}, "text", "abuse@isp.example.net"]]]}
                        ],
                    },
                    {
                        "objectClassName": "ip network",
                        "rir": "ARIN",
                        "handle": "NET-198-51-100-0-2",
                        "name": "ORG-EXAMPLE-DMZ",
                        "startAddress": "198.51.100.0",
                        "endAddress": "198.51.100.63",
                        "type": "REASSIGNED",
                        "status": ["active"],
                        "events": [{"eventAction": "registration", "eventDate": "2023-07-12T00:00:00Z"}],
                        "entities": [
                            {"roles": ["registrant"], "vcardArray": ["vcard", [["fn", {}, "text", "Civic Monitoring Org Example"]]]}
                        ],
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (d / "bgp_routes.json").write_text(
        json.dumps(
            {
                "routes": [
                    {
                        "prefix": "198.51.100.0/24",
                        "as_path": ["AS64510", "AS64512", "AS64520"],
                        "collector": "routeviews-doc01",
                    },
                    {
                        "prefix": "198.51.100.0/25",
                        "as_path": ["AS64510", "AS64512", "AS64520", "AS64520"],
                        "collector": "ripe-ris-doc00",
                    },
                    {
                        "prefix": "198.51.100.128/25",
                        "as_path": ["AS64510", "AS64515", "AS64599"],
                        "collector": "ripe-ris-doc00",
                    },
                    {
                        "prefix": "203.0.113.0/24",
                        "as_path": ["AS64510", "AS64530"],
                        "collector": "routeviews-doc01",
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (d / "rpki_roas.json").write_text(
        json.dumps(
            {
                "roas": [
                    {"prefix": "198.51.100.0/24", "asn": "AS64520", "max_length": 24}
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (d / "ct_logs.json").write_text(
        json.dumps(
            {
                "entries": [
                    {
                        "issuer": "CN=Synthetic Intermediate CA",
                        "serial_number": "1001A",
                        "entry_type": "precert",
                        "not_before": "2026-10-01T00:00:00Z",
                        "not_after": "2026-12-30T23:59:59Z",
                        "san_domains": ["portal.org.example", "staging-api.org.example"],
                    },
                    {
                        "issuer": "CN=Synthetic Intermediate CA",
                        "serial_number": "1001A",
                        "entry_type": "leaf",
                        "not_before": "2026-10-01T00:00:00Z",
                        "not_after": "2026-12-30T23:59:59Z",
                        "san_domains": ["portal.org.example", "staging-api.org.example"],
                    },
                    {
                        "issuer": "CN=Edge CDN Public CA",
                        "serial_number": "9988F",
                        "entry_type": "leaf",
                        "not_before": "2026-11-05T12:00:00Z",
                        "not_after": "2027-02-03T12:00:00Z",
                        "san_domains": [
                            "portal.org.example",
                            "cafe-bakery.test",
                            "city-library.test",
                            "harbor-ferry.test",
                            "botanical-park.test",
                            "music-hall.test",
                        ],
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (d / "cloud_inventory.json").write_text(
        json.dumps(
            {
                "assets": [
                    {
                        "hostname": "org.example",
                        "ips": ["198.51.100.10"],
                        "asn": "AS64520",
                        "hosting_model": "dedicated_owned",
                        "cert_serial": "1001A",
                        "nameserver": "ns1.org.example",
                        "dmarc_policy": "reject",
                        "cert_days_remaining": 45,
                    },
                    {
                        "hostname": "staging-api.org.example",
                        "ips": ["198.51.100.14"],
                        "asn": "AS64520",
                        "hosting_model": "dedicated_owned",
                        "cert_serial": "1001A",
                        "nameserver": "ns1.org.example",
                        "open_ports": [443, 5432],
                        "cert_days_remaining": 7,
                    },
                    {
                        "hostname": "status.org.example",
                        "hosting_model": "third_party_saas_cname",
                        "dangling_cname": True,
                        "nameserver": "ns1.org.example",
                    },
                    {
                        "hostname": "portal.org.example",
                        "ips": ["203.0.113.50"],
                        "asn": "AS64530",
                        "hosting_model": "shared_cdn_edge",
                        "cert_serial": "9988F",
                        "multi_tenant_cert": True,
                        "shared_registrar_ns": False,
                    },
                    {
                        "hostname": "cafe-bakery.test",
                        "ips": ["203.0.113.50"],
                        "asn": "AS64530",
                        "hosting_model": "shared_cdn_edge",
                        "cert_serial": "9988F",
                        "multi_tenant_cert": True,
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (d / "http_responses.json").write_text(
        json.dumps(
            {
                "url": "https://portal.org.example/",
                "status_code": 200,
                "headers": {
                    "Server": "cdn-edge-proxy",
                    "Via": "1.1 cdn-pop-doc01",
                    "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
                    "Content-Security-Policy": "default-src 'self'; script-src 'self' https://static.org.example",
                    "Set-Cookie": "edge_session=synth123; Secure; HttpOnly; SameSite=Lax",
                },
            },
            indent=2,
        ),
        encoding="utf-8",
    )


def write_synthetic_certs() -> None:
    cdir = BASE_DIR / "synthetic_certs"
    cdir.mkdir(parents=True, exist_ok=True)
    openssl = shutil.which("openssl")
    if not openssl:
        raise RuntimeError("openssl required to generate synthetic lab X.509 fixtures.")

    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        ext_ca = td / "ca_ext.cnf"
        ext_ca.write_text("basicConstraints=critical,CA:TRUE\nkeyUsage=critical,keyCertSign,cRLSign\n", encoding="utf-8")

        ext_leaf = td / "leaf_ext.cnf"
        ext_leaf.write_text(
            "basicConstraints=CA:FALSE\nsubjectAltName=DNS:portal.org.example,DNS:staging-api.org.example\n",
            encoding="utf-8",
        )
        ext_cdn = td / "cdn_ext.cnf"
        ext_cdn.write_text(
            "basicConstraints=CA:FALSE\nsubjectAltName=DNS:portal.org.example,DNS:cafe-bakery.test,DNS:city-library.test,DNS:harbor-ferry.test,DNS:botanical-park.test,DNS:music-hall.test\n",
            encoding="utf-8",
        )

        # 1. Root CA (private key discarded cleanly outside repo inside temp dir)
        subprocess.run(
            [
                openssl, "req", "-x509", "-newkey", "rsa:2048", "-nodes",
                "-keyout", str(td / "root.key"), "-out", str(cdir / "root_ca.pem"),
                "-days", "3650", "-subj", "/CN=OSINT-ATLAS Synthetic Root CA/O=Lab PKI",
            ],
            check=True, capture_output=True,
        )
        # 2. Intermediate CA
        subprocess.run(
            [
                openssl, "req", "-newkey", "rsa:2048", "-nodes",
                "-keyout", str(td / "inter.key"), "-out", str(td / "inter.csr"),
                "-subj", "/CN=OSINT-ATLAS Synthetic Intermediate CA/O=Lab PKI",
            ],
            check=True, capture_output=True,
        )
        subprocess.run(
            [
                openssl, "x509", "-req", "-in", str(td / "inter.csr"),
                "-CA", str(cdir / "root_ca.pem"), "-CAkey", str(td / "root.key"), "-CAcreateserial",
                "-out", str(cdir / "intermediate_ca.pem"), "-days", "1825", "-extfile", str(ext_ca),
            ],
            check=True, capture_output=True,
        )
        (cdir / "ca_chain.pem").write_text(
            (cdir / "intermediate_ca.pem").read_text(encoding="utf-8")
            + (cdir / "root_ca.pem").read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        # 3. Leaf cert for org.example
        subprocess.run(
            [
                openssl, "req", "-newkey", "rsa:2048", "-nodes",
                "-keyout", str(td / "leaf.key"), "-out", str(td / "leaf.csr"),
                "-subj", "/CN=portal.org.example/O=Civic Monitoring Org Example",
            ],
            check=True, capture_output=True,
        )
        subprocess.run(
            [
                openssl, "x509", "-req", "-in", str(td / "leaf.csr"),
                "-CA", str(cdir / "intermediate_ca.pem"), "-CAkey", str(td / "inter.key"), "-CAcreateserial",
                "-out", str(cdir / "leaf_portal.pem"), "-days", "365", "-extfile", str(ext_leaf),
            ],
            check=True, capture_output=True,
        )
        # 4. Multi-tenant CDN SAN leaf cert
        subprocess.run(
            [
                openssl, "req", "-newkey", "rsa:2048", "-nodes",
                "-keyout", str(td / "cdn.key"), "-out", str(td / "cdn.csr"),
                "-subj", "/CN=edge.cdn-edge.test",
            ],
            check=True, capture_output=True,
        )
        subprocess.run(
            [
                openssl, "x509", "-req", "-in", str(td / "cdn.csr"),
                "-CA", str(cdir / "intermediate_ca.pem"), "-CAkey", str(td / "inter.key"), "-CAcreateserial",
                "-out", str(cdir / "leaf_multitenant_cdn.pem"), "-days", "90", "-extfile", str(ext_cdn),
            ],
            check=True, capture_output=True,
        )


def write_synthetic_emails() -> None:
    edir = BASE_DIR / "synthetic_emails"
    edir.mkdir(parents=True, exist_ok=True)

    (edir / "notice_impersonation.eml").write_text(
        "\r\n".join(
            [
                "Return-Path: <bounce@notice-alerts.test>",
                "Delivered-To: analyst@org.example",
                "Received: from mx-in.org.example ([198.51.100.12]) by mailstore.org.example with ESMTPS id id901; Thu, 10 Dec 2026 14:05:10 +0000",
                "Received: from mailer.notice-alerts.test ([192.0.2.77]) by mx-in.org.example with ESMTP id id900; Thu, 10 Dec 2026 14:05:05 +0000",
                "Received: from forged.internal.local ([10.99.99.5]) by mailer.notice-alerts.test; Thu, 10 Dec 2026 16:00:00 +0000",
                "Authentication-Results: mx-in.org.example; spf=pass smtp.mailfrom=notice-alerts.test; dkim=pass header.d=notice-alerts.test; dmarc=fail (p=REJECT)",
                "DKIM-Signature: v=1; a=rsa-sha256; d=notice-alerts.test; s=s1; h=from:to:subject; b=SYNTHETIC==",
                'From: "Compliance Office" <compliance@org.example>',
                "Reply-To: verify-desk@notice-alerts.test",
                "To: staff@org.example",
                "Subject: Urgent Synthetic Credential Policy Verification",
                "Message-ID: <20261210140500.77@notice-alerts.test>",
                "MIME-Version: 1.0",
                "Content-Type: text/plain; charset=utf-8",
                "",
                "Harmless educational synthetic notice testing unaligned SPF/DKIM against visible From.",
            ]
        )
        + "\r\n",
        encoding="utf-8",
    )

    (edir / "legitimate_forwarded.eml").write_text(
        "\r\n".join(
            [
                "Return-Path: <list-bounces@partner-list.example.net>",
                "Delivered-To: analyst@org.example",
                "Received: from fwd.partner-list.example.net ([203.0.113.25]) by mx-in.org.example with ESMTPS id id772; Fri, 11 Dec 2026 09:20:05 +0000",
                "Received: from outbound.civic-partner.example ([198.51.100.40]) by fwd.partner-list.example.net with ESMTPS id id771; Fri, 11 Dec 2026 09:20:01 +0000",
                "Authentication-Results: mx-in.org.example; spf=softfail smtp.mailfrom=partner-list.example.net; dkim=pass header.d=civic-partner.example; dmarc=pass header.from=civic-partner.example; arc=pass",
                "DKIM-Signature: v=1; a=rsa-sha256; d=civic-partner.example; s=key2026; h=from:to:subject:date; b=SYNTHETICOK==",
                'From: "Updates" <updates@civic-partner.example>',
                "To: analyst@org.example",
                "Subject: Weekly Public Environmental Report",
                "Message-ID: <20261211092000.1@civic-partner.example>",
                "MIME-Version: 1.0",
                "Content-Type: text/plain; charset=utf-8",
                "",
                "Harmless synthetic email demonstrating valid aligned DKIM surviving legitimate mailing-list forwarding.",
            ]
        )
        + "\r\n",
        encoding="utf-8",
    )


def main() -> int:
    write_synthetic_infra()
    write_synthetic_certs()
    write_synthetic_emails()
    print("[OK] Generated Module 08 synthetic datasets cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
