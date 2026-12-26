---
name: design-handoff
description: Prepare developer handoff: specs, tokens, assets, states, motion and acceptance criteria.
---

# Design Handoff

## Workflow
1. State the user, their goal and the context of use in one sentence each.
2. Audit the current design against the checklist below, recording evidence, not taste.
3. Fix blockers first, then major issues; keep changes consistent with the wider system.
4. Verify at real content lengths, smallest viewport, and with accessibility settings on.
5. Document decisions and open questions where the next designer will find them.

## Checklist
- Every screen linked to component and token names in code
- States, empty/error/loading and responsive rules specified
- Assets exported at correct scales and formats
- Acceptance checklist designer and developer both sign off

## Output format
Verdict (ship / fix first), findings ranked blocker/major/minor with evidence and exact fix, then the single highest-impact change.

## Failure modes
- Designing for the demo content instead of real, messy content
- Solving one screen by breaking consistency with the rest of the product
- Declaring done from a screenshot without testing interaction and edge cases
