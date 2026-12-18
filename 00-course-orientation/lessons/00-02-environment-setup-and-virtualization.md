# Lesson 00-02: Research Environment Setup, Virtualization, and Low-RAM Profiles

- **Lesson ID**: `00-02`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`00-01`](00-01-what-osint-is-and-is-not.md)

## 1. Measurable Learning Objectives
By the end of this lesson, you will be able to:
1. Explain why investigative workloads must be compartmentalized away from personal host systems.
2. Provision a working OSINT-ATLAS environment on **Ubuntu**, **Kali Linux**, **Windows with WSL2**, **macOS on Apple Silicon**, or **Docker**.
3. Configure low-resource profiles capable of running smoothly on laptops with **4–8 GB RAM**.

## 2. Introduction
Conducting OSINT on your daily personal laptop without isolation creates two severe risks: **operational attribution** (your personal browser cookies, accounts, and IP leaks contaminate targets or logs) and **host compromise** (opening a malicious PDF, tracking pixel, or spoofed site compromises your personal data). You do not need an expensive workstation to isolate your work—thoughtful virtualization, containers, and dedicated browser profiles run well even on modest hardware.

## 3. Fundamental Concepts (Progressive Levels 1–4)

### Level 1: Beginner Understanding
Imagine keeping a separate clean desk strictly for lab experiments so chemical spills never touch your kitchen table. Virtual machines (VMs) and containers create a separate software "desk" inside your computer. If something crashes or a file is suspicious, you can delete or reset the isolated environment in seconds.

### Level 2: Technical Understanding
Isolation exists on a spectrum of **resource overhead vs. kernel boundary**:
- **Dedicated Browser Profile**: Isolates cookies, extensions, and localStorage inside one host OS (lowest RAM: ~300–600 MB, weakest OS boundary).
- **Containers (Docker / Podman)**: Uses Linux kernel namespaces and cgroups to isolate filesystems, processes, and packages without booting a second OS kernel (~100–400 MB RAM overhead on Linux).
- **WSL2 (Windows Subsystem for Linux 2)**: Runs a Microsoft-managed lightweight Linux kernel VM on Windows 10/11 (~500 MB–1.5 GB RAM configurable via `.wslconfig`).
- **Type-2 Hypervisor VMs (VirtualBox, UTM/QEMU, VMware)**: Emulates full virtual hardware and boots a separate guest OS kernel (strongest desktop isolation, typically requires 2–4 GB guest RAM).

### Level 3: Professional Application
Professional investigators use **role-based compartmentalization**:
- **Host OS**: Personal daily work only; never opens unverified target links.
- **Investigation VM / Container**: Python CLI tools, Obsidian/Markdown notes, local dataset processing.
- **Disposable Browser / Tor Session**: Separate network identity and ephemeral state for web inspection.

### Level 4: Advanced Analysis and Engineering
On Apple Silicon (`arm64`) or 4–8 GB x86_64 laptops, running multiple heavy x86_64 VMs via emulation causes severe swap thrashing. Engineering a lightweight workflow combines **native `arm64` Linux containers** (or native Linux CLI + `.venv`) with **ephemeral single-purpose containers** for risky document conversion or scraping, keeping peak RAM under 2 GB.

## 4. Technical Architecture Diagram

```mermaid
flowchart LR
    HOST["Host OS (Personal Files & Credentials Kept Separate)"] -->|"Type-2 VM (8+ GB RAM)"| VM["Ubuntu / Kali Guest VM (Full Kernel Isolation)"]
    HOST -->|"WSL2 / Native Linux (4-8 GB RAM)"| CLI["OSINT-ATLAS .venv + Git Workspace"]
    HOST -->|"Container Engine (Low Overhead)"| DOCK["Ephemeral Docker Container (--network=none for untrusted files)"]
    VM --> NET["Dedicated Research Browser / Tor / VPN"]
    CLI --> NET
```
*Caption: Tiered Compartmentalization Architectures Matched to Hardware RAM (original diagram).*

## 5. Platform-Specific Installation Guides

