# Lesson 10-06: Onion Routing and Cryptographic Foundations

**Lesson ID:** `10-06` | **Estimated Study Duration:** 100 minutes | **Prerequisites:** `10-05` | **Classification:** Advanced Protocol Specialization

## Learning Objectives
1. Explain **fixed-size `514-byte` Tor Cells** (`Command`, `CircID`, `Payload`) and why fixed packet padding mitigates packet-size traffic analysis.
2. Trace **telescoping circuit construction** and the modern **`ntor` Curve25519 key-agreement handshake** providing **Forward Secrecy**.
3. Illustrate nested multi-key encryption and iterative relay peeling mathematically using a self-contained **educational toy demonstration** clearly distinguished from production Tor cryptography.

---

## 1. Fixed-Size Tor Cells & Stream Multiplexing
Unlike arbitrary variable-length IP packets, Tor frames all circuit data into **uniform `514-byte` cells** (`512B` v3 link cells originally, expanded with 4-byte `CircID` -> `514B`):
- **`CircID` + `Command`**: Identifies which multiplexed circuit (`CREATE2`, `CREATED2`, `RELAY`, `DESTROY`) carries the cell on that hop-to-hop TLS link.
- **`RELAY` Cells**: Encrypted across layers (`Payload` = `RelayCommand` [`BEGIN`, `DATA`, `CONNECTED`, `EXTEND2`], `Recognized`, `StreamID`, `Digest`, `Length`, `Data[498]`).
- **Stream Multiplexing**: Several TCP streams (`HTTP GET` to domain A, asset fetch B) carry independent 16-bit `StreamID` tags across *one* already-built Tor circuit to avoid paying circuit setup latency repeatedly (note: cross-origin privacy inside **Tor Browser** deliberately keeps *separate* circuits per first-party site!).

## 2. Telescoping Circuit Setup & `ntor` Forward Secrecy
Historical Tor used slow RSA-1024 `TAP` handshakes. Modern Tor (`tor-spec` Section 5.1.4) runs the fast **`ntor` handshake** combining **Curve25519 ECDH** ephemeral keys (`x, X=g^x`) with each relay's medium-term identity/onion key:
1. Client connects to Guard `R1` over TLS -> sends `CREATE2` carrying `ntor` ephemeral public share -> completes Diffie-Hellman -> derives symmetric session key **`K1`**.
2. Client **telescopes** inside the `K1`-encrypted tunnel (`RELAY_EXTEND2`) asking `R1` to connect onward to Middle `R2` -> `R2` replies `RELAY_EXTENDED2` -> Client verifies relay identity and establishes **`K2`** directly with `R2` (which `R1` never learns!).
3. Client extends identically through `R1 + R2` to Exit `R3` establishing **`K3`**.

> **Why Forward Secrecy Matters:** Because session keys `K1, K2, K3` derive from short-lived Curve25519 ephemeral private shares erased cleanly upon circuit teardown (`DESTROY`), even seizing a relay's disk later cannot decrypt recorded past circuit traffic! In production Tor, payloads inside circuits use **AES-CTR (`AES-128`/`AES-256` stream cipher)** + **SHA-1/SHA-3 digests** (`tor-spec`).

## 3. Simplified Mathematical Demonstration (`Local processing`, Pedagogical Model Only!)

> **Disclaimer:** The short Python demonstration below illustrates *layered nested wrapping and hop-by-hop peeling* using `SHA-256` keystreams purely for pedagogical intuition. It is **NOT** Tor's production `AES-CTR` + `ntor` + `514-byte cell` cryptographic protocol!

```python
# Local processing: conceptual layered onion wrapping and sequential relay peeling
import hashlib

def _xor_keystream(data: bytes, secret: bytes, nonce: bytes) -> bytes:
    stream = b""
    counter = 0
    while len(stream) < len(data):
        stream += hashlib.sha256(secret + nonce + counter.to_bytes(4, "big")).digest()
        counter += 1
    return bytes(a ^ b for a, b in zip(data, stream[: len(data)], strict=True))

k1, k2, k3 = b"guard-key-k1", b"middle-key-k2", b"exit-key-k3"
plaintext = b"GET /advisory HTTP/1.1\r\nHost: civic.example\r\n\r\n"

# Client wraps innermost-first: Exit(K3) -> Middle(K2) -> Guard(K1)
onion_pkt = _xor_keystream(_xor_keystream(_xor_keystream(plaintext, k3, b"n3"), k2, b"n2"), k1, b"n1")
after_guard = _xor_keystream(onion_pkt, k1, b"n1")
after_middle = _xor_keystream(after_guard, k2, b"n2")
after_exit = _xor_keystream(after_middle, k3, b"n3")
assert after_exit == plaintext
print("Recovered intact:", after_exit.splitlines()[0].decode())
```

Notice the critical cryptographic invariant: `after_guard` and `after_middle` remain indistinguishable pseudorandom noise until `Exit` peels the innermost key `k3`!

## 4. References & Next Steps
- Tor Specification (`tor-spec` & Proposal 216 `ntor`): [https://spec.torproject.org/](https://spec.torproject.org/).
- **Next Lesson:** [10-07: Tor Circuits, Relays, and Directory Authorities](10-07-tor-circuits-relays-and-directory-authorities.md)
