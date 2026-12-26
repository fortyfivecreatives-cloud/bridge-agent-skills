# Example: UX heuristic audit of a meal-logging screen

**Goal:** Log breakfast in under 10 seconds.

| Severity | Finding (evidence) | Heuristic | Fix |
|---|---|---|---|
| Blocker | "Mark eaten" tap shows no change; calories stay 0 | Visibility of status | Update counters immediately and show a brief confirmation |
| Major | Meal options ignore time of day; dinner shown at 8 AM | Match with real world | Order options by current meal window |
| Minor | Protein line same size as calorie total | Minimalist design | Smaller, muted secondary line |

**Highest-impact change:** make mark-eaten visibly update totals and history with the actual time.
