# LAB-02-04: DNS and WebRTC Exposure Analysis

- **Lab ID**: `lab-02-04`
- **Difficulty**: Intermediate
- **Estimated Time**: 45 minutes
- **Network Requirement**: Offline (sanitized DNS logs & WebRTC ICE candidate JSON fixture + optional local `dig` check)
- **Aligned Objectives**: `GOSI-OBJ-02`, `SEC497-S1-01`, `SEC497-S1-03`

## Overview
Analyze a sanitized DNS log fixture using `osint-dnslog` to detect unencrypted `UDP/53` leaks to non-loopback resolvers, internal `.corp` suffix leakage, and high-entropy DNS canary subdomains—and inspect a synthetic WebRTC ICE candidate dump showing how `srflx` STUN candidates leak public IPs around HTTP proxies.
