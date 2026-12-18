# Lesson 02-10: Canary Tokens and Tracking Mechanisms

- **Lesson ID**: `02-10`
- **Estimated Study Duration**: 105 minutes
- **Prerequisites**: [`02-09`](02-09-safe-document-handling-and-metadata.md)

## 1. What Canary Tokens Are and Why They Matter in OSINT

A **canary token** (or web beacon / tracking pixel) is a unique, trackable external reference embedded inside a webpage, email, PDF, Office document, or folder shortcut so that opening, previewing, or even DNS-prefetching the artifact alerts the creator in real time. While defenders legitimately deploy canary tokens as **intrusion tripwires** inside decoy files, hostile targets or threat actors also embed tracking tokens in leaked-looking public documents, emails, or forum links to unmask curious investigators!

## 2. Internal Working Principles

Canary tokens exploit automatic network resolution performed by operating systems, email clients, and document viewers:

| Token Type | Mechanism | What Fires Even Before Full Rendering? | Telemetry Exposed |
|---|---|---|---|
| **HTTP Tracking Pixel** | 1×1 transparent `<img>` or CSS `background-image: url(...)` with unique query ID (`?tid=abc123`) | Email preview pane or browser HTML load | Client IP, `User-Agent`, `Accept-Language`, exact UTC timestamp |
| **DNS Canary Token** | Unique subdomain (`9f8a1b.canary.example`) referenced via hyperlink, DNS prefetch, or embedded resource | OS/browser DNS prefetch, link-preview bots (Slack/Teams), or recursive DNS lookup | Investigator's recursive DNS resolver IP (ISP/corporate DNS!), even behind an HTTP proxy if DNS leaks |
| **PDF `/URI` or `/GoToR` / `/SubmitForm`** | PDF action triggering an HTTP fetch on document open (`/OpenAction`) or link hover/click | Some desktop PDF viewers auto-resolve or warn on `/OpenAction` | IP, PDF viewer brand/version, OS |
| **DOCX External Relationship (`TargetMode="External"`)** | `word/_rels/settings.xml.rels` or `document.xml.rels` pointing to remote template/image (`https://...` or `file://\\server\share`) | Word/LibreOffice fetching remote template on open | IP, Office version, NTLM hash risk if SMB (`\\server`) is reachable! |

```mermaid
sequenceDiagram
    participant T as "Target / Adversary Server"
    participant F as "Downloaded PDF / DOCX / HTML"
    participant V as "Viewer on Networked Host"
    participant DNS as "Host DNS Resolver / Corporate Proxy"
    T->>F: Embeds unique token (id=7c9e2.track.example)
    F->>V: Investigator opens file without --network=none
    V->>DNS: Resolves 7c9e2.track.example (DNS Canary fires!)
    V->>T: Optional HTTP GET /pixel/7c9e2.png (IP + User-Agent logged)
    T-->>T: Real-time alert: Investigator IP + Timestamp + Viewer
```
*Caption: How Embedded Canary Tokens Unmask Networked Investigators (original diagram).*

## 3. Defensive Detection Methodology (Static Inspection First)

Never open unvetted collected files on a networked machine:
1. **Hash first** (`osint-hash`).
2. **Place inside `--network=none` container or offline REMnux VM**.
3. **Inspect raw structure before rendering**:
   - **HTML/Email**: Search for `<img>`, `<link rel="dns-prefetch">`, CSS `url(http...)`, and unique tracking query parameters (`utm_`, `uid=`, `token=`).
   - **PDF**: Search raw bytes for `/URI`, `/OpenAction`, `/AA` (Additional Actions), `/Launch`, `/JavaScript`, and `/SubmitForm`.
   - **DOCX/XLSX/PPTX**: Unzip (`unzip -l` or `osint-meta`) and inspect `*.rels` XML files for `TargetMode="External"` or `http://`, `https://`, `\\` UNC paths.
   - **DNS Logs**: Monitor local DNS logs with `osint-dnslog` for high-entropy random subdomains.

## 4. Practical Commands (`Local processing` | `Read-only`)

Inspect a PDF or unzipped DOCX relationship XML passively without opening a GUI viewer:

```bash
# Label: Local processing | Read-only
# Scan a raw PDF byte stream for suspicious action/URI keywords
grep -aEo '/(URI|OpenAction|AA|JavaScript|JS|Launch|SubmitForm)[^>\r\n]{0,120}' suspicious.pdf
```
```bash
# Label: Local processing | Read-only
# Inspect Office XML relationships inside a .docx archive without executing Office
unzip -p suspicious.docx 'word/_rels/*.rels' 2>/dev/null | grep -i 'TargetMode="External"'
```
**Output Interpretation**: Finding `TargetMode="External"` pointing to an unfamiliar domain or IP—or `/OpenAction` coupled with `/URI` inside a PDF—is a strong indicator of a tracking beacon or payload delivery mechanism.

## 5. Common Mistakes, Limitations & Troubleshooting

- **Mistake 1: Pasting a suspicious URL into Slack, Teams, Discord, or Telegram "to save it."** Those platforms' server-side **link-unfurl bots** immediately fetch the URL, firing HTTP canary tokens and revealing which organization's workspace pasted the link! Always **defang** URLs (`hxxps://canary[.]example/token`) before pasting into chat.
- **Mistake 2: Assuming blocking images in HTML blocks DNS tokens.** `<link rel="dns-prefetch">` or pre-connect hints can trigger DNS queries even when image rendering is disabled.
- **Limitation**: A legitimate corporate PDF often contains harmless `/URI` entries for normal clickable hyperlinks (e.g., `https://example.org/terms`). Context—such as random UUID subdomains, 1×1 hidden frames, or `/OpenAction` auto-triggers—distinguishes tracking tokens from normal citations.

## 6. Ethical & Legal Boundaries

Understanding canary tokens in OSINT-ATLAS is strictly **defensive**—to protect investigators from unvetted artifacts. Do not plant unauthorized tracking tokens in third-party systems or trick private individuals into opening trackers (`ETHICS.md`).

## 7. Knowledge Check & Certification Alignment

- **GOSI Alignment**: `GOSI-OBJ-02`, `SEC497-S1-03` (Canary Tokens).
- **Questions**:
  1. Why can a DNS canary token reveal your corporate network even if your browser routes HTTP traffic through a SOCKS proxy configured without hostname forwarding?
  2. Which XML attribute inside `.docx` `.rels` files reveals external template or image fetches?
  3. Why should investigators defang URLs before sharing them in chat channels?
- **References**:
  1. REMnux Document Analysis (<https://docs.remnux.org/>, accessed 2026-12-16; Static PDF & Office inspection).
  2. Thinkst CanaryTokens Open Documentation (<https://docs.canarytokens.org/>, accessed 2026-12-16; Defensive token mechanisms).

**Next Lesson**: [`02-11`: Encryption and Secure Evidence Storage](02-11-encryption-and-secure-evidence-storage.md)
