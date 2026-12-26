# Bridge Agent Skills

Practical, reusable skills for AI coding and product agents — focused on the work agents often rush: UX quality, visual polish, interaction correctness, product decisions, and India-ready localisation.

Built and maintained by [FortyFiveCreatives](https://fortyfivecreatives.com). Consulting services, building platforms that bridge people, ideas and opportunities.

## Skills

| Skill | Use it when |
|---|---|
| [UX Heuristic Audit](skills/ux-heuristic-audit/SKILL.md) | Reviewing a screen or flow against Nielsen heuristics and mobile UX laws |
| [Visual Design QA](skills/visual-design-qa/SKILL.md) | Checking hierarchy, spacing, typography, colour and consistency before shipping UI |
| [Interaction Audit](skills/interaction-audit/SKILL.md) | Verifying taps, states, feedback, empty/error/loading paths actually work |
| [Product Decision Brief](skills/product-decision-brief/SKILL.md) | Turning options into a clear recommendation with trade-offs and next steps |
| [India Product Localisation](skills/india-product-localisation/SKILL.md) | Adapting product copy, formats, payments and flows for Indian users |

## Quick start

Copy a skill folder into your agent's skills directory, or paste its `SKILL.md` into your agent instructions:

```bash
git clone https://github.com/fortyfivecreatives-cloud/bridge-agent-skills.git
cp -r bridge-agent-skills/skills/ux-heuristic-audit ~/.agent/skills/
```

Each skill is plain Markdown with YAML frontmatter (`name`, `description`), a workflow, checklists, and an output format — no dependencies, works with Codex, Claude, Cursor and other agents that read instruction files.

## Validate

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```

## Contributing

Issues and pull requests welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). New skills should solve a real, repeated agent failure and include a worked example.

## Licence

MIT — see [LICENSE](LICENSE).
