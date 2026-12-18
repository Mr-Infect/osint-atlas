# Methodology: Scoping & Learning Pathway Selection

## Pathway Decision Tree

```mermaid
flowchart TD
    S["Start Module 00"] --> Q1{"Comfortable with Linux CLI & Git?"}
    Q1 -- No --> R1["Route A (Beginner): Complete 00-01 -> 00-02 -> 00-03 CLI drills -> Labs"]
    Q1 -- Yes --> Q2{"Target Goal?"}
    Q2 -- "GOSI Prep" --> R2["Route C (Exam): Focus on 00-04 indexing, 01 structured analysis, and osint-exam --gosi-only drills"]
    Q2 -- "Practitioner / CTI / DFIR" --> R3["Route B (Practitioner): Provision isolated workspace, complete labs, proceed to Module 01"]
```
*Caption: Module 00 Student Pathway Decision Tree (original diagram).*

## Pre-Collection Scoping Gate
1. Define the **Intelligence Requirement** in one clear sentence.
2. Confirm **Legal & Ethical Scope** against [`ETHICS.md`](../../../ETHICS.md).
3. Select the lightest **Isolated Environment** that protects the host (`00-02`).
4. Initialize the **Case Folder & Collection Log** (`00-04`) before collecting a single artifact.
