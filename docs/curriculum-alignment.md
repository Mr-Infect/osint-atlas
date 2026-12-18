# Curriculum Alignment

Verified against official public pages (`GIAC GOSI` and `SANS SEC497`) under **Finalized Eight-Phase Scope (`2026-12-18`)**:

- **GIAC GOSI**: <https://www.giac.org/certifications/open-source-intelligence-gosi> (75 questions, 2 hours, 69% minimum passing score; descriptive alignment only).
- **SANS SEC497**: <https://www.sans.org/cyber-security-courses/practical-open-source-intelligence> (6 sections, 29 hands-on labs listed on public syllabus).

## Verified GOSI Objective Alignment (`6 / 6` Technically Verified)

| GOSI Objective ID | Published Objective | Mapped Modules | Verified Status |
|---|---|---|---|
| `GOSI-OBJ-01` | OSINT Methodology | `00`, `01`, `03`, `12`, `14`, `16` | `technically_verified` |
| `GOSI-OBJ-02` | Privacy & Operational Security Fundamentals | `00`, `02`, `10`, `14-09` | `technically_verified` |
| `GOSI-OBJ-03` | Searching, Collecting, & Processing Data | `03`, `04`, `07`, `13`, `workbench` | `technically_verified` |
| `GOSI-OBJ-04` | Investigating People | `05`, `06`, `12-08` | `technically_verified` |
| `GOSI-OBJ-05` | Network Data & Infrastructure Analysis | `08`, `10` (supp.), `11`, `12-09..10` | `technically_verified` |
| `GOSI-OBJ-06` | Investigating Businesses | `09`, `10`, `12-11`, `14-05..06` | `technically_verified` |

## Scope Boundaries & Honest Limitations

- **SEC497 Syllabus Topics**: `27 / 28` publicly documented topics are `technically_verified`; `SEC497-S6-01` remains `partially_implemented` because `17-certification-preparation/` and live multi-tenant CTF ranges were excluded under finalized 8-phase scope.
- **Supplementary Material**: AI Modules (`18`–`20`) and the ten `specializations/` tracks are advanced supplementary tracks kept strictly separate from GOSI practice drills (`osint-exam --gosi-only`).
- **Academic Peer Review**: All tests and labs ran deterministically inside `.venv`; independent external SME review has not been performed.

See [Full Curriculum Matrix](CURRICULUM_MAP.md) or run `.venv/bin/osint-validate --repo-root .`.
