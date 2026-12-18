# Lesson 02-05: Cookies, Browser Storage, and Tracking

- **Lesson ID**: `02-05`
- **Estimated Study Duration**: 110 minutes
- **Prerequisites**: [`02-04`](02-04-browser-architecture-and-fingerprinting.md)

## 1. What Browser State Mechanisms Are and Why They Exist

HTTP is stateless by design: each request stands alone unless the client and server exchange state tokens. **Cookies** and client-side **Web Storage** exist to maintain login sessions, shopping carts, and preferences across page loads—yet those exact same mechanisms power cross-site tracking and session-linkage across unrelated OSINT targets.

## 2. Internal Working Principles

### First-Party vs. Third-Party Cookies
When you visit `https://news.example`, any cookie set by `news.example` is a **first-party cookie**. If that page embeds a script or 1×1 tracking image from `analytics.tracker.example`, the browser sends and stores cookies belonging to `tracker.example`—a **third-party cookie**. Later, when you visit an unrelated forum `forum.example` that also embeds `tracker.example`, the same third-party cookie ID is transmitted, linking both visits to one browser session.

Key security and privacy attributes on `Set-Cookie`:
- `Domain=` & `Path=`: Scope where the browser returns the cookie.
- `Expires=` / `Max-Age=`: Persistent (disk-backed) vs. session (cleared when browser exits—unless session restore keeps it alive!).
- `HttpOnly`: Blocks JavaScript (`document.cookie`) from reading the cookie.
- `Secure`: Restricts transmission to HTTPS.
- `SameSite=Strict | Lax | None`: Controls whether cookies attach to cross-site requests.

### Beyond Cookies: Web Storage, IndexedDB, Cache & ETags
Clearing "cookies" alone often leaves tracking identifiers intact inside:
1. **`localStorage` & `sessionStorage`**: Key-value strings (typically 5–10 MB per origin) accessible via JavaScript. `localStorage` persists across browser restarts indefinitely.
2. **`IndexedDB` & `CacheStorage` (Service Workers)**: Structured client-side databases and offline asset caches that survive naive cookie sweeps.
3. **HTTP `ETag` & `If-None-Match` Cache Tracking**: A server sends an `ETag: "uid-98421"` header on a benign CSS/image asset. Even in private mode if disk/memory cache is shared within a session, the browser echoes `If-None-Match: "uid-98421"` on subsequent requests.

### Modern Defense: Total Cookie Protection & Storage Partitioning
Modern Firefox (**Total Cookie Protection / dFPI**) and Chromium **Storage Partitioning** key cookies and `localStorage` by a tuple `(top-level site, embedded third-party origin)`. Thus `tracker.example` embedded on `news.example` gets an isolated "cookie jar" completely separate from `tracker.example` embedded on `forum.example`.

```mermaid
flowchart LR
    T1["Top-Level: news.example"] --> J1["Partitioned Jar: (news.example, tracker.example) -> ID=AAA"]
    T2["Top-Level: forum.example"] --> J2["Partitioned Jar: (forum.example, tracker.example) -> ID=BBB"]
    J1 -.->|"No Cross-Site Correlation"| J2
```
*Caption: Storage Partitioning Isolating Third-Party Trackers per Top-Level Origin (original diagram).*

## 3. Manual Inspection Methodology (DevTools)

1. Open **Firefox DevTools (`F12` → Storage)** or **Chromium DevTools (`F12` → Application)**.
2. Inspect **Cookies**, **Local Storage**, **Session Storage**, and **IndexedDB** *before* and *after* interacting with a page.
3. Switch to the **Network** tab, enable **Persist Logs**, and filter by `has-response-header:Set-Cookie` or inspect `Cookie:` / `If-None-Match:` request headers.
4. Check for **CNAME Cloaking**: some sites configure a subdomain like `metrics.target.example` as a DNS `CNAME` pointing to a third-party tracker, disguising third-party cookies as first-party cookies.

## 4. Common Mistakes, Limitations & Troubleshooting

- **Mistake 1: Using a single "Incognito / Private Window" tab for multiple unrelated targets.** All tabs inside one Private Browsing session share the **same ephemeral cookie jar and cache** until *every* private window is closed! Use separate **Firefox Multi-Account Containers** or completely separate ephemeral profiles per case.
- **Mistake 2: Assuming "Clear Cookies" wipes `localStorage` or Service Workers.** Always clear *Site Data / Cache / Offline Storage* together or destroy the container/profile cleanly.

## 5. Ethical & Legal Boundaries

Inspect cookies and storage on your own browser sessions and local lab fixtures (`127.0.0.1`). Do not extract session tokens from third-party devices or hijack accounts (`ETHICS.md`).

## 6. Practical Laboratory & Knowledge Checks

Complete [`LAB-02-03`: Cookies and Tracking Analysis](../labs/lab-02-03-cookies-and-tracking-analysis/README.md) using the local synthetic tracking demonstration server.

**Knowledge Check**:
1. Why does opening two unrelated targets in two tabs of the *same* Incognito session still permit state correlation?
2. How does storage partitioning defeat traditional third-party tracking cookies?
3. What is CNAME cloaking, and why do first-party cookie rules struggle against it?

## 7. Certification Alignment & References

- **GOSI Alignment**: `GOSI-OBJ-02`, `SEC497-S1-01`.
- **References**:
  1. Firefox DevTools — Storage Inspector (<https://firefox-source-docs.mozilla.org/devtools-user/storage_inspector/index.html>, accessed 2026-12-16).
  2. Chrome DevTools — Application Panel (<https://developer.chrome.com/docs/devtools/storage/cookies/>, accessed 2026-12-16).

**Next Lesson**: [`02-06`: DNS, IP, and WebRTC Exposure](02-06-dns-ip-and-webrtc-exposure.md)
