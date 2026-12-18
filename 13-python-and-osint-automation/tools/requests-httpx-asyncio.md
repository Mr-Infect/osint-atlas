# Tool Guide: requests, HTTPX & asyncio

- **License**: `Apache-2.0 / BSD-3` | **Official Documentation**: https://requests.readthedocs.io/
- **Last Verified**: `2026-12-18`

## Role & Architecture
Synchronous (`requests` in `.venv`) and bounded asynchronous collection (`asyncio.Semaphore` + timeouts + allowlists).

## Execution & Limitations
Mandatory labs run purely within `.venv` defaults (`Local processing`); heavy optional packages remain strictly non-blocking on 4–8 GB RAM laptops.
