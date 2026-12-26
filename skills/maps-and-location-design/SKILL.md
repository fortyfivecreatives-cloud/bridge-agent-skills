---
name: maps-and-location-design
description: Design map, location search and place-detail experiences for real-world tasks.
---

# Maps And Location Design

## Workflow
1. State the user, their goal and the context of use in one sentence each.
2. Audit the current design against the checklist below, recording evidence, not taste.
3. Fix blockers first, then major issues; keep changes consistent with the wider system.
4. Verify at real content lengths, smallest viewport, and with accessibility settings on.
5. Document decisions and open questions where the next designer will find them.

## Checklist
- Map and list stay in sync; selected place obvious
- Location permission asked in context with fallback manual entry
- Distance, time and directions primary; clutter filtered by zoom
- Offline/poor-GPS states handled gracefully

## Output format
Verdict (ship / fix first), findings ranked blocker/major/minor with evidence and exact fix, then the single highest-impact change.

## Failure modes
- Designing for the demo content instead of real, messy content
- Solving one screen by breaking consistency with the rest of the product
- Declaring done from a screenshot without testing interaction and edge cases
