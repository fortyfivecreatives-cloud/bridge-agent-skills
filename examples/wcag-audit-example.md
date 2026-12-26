# Example: WCAG 2.2 audit (booking form)

**Verdict:** Fix first — 2 blockers.

| # | Criterion | Finding | Fix |
|---|---|---|---|
| 1 | 1.4.3 Contrast (AA) | Helper text #9AA0A6 on white = 2.8:1 | Darken to #5F6368 (6.0:1) |
| 2 | 2.5.8 Target Size (AA) | Date chips 20x20px | Minimum 24px; use 44px height |
| 3 | 3.3.7 Redundant Entry (A) | Email asked again at payment step | Prefill from account step |
| 4 | 2.4.11 Focus Not Obscured (AA) | Sticky footer covers focused pay button | Add scroll-padding-bottom |

Retest: keyboard-only completion + VoiceOver pass after fixes.
