---
name: interaction-audit
description: Verify interactive behaviour end to end — taps, states, feedback, loading, empty, error and offline paths — so no control is decorative or dead.
---

# Interaction Audit

## Workflow
1. Inventory every interactive element on the screen.
2. For each: trigger it, observe feedback within 100ms, confirm the resulting state and data change.
3. Test the unhappy paths: empty, loading, error, offline, permission denied, double-tap, back mid-flow.
4. Confirm persistence: leave and return; kill and reopen; state must match what the UI promised.
5. Label anything simulated or placeholder honestly in the report — never present it as working.

## Checklist
- Every button/link/chevron does something visible or is removed
- Selected, disabled, pressed and loading states are distinct
- Forms validate inline, preserve input on error, and confirm success
- Lists handle 0, 1 and many items; long text truncates gracefully
- Destructive actions confirm and offer undo where possible
- Timers, reminders and notifications fire at the stated time in the stated timezone

## Output format
Table: Element | Expected | Observed | Status (pass/fail/simulated). Then blockers and the retest steps.

## Failure modes
- Testing only the happy path
- Calling a screen done because it renders
- Hiding a simulated feature behind real-looking UI
