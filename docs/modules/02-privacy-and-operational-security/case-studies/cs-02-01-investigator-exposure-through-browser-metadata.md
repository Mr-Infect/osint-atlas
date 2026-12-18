# Case Study 02-01: Investigator Exposure Through Browser Metadata and WebRTC (Reconstructed Educational Scenario)

- **Case Study ID**: `cs-02-01`
- **Classification**: Reconstructed educational scenario (synthetic entities: `solstice-supply.example`, `198.51.100.25`)
- **Primary Concept**: Why a proxy or single browser extension fails when Client Hints, `Referer`, and WebRTC STUN are ignored.

## 1. Background & Investigation Requirements
A due-diligence researcher was tasked with verifying public product listings on `solstice-supply.example` prior to an internal vendor audit, under the strict requirement that **neither the researcher's employer nor physical city** be disclosed to the vendor's web server.

## 2. Methodology & Evidence
The researcher configured an HTTP proxy (`127.0.0.1:8080`) in a standard desktop Chromium browser and installed a single "User-Agent Switcher" extension pretending to be `Windows Firefox`. Post-session audit of a local test capture revealed four telemetry leaks:
1. **`Sec-CH-UA-Platform: "macOS"` & `Sec-CH-UA-Arch: "arm"`**: Chromium sent Apple Silicon Client Hints that directly contradicted the spoofed Windows Firefox `User-Agent`.
2. **`Referer: https://intranet.acmecorp.example/audits/solstice`**: Clicking a link inside an internal HTML worksheet transmitted the internal audit URL to the external host.
3. **`WebRTC ICE srflx candidate: 198.51.100.25`**: A page script initiated `RTCPeerConnection` over UDP STUN, bypassing the TCP-only HTTP proxy and exposing the office WAN IP.
4. **Timezone & Locale**: `Asia/Kolkata` + `en-US,en;q=0.9` narrowed physical region despite the proxy.

## 3. Analysis & Alternative Explanations
- **Primary Finding**: Combined header mismatch + `Referer` + WebRTC `srflx` IP provided deterministic attribution back to the researcher's office network and audit project.
- **Alternative Explanation Evaluated**: Could the `198.51.100.25` log entry have come from a colleague's separate session? Refuted (`I`) by exact millisecond correlation with the mismatched `Windows Firefox / macOS ARM` Client Hint pair.

## 4. Confidence, Limitations & Lessons Learned
- **Confidence**: High (reproducible protocol mechanics).
- **Limitations**: Synthetic reconstruction; real server logs may vary depending on CDN `Accept-CH` opt-in headers and browser mDNS masking.
- **Lessons Learned**:
  1. Never spoof `User-Agent` piecemeal on a standard browser—use Tor Browser or an unmodified uniform compartment.
  2. Never click target links directly from internal wikis/spreadsheets (`Referer` leakage).
  3. Always verify WebRTC and DNS behavior locally (`osint-exposure-server`, `osint-dnslog`) before visiting live targets.

## 5. References
1. Chrome DevTools Network & Client Hints (<https://developer.chrome.com/docs/devtools/>, accessed 2026-12-16).
2. Tor Browser Design & Fingerprinting (<https://tb-manual.torproject.org/>, accessed 2026-12-16).
