# Accessibility guidelines reference

Our working summary, in our own words, of the public standards we design against. Always check the official sources for conformance decisions.

## WCAG 2.2 (W3C)
- Target: **Level AA** for every product; AAA where it does not harm usability.
- Organised as Perceivable, Operable, Understandable, Robust (POUR).
- New in 2.2: Focus Not Obscured (2.4.11 AA / 2.4.12 AAA), Focus Appearance (2.4.13 AAA), Dragging Movements (2.5.7 AA), Target Size Minimum 24x24 CSS px (2.5.8 AA), Consistent Help (3.2.6 A), Redundant Entry (3.3.7 A), Accessible Authentication (3.3.8 AA / 3.3.9 AAA). Parsing (4.1.1) was removed.
- Practical bar beyond AA minimums: 44-48px targets, 4.5:1 text contrast, visible focus, full keyboard and screen-reader task completion.

Official source: https://www.w3.org/TR/wcag/

## Google Material Design 3 / Android
- Small text contrast at least 4.5:1; large text, graphics and clustered components at least 3:1.
- Android touch targets at least 48x48dp; body text at least 12sp; support font scaling.
- Content descriptions for meaningful icons/images; decorative elements hidden from TalkBack.
- Single-pointer alternatives for dragging/swiping; selected state never by colour alone.
- Test with TalkBack, Switch Access and Accessibility Scanner.

Official sources:
- https://m3.material.io/foundations/designing/color-contrast
- https://developer.android.com/design/ui/mobile/guides/foundations/accessibility

## Apple (for cross-platform products)
- Dynamic Type support, VoiceOver labels/traits, 44x44pt targets, Reduce Motion and Increase Contrast respected.
- Official source: https://developer.apple.com/design/human-interface-guidelines/accessibility

## Skills in this repo
- [WCAG 2.2 audit](../skills/wcag-2-2-audit/SKILL.md)
- [Google Material accessibility](../skills/google-material-accessibility/SKILL.md)
- [Accessibility testing](../skills/accessibility-testing/SKILL.md)
- [Accessibility audit](../skills/accessibility-audit/SKILL.md)
