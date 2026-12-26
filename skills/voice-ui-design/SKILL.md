---
name: voice-ui-design
description: Design voice interfaces and spoken flows for English, Telugu and mixed-language users.
---

# Voice Ui Design

## Workflow
1. State the user, their goal and the context of use in one sentence each.
2. Audit the current design against the checklist below, recording evidence, not taste.
3. Fix blockers first, then major issues; keep changes consistent with the wider system.
4. Verify at real content lengths, smallest viewport, and with accessibility settings on.
5. Document decisions and open questions where the next designer will find them.

## Checklist
- Short prompts, one question at a time, confirm critical actions
- Handle accents, code-switching, noise and silence gracefully
- Visual fallback for every voice-only path
- Wake/talk state always visible; privacy indicator clear

## Output format
Verdict (ship / fix first), findings ranked blocker/major/minor with evidence and exact fix, then the single highest-impact change.

## Failure modes
- Designing for the demo content instead of real, messy content
- Solving one screen by breaking consistency with the rest of the product
- Declaring done from a screenshot without testing interaction and edge cases
