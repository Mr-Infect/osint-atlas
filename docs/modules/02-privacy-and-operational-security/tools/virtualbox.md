# Tool Guide: VirtualBox

- **Tool Name**: Oracle VirtualBox
- **Purpose**: Free Type-2 desktop hypervisor providing full guest-kernel isolation, clean-state snapshots, and configurable virtual networking for OSINT investigation VMs.
- **Official Documentation**: <https://www.virtualbox.org/wiki/Documentation>
- **License**: GNU GPL v3 (core open-source base; Extension Pack carries PUEL commercial restrictions—not required for OSINT-ATLAS!)
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, Windows, macOS (Intel; experimental/limited on Apple Silicon—use UTM on Apple Silicon!)
- **Architecture & Internal Working Principles**: Runs guest OS inside hardware-assisted virtualization (`VT-x` / `AMD-V`) with virtualized NICs (`NAT`, `NAT Network`, `Host-Only`, `Internal Network`) and copy-on-write disk snapshots.
- **Installation (`Environment modification`)**: `sudo apt install -y virtualbox` or install from <https://www.virtualbox.org/>.
- **Critical OSINT Hardening Checklist**:
  1. **Shared Clipboard**: `Disabled` (prevents host/guest data cross-bleed).
  2. **Drag and Drop**: `Disabled`.
  3. **Shared Folders**: Disabled during untrusted document analysis; transfer sanitized exports via isolated local staging only.
  4. **Snapshots**: Take `"00-clean-baseline"` right after updating tools; revert after high-risk sessions.
- **Limitations & When NOT to Use**: Heavy on 4 GB RAM laptops (2 GB minimum guest allocation leaves barely 2 GB for host). Not suitable for Apple Silicon macOS—use **UTM** with `arm64` Linux instead. Do not confuse VirtualBox NAT networking with anonymity; NAT still exits through your host IP unless routed through a VPN/Tor gateway VM.
- **Free Alternatives**: UTM / QEMU (`arm64`/x86_64), KVM/virt-manager (native Linux), Docker (`--network=none` for static CLI triage).
- **Associated Labs**: `LAB-02-01`, `LAB-02-05` (`GOSI-OBJ-02`).
- **Last Verified Date**: `2026-12-16`
