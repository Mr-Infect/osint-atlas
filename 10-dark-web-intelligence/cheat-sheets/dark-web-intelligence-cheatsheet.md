# Module 10 — Dark Web Intelligence Cheat Sheet

## 1. Tor Circuit vs. v3 Onion Service (`56` Base32 chars + `.onion`)
- **Clearnet exit**: `Client -> Guard -> Middle -> Exit -> Target`: Exit sees **unencrypted DNS/HTTP** if HTTPS isn't used! Always pair HTTPS with Tor Browser.
- **v3 `.onion`**: `56` Base32 chars encode `32B Ed25519 pubkey + 2B SHA3 checksum + 1B version (0x03)`. Uses **6-hop Rendezvous** inside Tor (`Client -> ... -> Rendezvous <- ... <- Onion Service`) — **NO Exit Relay involved!**

## 2. GnuPG Clean Isolation Workflow (`Local processing`)
```bash
export GNUPGHOME=$(mktemp -d) && chmod 700 "$GNUPGHOME"
gpg --import author_pub.asc
gpg --show-keys author_pub.asc          # Check FULL 40-hex fingerprint, NOT short 8-hex keyid!
gpg --verify message.txt.asc message.txt
rm -rf "$GNUPGHOME"
```
*Rule:* Valid signature proves continuity of control over *that specific private key* — never real-world passport identity without out-of-band confirmation!

## 3. Ransomware & Exposure Claim Triage
1. Never visit live leak/criminal stolen-data portals or download victim archives.
2. Verify claims safely via public advisories (`CISA`), timestamps (backdated old breach recycling?), domain scope alignment, and corporate disclosures (`8-K` Item 1.05).

## 4. STIX 2.1 vs. UTXO Accounting Quick Check
- **STIX 2.1** binds **SDOs** (`threat-actor`, `malware`, `indicator`, `attack-pattern`) via **SROs** (`uses`, `indicates`, `attributed-to`) cleanly in `bundle` JSON.
- **UTXO Change Address Caution**: Multi-input common-spending heuristic breaks when **CoinJoin**, **PayJoin**, or **custodial exchange batching** merges unrelated users into one transaction!
