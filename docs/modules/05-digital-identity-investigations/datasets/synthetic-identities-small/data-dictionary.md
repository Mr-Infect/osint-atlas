# Synthetic Identity Dataset Data Dictionary

- **Preset / Seed**: `small` (`100` rows), seed `20260501`
- **Provenance**: 100% deterministically generated (`osint-id-gen`), CC BY-SA 4.0.
- **Safety Guarantees**: Fictional names, RFC 2606 `*.example`/`example.org` domains, non-dialable ranges (`+155501xxxx`, `+447700900xxx`).

| Column | Type | Description |
|---|---|---|
| `record_id` | string | Unique synthetic observation key (`REC-000001`) |
| `true_entity_id` | string | Ground-truth cluster ID (strip before blind linking) |
| `source_platform` | string | Simulated platform provenance (`vendor_registry`, etc.) |
| `full_name` | string | Name string with realistic delimiter swaps or minor typos |
| `username` | string | Platform handle with deliberate collision fixtures |
| `email` | string | Reserved-domain email, `+audit` sub-address, or blank |
| `phone_e164` | string | Fictional E.164 value (sometimes omitted across sources) |
| `organization` | string | Associated synthetic organization name |
| `org_domain` | string | Synthetic `.example` domain |
| `city` | string | City attribute (may drift across observations) |
| `role` | string | Functional job role |
| `birth_year` | integer | Birth year used for chronological conflict vetoes |
| `created_utc` | string | ISO 8601 UTC account creation timestamp |
| `collision_tag` | string | Marks deliberate multi-entity collision test cases |
