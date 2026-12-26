---
name: google-material-accessibility
description: Apply Google Material Design 3 and Android accessibility guidance: contrast, targets, labels, TalkBack and Switch Access.
---

# Google Material Accessibility

## Google / Material specifics
- Contrast: small text at least 4.5:1, large text and graphics at least 3:1; clustered components (e.g. button groups) 3:1 against background
- Touch targets at least 48x48dp on Android, even when the visible icon is smaller; padding counts toward the target
- Body text not smaller than 12sp; support system font scaling without clipping
- Every icon/image has a content description of its purpose, or is marked decorative (null); never include the element type in the label
- Group related elements so TalkBack users can skip blocks; reading order matches visual order
- Dragging/swiping needs a single-pointer alternative (menu action); pull-to-refresh needs a refresh button alternative
- Selected state shown by more than colour: shape change plus checkmark or label
- Focus indicator visible for keyboard/switch users; focus lands predictably when menus/dialogs open
- Test with TalkBack, Switch Access and Accessibility Scanner; check Play pre-launch accessibility report

## Workflow
1. Check colour roles pairings (on-surface on surface, on-primary on primary) in light and dark themes.
2. Measure every interactive target; expand padding before enlarging visuals.
3. Write labels as actions: 'Add to favourites', not 'heart icon'.
4. Run TalkBack through the main task end to end; then Switch Access.
5. Fix scanner findings, retest, record remaining exceptions with reasons.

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
