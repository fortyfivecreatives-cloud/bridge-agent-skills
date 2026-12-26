---
name: wcag-2-2-audit
description: Audit web and app interfaces against WCAG 2.2 Level A and AA, criterion by criterion, with evidence and fixes.
---

# Wcag 2 2 Audit

## The four principles (POUR)
1. **Perceivable** — text alternatives, captions, adaptable layout, distinguishable content (contrast, resize, reflow).
2. **Operable** — keyboard access, enough time, no seizure triggers, navigable, input modalities.
3. **Understandable** — readable language, predictable behaviour, input assistance and error recovery.
4. **Robust** — compatible with assistive technology; correct name, role and value for every control.

## Key thresholds (AA target)
- Text contrast 4.5:1; large text (18pt, or 14pt bold) 3:1; UI components and graphics 3:1 (1.4.3, 1.4.11)
- Text resizable to 200% without loss (1.4.4); reflow at 320 CSS px width without two-dimensional scrolling (1.4.10)
- Target size minimum 24x24 CSS px (2.5.8 AA); design to 44-48px in practice
- Focus visible (2.4.7), focus order logical (2.4.3), focus not obscured by sticky headers/footers (2.4.11)
- Dragging actions have a single-pointer alternative (2.5.7)
- Consistent help location across pages (3.2.6); do not ask users to re-enter the same information (3.3.7)
- Accessible authentication: allow paste and password managers, no memory/cognitive test without alternative (3.3.8)
- Errors identified in text, described, with suggestions where known (3.3.1, 3.3.3); labels/instructions for all input (3.3.2)
- Language of page and parts declared (3.1.1, 3.1.2); headings/labels descriptive (2.4.6)
- Status messages announced without moving focus (4.1.3); name/role/value correct for custom controls (4.1.2)

## Workflow
1. Automated scan first (axe/Lighthouse) — catches only a minority; never stop there.
2. Keyboard-only pass: every action reachable, visible focus, no traps, skip links work.
3. Screen-reader pass (VoiceOver/NVDA/TalkBack): names, roles, order, announcements.
4. Zoom 200-400%, text-spacing override, reduced motion, forced colours.
5. Report per criterion: pass/fail, level, evidence (screenshot/step), exact fix, owner.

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
