# Lesson 05-05: Telephone Numbering and Verification

**Lesson ID:** `05-05` | **Estimated Duration:** 75 minutes | **Prerequisites:** `05-02`, `05-04`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Parse and canonicalize international telephone numbers using the **ITU-T E.164** plan (`+[Country Code][National Significant Number]`).
2. Explain why **number portability**, **VoIP virtual allocation**, and **subscriber churn/recycling** limit carrier and geographic inference.
3. Identify safe, non-dialable fictional test ranges (`+1-555-0100..0199`, `+44-7700-900xxx`) to keep exercises free of real personal data.
4. Distinguish legitimate organizational business-line verification from prohibited private caller-ID harvesting or intrusive probing.

---

## 1. ITU-T E.164 Architecture & Parsing Fundamentals
International telephone numbers follow **ITU-T Recommendation E.164**:
```
  + 1    415   5550142
  | |    \__/  \_____/
  | CC   NDC   Subscriber Number  (Max 15 digits total, excluding '+')
```
- **Country Calling Code (`CC`)**: 1 to 3 digits (`1` = NANP North America, `44` = UK, `49` = Germany, `81` = Japan). Beware shared country codes (`+1` spans 20+ countries/territories across the US, Canada, and Caribbean!).
- **National Destination Code (`NDC`) / Area Code**: Historically tied to physical switch locations for landlines, now decoupled from physical geography by mobile roaming and VoIP!
- **Canonical Storage Rule**: Never store or compare phone numbers as raw formatted strings like `(555) 014-2201` or `00 1 555-014-2201`. Always normalize to strict E.164 (`+15550142201`) plus preserve the raw source string and country hint.

### Safe Reserved Synthetic Number Ranges (OSINT-ATLAS Standard)
Never invent arbitrary "random" 10-digit numbers in lessons or datasets—an invented number may belong to an unsuspecting real citizen! Always use officially reserved fiction ranges:
- **North America (NANP)**: `+1-555-0100` through `+1-555-0199` (e.g., `+15550148392`). Note: `555-01xx` is specifically reserved for fictional/drama use (`555-1212` and other `555` blocks are NOT all reserved!).
- **United Kingdom (Ofcom)**: Mobile drama range `+44 7700 900000`–`900999`; geographic London drama range `+44 20 7946 0000`–`0999`.

---

## 2. Analytical Limitations of Telephone OSINT

1. **Local Number Portability (LNP) & Mobile Number Portability (MNP)**: Since regulatory portability mandates took effect globally, a subscriber can keep the exact same number while moving between Legacy Landline -> Mobile Carrier -> Cloud VoIP provider. Static numbering prefixes (`libphonenumber` metadata) reflect **original block assignment**, not necessarily current carrier!
2. **Geographic Decoupling**: VoIP and remote work mean an organization headquartered in Zurich or London can hold `+1-212` New York DID numbers routed to cloud support queues globally.
3. **Number Recycling After Churn**: Mobile operators reclaim unpaid/closed numbers and reassign them to brand-new customers within months. Matching a 2021 public directory phone number to a 2026 caller creates textbook false attribution.
4. **CLI Spoofing (Caller ID Spoofing)**: Traditional SS7/SIP caller display can still be spoofed in regions lacking strict `STIR/SHAKEN` cryptographic attestation. A missed call showing an organization's official main switchboard number is *not* proof the organization placed the call.

---

## 3. Practical Verification Workflow (`phonenumbers` vs Offline Regex)
In authorized corporate verification (checking whether an advertised support line belongs to a verified merchant or matches published country format):
1. **Format & Structural Validation**: Verify E.164 length ($\le 15$ digits) and valid numbering-plan rules locally using `phonenumbers` (Apache 2.0 port of Google's `libphonenumber`). Notice `phonenumbers` runs **100% offline** with zero network packets emitted!
2. **Cross-Reference Official Registries**: Search only *public corporate/government sources* (official `.example/contact`, business registries, public SEC/Companies House filings) rather than sketchy people-search aggregator sites with opaque data provenance.
3. **Avoid Invasive HLR/CNAM or Direct Ringing**: Never send silent pings, fake SMS verification prompts, or unauthorized SS7/HLR carrier queries.

```bash
# Command Type: Local processing (zero network queries)
# Canonicalize messy international/local synthetic numbers and detect format errors
.venv/bin/python -c '
import re
def canonical_e164_demo(raw: str, default_cc: str = "1") -> str:
    cleaned = re.sub(r"[^\d+]", "", raw.strip())
    if cleaned.startswith("00"):
        cleaned = "+" + cleaned[2:]
    if not cleaned.startswith("+"):
        cleaned = f"+{default_cc}{cleaned}"
    digits = cleaned[1:]
    if not (7 <= len(digits) <= 15):
        raise ValueError(f"Invalid E.164 length: {raw!r}")
    return cleaned

for sample in ["(555) 014-8821", "0044 7700 900123", "+1-555-019-9999"]:
    print(f"{sample:20} -> {canonical_e164_demo(sample)}")
'
```

- **What it does**: Normalizes diverse punctuation and `00`-prefix dialing into E.164 locally.
- **Expected output**: `+15550148821`, `+447700900123`, `+15550199999`.
- **Limitation**: Simple regex stripping assumes missing national trunk `0` wasn't retained; production code uses `phonenumbers.parse(raw, region)`.

---

## 4. Knowledge Check
1. **Why can `phonenumbers.carrier.name_for_number()` fail to identify a subscriber's actual current carrier?**
   - *Answer*: Offline numbering libraries map original regulatory block allocations, not real-time Local/Mobile Number Portability (LNP/MNP) transfers between carriers.
2. **Which NANP range is safe for synthetic US educational phone fixtures?**
   - *Answer*: `+1-555-0100` through `+1-555-0199` (drama/fictional block).

---

## 5. Key Takeaways & References
- Canonicalize phone numbers strictly to E.164 before indexing or matching while retaining raw strings.
- Never infer live physical location from an area code alone due to portability and VoIP routing.
- Respect strict privacy boundaries: verify organizational lines via official disclosures, never intrusive probing.

**References:**
- `M05-REF-04`: ITU-T E.164 Plan (https://www.itu.int/rec/T-REC-E.164)
- `M05-REF-05`: Ofcom Numbers for Drama & NANPA Fictional Guidelines (https://www.ofcom.org.uk/phones-and-broadband/phone-numbers/numbers-for-drama)
- `M05-REF-07`: `python-phonenumbers` (https://github.com/daviddrysdale/python-phonenumbers)

**Next Recommended Lesson:** [05-06: Public Identity Verification Methodology](05-06-public-identity-verification-methodology.md)
