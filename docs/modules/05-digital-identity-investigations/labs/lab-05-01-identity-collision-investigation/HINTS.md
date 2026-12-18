# Hints — LAB-05-01

- Focus on `canonicalize_email()` stripping `+tag` suffixes: `morgan.ellis+audit@northwind-civic.example` normalizes to `morgan.ellis@northwind-civic.example`.
- Look at `birth_year` and `org_domain`: `P-03` lives in Bristol with `birth_year: 1974` and `@bristol-radio.example`, whereas `P-01` has `birth_year: 1989` at `@northwind-civic.example`.
