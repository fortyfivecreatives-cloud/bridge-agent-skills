---
name: ux-heuristic-audit
description: Audit a screen or flow against Nielsen's 10 usability heuristics, Fitts's/Hick's laws and mobile UX patterns; report severity-ranked findings with fixes.
---

# UX Heuristic Audit

## Workflow
1. State the user's goal on this screen in one sentence. If you cannot, that is finding #1.
2. Walk the primary path step by step as a first-time user; note every hesitation, dead end and guess.
3. Check each heuristic below; record evidence (what you saw), not opinion.
4. Rank findings by severity: blocker / major / minor / polish. Fix blockers first.
5. For each finding give one concrete fix, not a redesign.

## Checklist
- Visibility of system status: loading, progress, saved/unsaved, current location
- Match with real world: user's words, familiar icons, natural order
- User control: undo, back, cancel, escape from every state
- Consistency: same action, same label, same place, platform conventions
- Error prevention: confirm destructive actions, constrain inputs, sensible defaults
- Recognition over recall: options visible, no memorised codes or hidden gestures for core tasks
- Flexibility: shortcuts for repeat users without cluttering first use
- Minimalist design: one primary action per screen, remove competing calls to action
- Error recovery: plain-language errors that say what happened and how to fix it
- Help: contextual, searchable, task-focused
- Fitts's law: primary targets large and reachable; destructive targets separated
- Hick's law: choices grouped and limited; recommended option obvious

## Output format
Goal, then a table: Severity | Finding (evidence) | Heuristic | Fix. End with the single highest-impact change.

## Failure modes
- Auditing pixels instead of the user's task
- Listing 30 minor issues while missing one blocker
- Recommending a redesign when a label or state fix suffices
