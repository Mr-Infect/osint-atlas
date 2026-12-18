# Module 11 Synthetic Wireless & RF Datasets — Data Dictionary

- **License**: CC BY-SA 4.0 (Docs), MIT (`osint-rf-gen`).
- **Safety**: 100% synthetic mathematically generated waveforms and offline `DLT_IEEE802_11` frames using zero real hardware MACs or captured ambient private traffic.

## Artifacts
1. `synth_ism_433mhz.sigmf-data` & `synth_ism_433mhz.sigmf-meta`:
   - `2048` complex float32 (`cf32_le`) IQ samples at `Fs = 1.024 MS/s`, `Fc = 433.92 MHz`.
   - Plants a continuous `+125 kHz` calibration tone and a half-capture pulsed `-240 kHz` burst over `-54.7 dBFS` AWGN noise, protected by SHA-512 sidecar digest.
2. `synth_80211_capture.pcap`:
   - Standard libpcap (`linktype 105`) synthetic capture of 2 Beacons (`Corp-Guest-Test` globally unique vs locally administered collision) and 3 Probe Requests demonstrating `U/L=1` privacy MAC randomization.
