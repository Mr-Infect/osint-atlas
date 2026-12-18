# ATLAS Professional Skill Passport

**Tool**: `.venv/bin/osint-skill-passport` (`tools/osint_atlas/specializations/skill_passport.py`)

> **Educational Boundary Notice**: OSINT-ATLAS is an independent open-source project. The Skill Passport tracks internal self-paced study progress across competency Levels `1–5` and `100`-point portfolio projects cleanly without collecting personal emails or issuing accredited certifications.

## Internal Competency Levels

1. **Level 1 — Foundation**: Core concepts, terminology, ethics, >=80% foundation items.
2. **Level 2 — Practitioner**: SOP execution & tool output checks, >=2 verified labs.
3. **Level 3 — Analyst**: Bounded independent investigation, all 4 labs + >=85% exam.
4. **Level 4 — Advanced Analyst**: Contradictions & ambiguous evidence, both case studies.
5. **Level 5 — Intelligence Engineer**: >=85/100 score on integrated Specialization Portfolio Project.

## Export Examples (`Local processing`)

```bash
# Local processing: Generate pseudonymized Markdown & JSON Skill Passport summary
.venv/bin/osint-skill-passport --alias analyst-demo --spec CTI --portfolio-total 95
```
