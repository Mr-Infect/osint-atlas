# Lesson 10-08: v3 Onion Service Architecture

**Lesson ID:** `10-08` | **Estimated Study Duration:** 105 minutes | **Prerequisites:** `10-06`, `10-07` | **Classification:** Advanced Protocol Specialization

## Learning Objectives
1. Decode the exact structure of a **Version 3 `.onion` address** (`56` Base32 characters derived directly from an `Ed25519` public identity key + SHA3-256 checksum + version `0x03`).
2. Explain **Blinded Key Rotation (`rend-spec-v3`)**, **Hidden Service Directories (`HSDir`)**, **Introduction Points**, and **Rendezvous Points** across a 6-hop end-to-end flow.
3. Explain why **onion services require ZERO Exit Relays** and analyze v3 trust boundaries vs legacy deprecated v2 `.onion` services.

---

## 1. Self-Authenticating v3 `.onion` Addresses (`Proposal 224` / `rend-spec-v3`)
Legacy **16-character v2 `.onion`** addresses relied on truncated `RSA-1024` SHA-1 hashes (`80` bits)—making collision spoofing tractable and exposing plaintext descriptors to `HSDir` nodes before complete deprecation and removal in Tor `0.4.6+`.

**Modern Version 3 Onion Addresses (`56` lowercase Base32 chars + `.onion`)** bind DNS-free discovery cryptographically to an **`Ed25519` identity public key** (`32` bytes):
$$\text{onion\_address} = \text{Base32}\big(\text{PUBKEY}_{32} \parallel \text{CHECKSUM}_{2} \parallel \text{VERSION}_{1}\big) \parallel \text{".onion"}$$
- **`PUBKEY`** (`32 bytes`): Full `Ed25519` master public identity key—nobody can impersonate an `.onion` without its private key, AND knowing the address alone authenticates endpoint identity!
- **`CHECKSUM`** (`2 bytes`): First 2 bytes of `SHA3-256(".onion checksum" || PUBKEY || 0x03)` catching human typos immediately.
- **`VERSION`** (`1 byte`): `0x03` (`35` raw bytes x 8 bits = `280` bits / `5` bits-per-Base32-char = **56 exact characters**!).

![v3 Onion Introduction and Rendezvous Flow](../assets/v3-onion-intro-rendezvous.svg)

## 2. Six-Step Connection Lifecycle (No Exit Relay Needed!)
Because both client and server remain inside the Tor relay mesh, **neither side touches a Tor Exit Relay** or clearnet IP router:
1. **Service Intro Setup**: Onion service picks ~3 **Introduction Points (`IPs`)**, opens 3-hop circuits to them, and keeps waiting circuits open.
2. **Blinded Descriptor Publication**: Every ~24h time period, the server computes a **key-blinded ephemeral subkey** (via shared-randomness from the Consensus!) and uploads its **encrypted Descriptor** (listing Introduction Points) onto responsible **HSDir** relays. *Critically:* An `HSDir` relay storing descriptors cannot even tell *which* `.onion` address it hosts unless it already possesses that exact `.onion` address (`Descriptor-Blinding` stopped legacy `HSDir` sniffing!).
3. **Client Descriptor Fetch**: User enters `<56chars>.onion` -> client derives the same blinded subkey -> downloads & decrypts the descriptor over a 3-hop circuit to an `HSDir`.
4. **Rendezvous Selection**: Client builds a fresh 3-hop circuit to a random relay designated **Rendezvous Point (`RP`)**, passing a secret random 20-byte `rendezvous_cookie`.
5. **Introduction Handshake**: Client sends an encrypted **`INTRODUCE1`** message (carrying `RP` identity + `cookie` + `ntor` client share) through one of the server's **Introduction Points**.
6. **Rendezvous Bridge**: The Onion Service builds its *own* 3-hop circuit to the client's **Rendezvous Point**, presents matching `cookie` + `ntor` response, and connects cleanly—yielding a **6-hop end-to-end encrypted (`Client <-> ... <-> RP <-> ... <-> Service`)** tunnel!

## 3. Client Authorization, Application Hygiene & Operational Risks
- **Client Authentication (`x25519`)**: Private onion portals (whistleblower/internal nodes) add a per-client `x25519` layer requiring client private keys even to decrypt the service descriptor.
- **Application-Layer Leaks (`Why Config Kills Anonymity`)**: Tor hides IP routing, *not* server-side `/server-status` Apache leaks exposing internal `192.168.x` / hostname configs, forgotten EXIF GPS on posted photos (`07-03`), or reusing the identical clearnet TLS cert/SSH key across both clearnet and `.onion`!

## 4. Safe Checksum Verification (`Local processing`)

```bash
# Local processing: inspect v3 checksum decoding conceptually in Python without running live Tor
.venv/bin/python - <<'PY'
import base64, hashlib
def verify_v3_onion_format(addr: str) -> bool:
    stem = addr.lower().removesuffix(".onion")
    if len(stem) != 56:
        return False
    raw = base64.b32decode(stem.upper())
    pub, chk, ver = raw[:32], raw[32:34], raw[34]
    exp = hashlib.sha3_256(b".onion checksum" + pub + bytes([ver])).digest()[:2]
    return ver == 3 and chk == exp
# Generate synthetic valid Ed25519-shaped test pubkey (NOT real service!)
fake_pub = hashlib.sha256(b"osint-atlas-educational-seed").digest()
fake_chk = hashlib.sha3_256(b".onion checksum" + fake_pub + b"\x03").digest()[:2]
synth_addr = base64.b32encode(fake_pub + fake_chk + b"\x03").decode().lower() + ".onion"
print("Synthetic valid v3 format:", synth_addr, verify_v3_onion_format(synth_addr))
PY
```

## 5. References & Next Steps
- Tor v3 Onion Service Specification (`rend-spec-v3`, Proposal 224): [https://spec.torproject.org/](https://spec.torproject.org/).
- **Next Lesson:** [10-09: Tor Browser Security and Isolation](10-09-tor-browser-security-and-isolation.md)
