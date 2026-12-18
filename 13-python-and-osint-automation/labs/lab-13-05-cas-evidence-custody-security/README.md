# LAB-13-05: Content-Addressed Evidence Store, Safe Tar & Traversal Guards

- **Alignment**: `GOSI-OBJ-03` | Lessons: `13-08`, `13-13`
- **Prerequisites**: `.venv` editable install (`osint-atlas`).

Ingest blobs into read-only SHA-256 `ContentAddressedEvidenceStore`, test duplicate collapse, verify integrity, and block `../` path traversal safely.
