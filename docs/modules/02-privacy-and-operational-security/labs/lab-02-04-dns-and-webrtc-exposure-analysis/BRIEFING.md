# LAB-02-04 Briefing

An investigator configured a browser HTTP proxy (`127.0.0.1:8080`) on their workstation before visiting `research-target.example`, yet the target's telemetry alerted anyway. Inspect the sanitized DNS resolver log and captured browser WebRTC ICE candidate list in `fixtures/` to identify exactly how the investigator leaked both their ISP/corporate DNS resolver and their public IP.
