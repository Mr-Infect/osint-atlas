# Case Study CS-10-06: OpenPGP Key Continuity and Mirror Verification

**Case ID:** `CS-10-06` | **Status:** Synthetic Cryptographic Scenario | **Related Lessons:** `10-13`, `10-16`

## 1. Scenario & Intelligence Requirement
After a simulated public-interest whistleblower node (`riverwatch-tips.test`) suffered intermittent downtime (`10-13`), two separate sites emerged claiming to be the authentic replacement mirror—each posting an OpenPGP-signed banner.

## 2. Isolated GnuPG Verification (`LAB-10-07` Workflow)
- Running `GNUPGHOME=$TMP gpg --verify mirror_a.txt.asc mirror_a.txt` against the verified historical 40-hex fingerprint (`9A4E...C110`) returned **`Good signature`** cleanly intact.
- Running `gpg --verify mirror_b.txt.asc mirror_b.txt` returned **`BAD signature`** (`1-byte` tampered URL string inside the allegedly unchanged banner) paired with an unverified short-ID-mimicking key (`...C110`) created the day before!

## 3. Findings & Trust Limits
- **Finding (`High Key Continuity`)**: Mirror A retains valid cryptographic control continuity matching the baseline public key (`9A4E...C110`); Mirror B fails verification cleanly as a cloned phishing mirror.
- **Limitation (`10-16`)**: Intact PGP verification establishes continuous control of the key—*not* physical operator identity or guaranteed veracity of any specific uploaded leak claim inside Mirror A.
