---
name: accessibility-testing
description: Test accessibility with keyboard, screen readers, zoom and automated tools, and report reproducible findings.
---

# Accessibility Testing

## Workflow
- Automated: axe-core/Lighthouse (web), Accessibility Scanner (Android), Xcode Accessibility Audit (iOS)
- Keyboard only: Tab order, Shift+Tab, Enter/Space, Esc, arrow keys in composite widgets
- Screen readers: VoiceOver (iOS/macOS), TalkBack (Android), NVDA/JAWS (Windows)
- Vision: 200-400% zoom, dark mode, forced colours, colour-blind simulation, bright sunlight check
- Motor: one-handed use, switch access, voice control, tremor simulation (large targets, no precision drags)
- Cognitive: plain language, consistent help, error recovery, no time pressure

## Reporting
Each finding: criterion (WCAG number), severity, steps to reproduce, expected vs actual, screenshot/recording, exact fix. Separate blockers (task impossible) from friction.

## Checklist
- [ ] Contrast, target size, focus, labels and error handling verified
- [ ] Keyboard and screen-reader task completion verified
- [ ] Findings mapped to criteria with exact fixes

## Output format
Verdict, findings ranked blocker/major/minor mapped to criteria, exact fixes, retest plan.

## Failure modes
- Treating an automated scan score as accessibility
- Testing only with a mouse and perfect vision
- Fixing contrast in one theme and breaking the other
