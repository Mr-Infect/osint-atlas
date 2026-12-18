# Certification Preparation Guide

OSINT-ATLAS includes an offline CLI assessment engine (`osint-exam`) aligned to published GIAC GOSI objectives (`75 questions`, `120 minutes`, `69%` passing threshold).

## Practice Question Banks Available Online & via CLI

- [Module 00 Questions (8)](modules/00-course-orientation/assessments/practice-questions.md)
- [Module 01 Questions (8)](modules/01-intelligence-fundamentals/assessments/practice-questions.md)
- [Module 02 Questions (40)](modules/02-privacy-and-operational-security/assessments/practice-questions.md)
- [Module 03 Questions (40)](modules/03-advanced-search-and-discovery/assessments/practice-questions.md)

## Running Timed Practice Quizzes Locally

```bash
# Check available verified question counts (96 total across Modules 00-03)
.venv/bin/osint-exam --list-stats

# Run a 20-question timed drill on Module 02
.venv/bin/osint-exam --module 02 --count 20 --time-limit 30

# Run a mixed drill across all implemented modules and export results
.venv/bin/osint-exam --count 30 --export lab-work/quiz-result.json --format json
```
