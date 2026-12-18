# Tor Protocol & v3 Onion Service Architecture Reference

Comprehensive protocol breakdown supporting Lessons `10-05`–`10-08`:

1. **Relay Consensus (`dir-spec`)**: 9 Directory Authorities sign hourly votes setting `Guard`, `Middle`, `Exit`, `BadExit`, and `HSDir` weights across `/16` and `MyFamily` separation guards.
2. **Cell Framing & `ntor` Telescoping**: Fixed `514`-byte cells wrap 3 concentric ephemeral Curve25519 + AES-CTR encryption keys providing forward secrecy.
3. **v3 `.onion` Addressing (`Proposal 224`)**: `Base32(PUBKEY_32 || SHA3_CHECK_2 || 0x03) + ".onion"` (`56` base32 characters). Both Client and Service meet via 3-hop circuits at an elected **Rendezvous Point**—never touching Exit Relays (`10-08`).
4. **Blinded HSDir Descriptors**: Prevent directory relays from identifying or scraping arbitrary hosted onion services passively.
