# LAB-08-05 Expected Results

`leaf_portal.pem` passes CA verification (`ca_verify_ok: true`, `SANs: [portal.org.example, staging-api.org.example]`), while `leaf_multitenant_cdn.pem` emits a multi-tenant SAN warning (`6` domains).
