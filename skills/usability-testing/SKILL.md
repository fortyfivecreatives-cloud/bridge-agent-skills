---
name: usability-testing
description: Run task-based usability tests and report observed failures with severity and fixes.
---

# Usability Testing

## Workflow
1. State the user, their goal and the context of use in one sentence each.
2. Audit the current design against the checklist below, recording evidence, not taste.
3. Fix blockers first, then major issues; keep changes consistent with the wider system.
4. Verify at real content lengths, smallest viewport, and with accessibility settings on.
5. Document decisions and open questions where the next designer will find them.

## Checklist
- Realistic tasks with success criteria, no hints
- Think-aloud moderated or unmoderated with recordings reviewed
- Report completion, errors, time and quotes per task
- 5 users per round; fix blockers before retesting

## Output format
Verdict (ship / fix first), findings ranked blocker/major/minor with evidence and exact fix, then the single highest-impact change.

## Failure modes
- Designing for the demo content instead of real, messy content
- Solving one screen by breaking consistency with the rest of the product
- Declaring done from a screenshot without testing interaction and edge cases
