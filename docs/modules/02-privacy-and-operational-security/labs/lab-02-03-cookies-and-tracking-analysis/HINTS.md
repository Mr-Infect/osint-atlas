# LAB-02-03 Hints

- Notice `Set-Cookie` on `/tracker` includes `HttpOnly`, so `document.cookie` in JS cannot read `atlas_sid`, whereas `localStorage.getItem('atlas_synthetic_uid')` IS readable by JS!
- In `tracking-response.txt`, check which security attributes (`Secure`, `SameSite`, `HttpOnly`) are missing.
