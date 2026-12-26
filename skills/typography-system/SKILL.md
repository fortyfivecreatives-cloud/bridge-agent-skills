---
name: typography-system
description: Build and audit typography scales, font pairing, line height and text readability across products.
---

# Typography System

## Workflow
1. State the user, their goal and the context of use in one sentence each.
2. Audit the current design against the checklist below, recording evidence, not taste.
3. Fix blockers first, then major issues; keep changes consistent with the wider system.
4. Verify at real content lengths, smallest viewport, and with accessibility settings on.
5. Document decisions and open questions where the next designer will find them.

## Checklist
- Limited scale with named roles: display, title, body, caption
- Body text 15-17pt mobile / 16-18px web, line height 1.4-1.6
- Headings tighter leading and letter-spacing; no orphan widows in key copy
- Tabular numbers for data; truncation rules defined, never cropped text

## Output format
Verdict (ship / fix first), findings ranked blocker/major/minor with evidence and exact fix, then the single highest-impact change.

## Failure modes
- Designing for the demo content instead of real, messy content
- Solving one screen by breaking consistency with the rest of the product
- Declaring done from a screenshot without testing interaction and edge cases