### A. Ubuntu (22.04 LTS / 24.04 LTS — Recommended for 4–8 GB RAM)
```bash
# Command type: Environment modification
# Updates package index and installs core OSINT-ATLAS prerequisites
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip curl jq exiftool
```
Then clone or open the repository and create the isolated virtual environment:
```bash
# Command type: Environment modification
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev,docs]"
```

### B. Kali Linux (Native or VM)
Kali ships with many network tools preinstalled, but **do not** install OSINT-ATLAS dependencies globally with `pip install` (PEP 668 protects Kali's system Python). Always use `.venv`:
```bash
# Command type: Environment modification
sudo apt update && sudo apt install -y git python3-venv jq libimage-exiftool-perl
python3 -m venv .venv
.venv/bin/pip install -e ".[dev,docs]"
```
*Tip for 4–8 GB hosts running Kali in VirtualBox*: Allocate **2048–3072 MB RAM**, 2 vCPUs, and use XFCE (Kali default) or headless CLI mode rather than GNOME/KDE.

### C. Windows 10/11 with WSL2 (Ubuntu)
1. Open PowerShell as Administrator (`Environment modification`):
   ```powershell
   wsl --install -d Ubuntu-24.04
   ```
2. On 4–8 GB RAM Windows laptops, cap WSL2 memory so Windows does not freeze. Create `%UserProfile%\.wslconfig`:
   ```ini
   [wsl2]
   memory=2GB
   processors=2
   swap=2GB
   ```
3. Restart WSL (`wsl --shutdown`), open the Ubuntu WSL2 terminal, and run the Ubuntu `.venv` setup steps above.

### D. macOS on Apple Silicon (M1 / M2 / M3 / M4 `arm64`)
1. Install Xcode Command Line Tools and Homebrew if not present (`Environment modification`):
   ```bash
   xcode-select --install
   brew install python@3.12 git jq exiftool
   ```
2. For full Linux VM isolation on Apple Silicon without x86 emulation slowdowns, use **UTM** (<https://mac.getutm.app/>) with an **Ubuntu Server/Desktop `arm64` ISO** (native virtualization speed, 2–3 GB RAM allocated).
3. Inside macOS or the `arm64` Linux VM, create `.venv`:
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -e ".[dev,docs]"
   ```

### E. Docker (Cross-Platform Lightweight Isolation)
```dockerfile
# Example minimal offline-capable container profile (see lab-environments/)
FROM python:3.12-slim
RUN useradd -m analyst && apt-get update && apt-get install -y --no-install-recommends git jq curl && rm -rf /var/lib/apt/lists/*
USER analyst
WORKDIR /workspace
```
Run with zero network access when inspecting untrusted local files (`Environment modification`):
```bash
docker run --rm -it --network=none --memory=1g --cpus=1 -v "$PWD:/workspace" python:3.12-slim bash
```
- `--network=none`: Prevents any accidental outbound DNS/HTTP callback from an analyzed file.
- `--memory=1g`: Guarantees predictable memory footprint on 4 GB laptops.

## 6. Low-Resource Hardware Profiles (4–8 GB RAM)

| Host RAM | Recommended Setup | Avoid | Expected Free Headroom |
|---|---|---|---|
| **4 GB RAM** | Native lightweight Linux (Xubuntu/Debian XFCE) OR Windows/macOS host + **Docker (`--memory=1g`)** + `.venv` CLI | Full GUI Kali VM + Chrome + Burp/Gephi simultaneously | ~1.5–2.0 GB |
| **8 GB RAM** | **WSL2 (`memory=2GB`)** or **VirtualBox/UTM VM (`2.5–3 GB` RAM)** + headless/lightweight desktop | Running 2+ simultaneous VMs or heavy local LLMs (>4B params) | ~3.0–4.0 GB |

Low-RAM optimization rules:
1. Prefer CLI tools (`curl`, `jq`, `ripgrep`, `osint-meta`, `osint-hash`) over Electron apps when triaging large files.
2. Process large CSVs via **streaming Python** or **DuckDB** rather than loading entire sheets into GUI spreadsheets.
3. Close idle browser tabs; use single-purpose Firefox profiles (`firefox -P osint-research --no-remote`).

## 7. Realistic Example
An analyst on a 6-year-old 4 GB RAM laptop needs to inspect 200 suspicious PDF/image attachments collected during a training scenario. Instead of launching a 4 GB desktop VM (which freezes the host), they launch a `512 MB` `--network=none` Docker container, run `osint-meta -r /workspace/fixtures --json`, and inspect the output safely with `jq`—completing the triage in under 3 seconds with zero network callbacks.

## 8. Commands, Step-by-Step Verification & Expected Output
Check your active Python, virtual environment, and resource availability (`Read-only`, `Local processing`):
```bash
# Command type: Local processing | Read-only
.venv/bin/python --version
.venv/bin/pytest --version
```
Expected output:
```text
Python 3.13.7
pytest 9.2.0
```
*(Version numbers reflect your installed `.venv`.)*

Check available memory on Linux/WSL2 (`Read-only`):
```bash
# Command type: Local processing | Read-only
free -h
```

## 9. Common Mistakes & Troubleshooting
- **Installing packages via `sudo pip install`**: Breaks system package managers (`apt`) and triggers `externally-managed-environment` errors. Fix: Always create and activate `.venv`.
- **Running x86_64 VMs on Apple Silicon**: Causes 5–10× CPU slowdown under QEMU emulation. Fix: Always select `arm64`/`aarch64` Linux images on Apple Silicon.
- **Leaving `--network=bridge` on malware/document triage containers**: Allows tracking pixels or macros to beacon out. Fix: Use `--network=none` for static inspection.

## 10. Tool Limitations & Alternative Approaches
Containers share the host kernel; they protect against accidental package pollution and basic file access, not kernel zero-days. For high-risk active browsing of untrusted dark web or exploit-laden sites, use a full VM (or dedicated live OS like Tails) when hardware permits.

## 11. Legal and Ethical Considerations
A virtual machine or VPN provides technical isolation, **not** legal immunity. Never use an isolated workspace to probe unauthorized networks.

## 12. Practical Laboratory
Complete [`lab-00-01`](../labs/lab-00-01-research-workspace-and-hash-verification/README.md) to verify your environment and SHA-256 workflow.

## 13. Knowledge-Check Questions
1. Why does `.wslconfig` matter on a 4–8 GB RAM Windows machine?
2. What threat does `--network=none` mitigate when running `osint-meta` inside a container?
3. Why is a Type-2 VM stronger isolation than a standard Docker container?

## 14. Examination-Relevant Concepts (GOSI)
- `GOSI-OBJ-02`: Research environment compartmentalization, minimizing exposure, and safe handling of potentially untrusted artifacts.

## 15. Key Takeaways
- Compartmentalization separates personal identity from investigative telemetry.
- Even 4 GB RAM systems can run professional OSINT workflows using `.venv` and `--network=none` containers.
- Never pollute system Python; always isolate dependencies per project.

## 16. References
1. **Python `venv` — Creation of virtual environments** — Python Software Foundation. URL: <https://docs.python.org/3/library/venv.html> (Accessed: 2026-12-16). Topic: Isolated Python environments. License: PSF License.
2. **WSL Advanced Settings Configuration (`.wslconfig`)** — Microsoft Learn. URL: <https://learn.microsoft.com/en-us/windows/wsl/wsl-config> (Accessed: 2026-12-16). Topic: Memory and CPU caps for WSL2. License: CC BY 4.0.
3. **Docker Run Reference (`--network`, `--memory`)** — Docker, Inc. URL: <https://docs.docker.com/engine/reference/run/> (Accessed: 2026-12-16). Topic: Container network and memory isolation. License: Apache 2.0.

## 17. Next Recommended Lesson
[`00-03`: Linux, Networking, Python, and Git Foundations for Investigators](00-03-linux-networking-python-and-git-foundations.md)
