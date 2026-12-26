# Contributing

Thanks for helping improve Bridge Agent Skills.

## Adding or improving a skill

1. Open an issue describing the repeated agent failure the skill prevents.
2. Keep each skill in `skills/<kebab-case-name>/SKILL.md` with YAML frontmatter: `name` and a one-line `description` starting with when to use it.
3. Include: workflow steps, a checklist, an output format, and common failure modes.
4. Add a short worked example under `examples/` when the output format is non-obvious.
5. Run `python3 scripts/validate_skills.py` and the unit tests before opening a pull request.

## Style

- Plain, direct language. Checklists over essays.
- No private company, customer or personal data in examples.
- Prefer rules an agent can verify over vague advice ("tap target ≥ 44pt", not "make it tappable").
