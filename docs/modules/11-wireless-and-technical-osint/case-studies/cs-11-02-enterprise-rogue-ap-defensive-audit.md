# Case Study CS-11-02: Enterprise Defensive Wireless Inventory & Twin BSSID Triage

- **Background (Synthetic Authorized Audit)**: During a consented physical-facility audit of `synth_80211_capture.pcap` plus a `433.92 MHz` ISM sensor survey (`synth_ism_433mhz`), defenders evaluated unauthorized SSID broadcasts and unlogged facility telemetry transmitters.
- **Methodology & Findings**:
  1. `.venv/bin/osint-wifi` detected `Corp-Guest-Test` advertising simultaneously from corporate vendor AP MAC `00:11:22:33:44:55` (Channel 6) AND an unapproved locally administered interface `02:aa:bb:cc:dd:01` (Channel 11, flagged in `ssid_multi_bssid_collisions`).
  2. `.venv/bin/osint-fft` isolated an undocumented `-240 kHz` pulsed ISM telemetry burst (`52.76 dB SNR`) alongside the facility's calibrated `+125 kHz` beacon, triggering authorized facility physical sweep rather than external attribution guesses.
- **Defensive Remediation**: Locate and disconnect the unauthorized Channel 11 test router cleanly via internal switch-port CAM mapping, enroll legitimate APs in WIDS monitoring, and document ISM sensor inventory.
