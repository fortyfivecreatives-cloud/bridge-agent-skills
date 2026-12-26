---
name: visual-design-qa
description: Check UI visual quality — hierarchy, spacing, typography, colour, alignment and consistency — before shipping a screen or mockup.
---

# Visual Design QA

## Workflow
1. Squint test: identify the one element the eye lands on first. It must be the primary content or action.
2. Check the spacing system: consistent scale (4/8pt), aligned edges, no orphan gaps.
3. Check type: clear size/weight hierarchy, readable line height, no cropped or truncated text.
4. Check colour: one accent, sufficient contrast (WCAG AA), colour never the only signal.
5. Compare against sibling screens for component consistency.

## Checklist
- Hierarchy obvious in 3 seconds; one primary action
- Alignment grid respected; related items grouped, unrelated separated
- Touch targets at least 44x44pt; text at least 12pt, body 15-17pt on mobile
- Icons one family, one stroke/fill style, consistent size
- Cards/sections not nested inside cards; whitespace does the grouping
- Light and dark mode both checked; images not stretched or letterboxed
- Numbers tabular where they align; currency and units consistent

## Output format
Verdict (ship / fix first), then findings grouped: Hierarchy, Spacing, Typography, Colour, Consistency — each with location and exact fix.

## Failure modes
- Adding decoration to fix a hierarchy problem
- Shrinking text to fit instead of shortening copy
- Approving a screenshot without checking real content lengths
