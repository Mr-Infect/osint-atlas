# Tool Guide: Docker

- **Tool Name**: Docker Engine
- **Purpose**: Lightweight Linux container runtime enabling reproducible, memory-bounded, network-isolated (`--network=none`) OSINT tooling execution on 4–8 GB RAM hardware.
- **Official Documentation**: <https://docs.docker.com/engine/reference/run/>
- **License**: Apache 2.0 (Moby / Docker CLI & Engine open-source components)
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux (native), Windows (WSL2 backend), macOS (Docker Desktop / Colima VM)
- **Architecture & Internal Working Principles**: Uses Linux kernel namespaces (`pid`, `net`, `mnt`, `ipc`, `user`) and `cgroups` to isolate processes from host directories and network interfaces without booting a full second kernel.
- **Hardened Practical Command (`Local processing` | `Environment modification`)**:
  ```bash
  docker run --rm --network=none --read-only --cap-drop=ALL \
    --security-opt=no-new-privileges --memory=512m \
    -v "$PWD/evidence:/evidence:ro" python:3.12-slim \
    python3 -m hashlib
  ```
- **Important Parameters**:
  - `--rm`: Automatically destroys container filesystem on exit (no lingering temp state).
  - `--network=none`: Blocks all outbound DNS/HTTP/SMB canary callbacks.
  - `:ro`: Read-only bind mount protecting raw evidence.
  - `--memory=512m`: Prevents OOM freezes on 4 GB RAM laptops.
- **Limitations & When NOT to Use**: On native Linux, containers **share the host kernel**—meaning a container is weaker than a Type-2 VM against kernel exploits or browser renderer zero-days. Never run untrusted containers with `--privileged` or `-v /var/run/docker.sock`.
- **Free Alternatives**: Podman (rootless daemonless containers), VirtualBox/KVM VMs.
- **Associated Labs**: `LAB-02-01`, `LAB-02-05` (`GOSI-OBJ-02`).
- **Last Verified Date**: `2026-12-16`
