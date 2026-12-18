# Tool Guide: Python `phonenumbers` (`libphonenumber`)

- **Official Repository / Docs:** https://github.com/daviddrysdale/python-phonenumbers
- **License:** Apache License 2.0 (port of Google's `libphonenumber`)
- **Maintenance Status:** Actively maintained with regular ITU numbering-plan updates (Last verified: `2026-12-17`)
- **Associated Module & Labs:** Module 05 (`05-05`), `LAB-05-01`

## 1. Purpose & Architecture
`phonenumbers` validates, parses, and formats international phone numbers against embedded offline **ITU-T E.164 national numbering metadata** (`country_code`, `national_number`, `number_type` such as `MOBILE`/`FIXED_LINE`/`VOIP`, optional offline geocoder/carrier tables). Every lookup runs **100% locally** (`Local processing`) with zero external carrier queries.

## 2. Standard API Usage & E.164 Normalization
```python
# Command Type: Local processing (documented Python API pattern; zero external traffic)
# import phonenumbers
# from phonenumbers import carrier, geocoder
# num = phonenumbers.parse("(555) 014-8821", "US")
# phonenumbers.is_possible_number(num)          # Fast digit-length range check -> True
# phonenumbers.is_valid_number(num)             # Note: fictional 555-01xx intentionally fails real valid-subscriber checks!
# phonenumbers.format_number(num, phonenumbers.PhoneNumberFormat.E164)  # "+15550148821"
```

## 3. Crucial Analytical Limitations & When NOT to Use
1. **Stale Portability Metadata**: `carrier.name_for_number()` returns the *original block assignee* (e.g., an MNO from 2008), **not** live MNP/LNP ownership after a user switches carriers or ports to VoIP.
2. **Geographic Inference Distortion**: `geocoder.description_for_number()` reflects area-code geography, NOT live device location.
3. **Fictional Drama Range Note**: Real validator `is_valid_number()` returns `False` for reserved synthetic numbers like `+1-555-01xx` and `+44-7700-900xxx`—which is a helpful indicator when screening synthetic test records or fake form submissions!
4. **When NOT to use**: Never mistake `is_valid_number() == True` for active subscriber assignment (`"line is currently in service"`).
