# LAB-04-03 Objectives

1. Confirm unauthenticated access fails cleanly (`401 Unauthorized`) without infinite retry loops.
2. Supply Bearer token safely via environment variable / parameter (`osint-collect`).
3. Traverse cursor pagination and recover from `429` + `Retry-After`.
