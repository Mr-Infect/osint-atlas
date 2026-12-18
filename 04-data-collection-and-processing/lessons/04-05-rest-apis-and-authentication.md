# Lesson 04-05: REST APIs and Authentication

- **Lesson ID**: `04-05`
- **Estimated Study Duration**: 115 minutes
- **Prerequisites**: [`04-04`](04-04-json-xml-csv-and-data-formats.md)

## 1. Why Approved APIs Beat Fragile HTML Scraping

Whenever an organization, open-data portal, or registry exposes a **REST (Representational State Transfer) API**, collecting via that API provides explicit contracts: clean JSON schemas, documented query parameters, stable versioned endpoints (`/api/v1/...`), machine-readable error payloads, and transparent rate-limit headers.

## 2. Internal Working Principles & Architecture

- **Endpoints & Resources**: Nouns representing collections (`/v1/entities`) or items (`/v1/entities/REG-101`).
- **Query Parameters vs. Request Bodies**: `GET` queries filter/paginate via URL parameters (`?status=active&limit=50`); `POST` search endpoints pass JSON filter payloads in the request body with `Content-Type: application/json`.
- **Authentication Patterns**:
  1. **API Key Header** (`X-API-Key: ...` or `hibp-api-key`): Prefer headers over URL query strings (`?api_key=...`) because query strings leak into proxy/server logs and browser history!
  2. **Bearer Token (`Authorization: Bearer <token>`)**: Standard OAuth 2.0 / JWT access token header.
  3. **OAuth 2.0 Flows**: Client Credentials (server-to-server automated pipelines) or Authorization Code + PKCE (delegated user access) issuing short-lived access tokens + refresh tokens.
- **API Versioning & Schema Drift**: Endpoints evolve (`/v1` → `/v2`). Defensive collectors validate expected keys (`"id" in item`, `.get("status")`) and log schema warnings rather than crashing silently mid-batch.

### Secure Secrets Management
**Never hardcode API keys or tokens inside Python scripts or Git commits.** Load secrets from environment variables (`os.environ["API_TOKEN"]`) or `.env` files listed in `.gitignore`, and keep `.env.example` strictly populated with placeholders.

## 3. Practical Commands (`Local processing` | `Read-only`)

Test Bearer authentication and schema validation cleanly against `LAB-04-03`'s local simulated public-records API (`127.0.0.1`):

```bash
# Label: Local processing | Read-only (loopback API server)
curl -sS -H "Authorization: Bearer syn-demo-token" -H "Accept: application/json" --max-time 5 http://127.0.0.1:8782/api/v1/records?limit=5 | jq .
```

## 4. Common Mistakes, Ethical Boundaries & Knowledge Check

- **Mistake 1**: Passing API secrets in URL query parameters (`?token=...`) where they get logged in plaintext by proxies and shell histories.
- **Mistake 2**: Treating missing keys (`KeyError`) on optional API fields as fatal without defensive `.get()` defaults and schema logging.
- **Ethics**: Honor API terms of service, attribution requirements, and rate quotas (`ETHICS.md`).
- **GOSI Alignment**: `GOSI-OBJ-03`.
- **Questions**:
  1. Why should API keys be transmitted in HTTP headers rather than URL query parameters?
  2. Why must `.env` never be committed to Git even if removed in a later commit?
- **References**:
  1. Python `requests` Quickstart & Auth (<https://requests.readthedocs.io/>, accessed 2026-12-17).
  2. HTTPX Client Docs (<https://www.python-httpx.org/>, accessed 2026-12-17).

**Next Lesson**: [`04-06`: Pagination, Rate Limits, and Retries](04-06-pagination-rate-limits-and-retries.md)
