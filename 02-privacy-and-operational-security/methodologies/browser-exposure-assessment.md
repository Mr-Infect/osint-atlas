# Methodology: Browser Exposure Assessment

1. Start `osint-exposure-server` strictly on `127.0.0.1` (`Local processing`).
2. Open DevTools (`F12` → Network & Storage/Application) before loading the loopback URL.
3. Inspect outbound headers (`User-Agent`, `Sec-CH-UA*`, `Accept-Language`, `Referer`, `Cookie`) and evaluate via `osint-headers`.
4. Inspect client-side APIs (`Timezone`, `Screen`, `Canvas`, `WebGL`, `localStorage`, `IndexedDB`).
5. Confirm storage partitioning / ephemeral teardown destroys identifiers on compartment closure.
