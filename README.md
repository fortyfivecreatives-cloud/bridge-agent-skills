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

## Design skills catalogue

| Skill | Use it when |
|---|---|
| [Visual Hierarchy](skills/visual-hierarchy/SKILL.md) | Establish clear visual hierarchy so users instantly see what matters first on any screen or page. |
| [Typography System](skills/typography-system/SKILL.md) | Build and audit typography scales, font pairing, line height and text readability across products. |
| [Colour System](skills/colour-system/SKILL.md) | Create accessible colour palettes and semantic colour tokens for light and dark themes. |
| [Layout And Grid](skills/layout-and-grid/SKILL.md) | Design responsive layouts with grids, spacing scales and alignment that hold at every viewport. |
| [Design Systems](skills/design-systems/SKILL.md) | Build and govern a design system: tokens, components, patterns, documentation and adoption. |
| [Component Design](skills/component-design/SKILL.md) | Design reusable UI components with complete states, variants, accessibility and edge cases. |
| [Responsive Design](skills/responsive-design/SKILL.md) | Adapt interfaces across phone, tablet and desktop without losing hierarchy or function. |
| [Mobile App Design](skills/mobile-app-design/SKILL.md) | Design native-feeling iOS and Android app screens following platform conventions and thumb ergonomics. |
| [Web Design](skills/web-design/SKILL.md) | Design marketing and product websites with clear value proposition, trust and conversion paths. |
| [Landing Page Design](skills/landing-page-design/SKILL.md) | Design high-converting landing pages: message match, proof, objection handling and a single goal. |
| [Dashboard Design](skills/dashboard-design/SKILL.md) | Design dashboards that surface status, exceptions and next actions instead of vanity charts. |
| [Form Design](skills/form-design/SKILL.md) | Design forms people complete accurately: labels, validation, errors, autofill and progress. |
| [Onboarding Design](skills/onboarding-design/SKILL.md) | Design onboarding that gets users to first value fast with minimal upfront questions. |
| [Empty State Design](skills/empty-state-design/SKILL.md) | Design empty, zero-result and first-run states that explain, guide and recover. |
| [Accessibility Audit](skills/accessibility-audit/SKILL.md) | Audit interfaces for WCAG accessibility: contrast, focus, labels, targets, motion and screen readers. |
| [Motion Design](skills/motion-design/SKILL.md) | Design purposeful motion and micro-interactions that explain change without slowing users down. |
| [Iconography](skills/iconography/SKILL.md) | Select and design consistent icon sets with clear metaphors, sizes and accessibility labels. |
| [Brand Identity](skills/brand-identity/SKILL.md) | Define brand identity: positioning, voice, logo usage, colour, typography and imagery direction. |
| [Logo Design](skills/logo-design/SKILL.md) | Design minimal, memorable logo marks that work at favicon size and in one colour. |
| [Ux Writing](skills/ux-writing/SKILL.md) | Write interface copy and microcopy that is clear, concise, helpful and consistent in voice. |
| [Information Architecture](skills/information-architecture/SKILL.md) | Structure content and navigation so users predict where things live and find them fast. |
| [User Research](skills/user-research/SKILL.md) | Plan and run user research: interviews, surveys and synthesis that change product decisions. |
| [Usability Testing](skills/usability-testing/SKILL.md) | Run task-based usability tests and report observed failures with severity and fixes. |
| [Design Critique](skills/design-critique/SKILL.md) | Run structured design critiques that improve the work without taste arguments. |
| [Prototyping](skills/prototyping/SKILL.md) | Build prototypes at the right fidelity to answer a specific design or usability question. |
| [Data Visualisation](skills/data-visualisation/SKILL.md) | Choose and design charts and data displays that are accurate, readable and honest. |
| [Table Design](skills/table-design/SKILL.md) | Design data tables for scanning, sorting, filtering and acting on many records. |
| [Search And Filter Design](skills/search-and-filter-design/SKILL.md) | Design search, filters and results that help users narrow large catalogues quickly. |
| [Checkout Design](skills/checkout-design/SKILL.md) | Design checkout and payment flows that minimise abandonment and payment errors. |
| [Pricing Page Design](skills/pricing-page-design/SKILL.md) | Design pricing pages that make plan choice easy and honest about limits and billing. |
| [Notification Design](skills/notification-design/SKILL.md) | Design notifications and reminders that are timely, actionable and never spammy. |
| [Settings Design](skills/settings-design/SKILL.md) | Design settings screens users can scan, search and change safely with immediate feedback. |
| [Profile Design](skills/profile-design/SKILL.md) | Design profile and account screens balancing identity, trust, privacy and completion. |
| [Social Feed Design](skills/social-feed-design/SKILL.md) | Design feeds, posts and engagement interactions that stay readable and controllable. |
| [Messaging Ui Design](skills/messaging-ui-design/SKILL.md) | Design chat and messaging interfaces: threads, composer, delivery states and media. |
| [Maps And Location Design](skills/maps-and-location-design/SKILL.md) | Design map, location search and place-detail experiences for real-world tasks. |
| [Calendar And Scheduling Design](skills/calendar-and-scheduling-design/SKILL.md) | Design calendars, booking slots and scheduling flows across timezones without errors. |
| [Ai Product Ux](skills/ai-product-ux/SKILL.md) | Design AI product experiences: prompts, generation, trust, correction and human control. |
| [Voice Ui Design](skills/voice-ui-design/SKILL.md) | Design voice interfaces and spoken flows for English, Telugu and mixed-language users. |
| [Figma Workflow](skills/figma-workflow/SKILL.md) | Organise Figma files, pages, components, variables and handoff so teams ship without chaos. |
| [Design Handoff](skills/design-handoff/SKILL.md) | Prepare developer handoff: specs, tokens, assets, states, motion and acceptance criteria. |
| [Portfolio And Case Study](skills/portfolio-and-case-study/SKILL.md) | Present design work as case studies showing problem, process, decisions and measurable outcome. |
| [Presentation Design](skills/presentation-design/SKILL.md) | Design pitch and review decks that tell one clear story with readable, evidence-led slides. |
| [Photography Direction](skills/photography-direction/SKILL.md) | Direct product and brand photography: shot lists, lighting, composition and authenticity. |
| [Illustration Direction](skills/illustration-direction/SKILL.md) | Direct illustration style, spot art and empty-state imagery consistent with brand and UI. |

## Accessibility guidelines

Reference: [docs/accessibility-guidelines.md](docs/accessibility-guidelines.md) — WCAG 2.2, Google Material/Android and Apple guidance summary.

| Skill | Use it when |
|---|---|
| [Wcag 2 2 Audit](skills/wcag-2-2-audit/SKILL.md) | Audit web and app interfaces against WCAG 2.2 Level A and AA, criterion by criterion, with evidence and fixes. |
| [Google Material Accessibility](skills/google-material-accessibility/SKILL.md) | Apply Google Material Design 3 and Android accessibility guidance: contrast, targets, labels, TalkBack and Switch Access. |
| [Accessibility Testing](skills/accessibility-testing/SKILL.md) | Test accessibility with keyboard, screen readers, zoom and automated tools, and report reproducible findings. |

## Install

Clone and copy the skills you need into your agent's skills folder:

```bash
git clone https://github.com/fortyfivecreatives-cloud/bridge-agent-skills.git
cp -r bridge-agent-skills/skills/wcag-2-2-audit ~/.your-agent/skills/
```

Works with any agent that reads `SKILL.md` files (Claude, Codex and similar). Each skill is self-contained: workflow, checklist, output format, failure modes.

## Examples

- [UX heuristic audit](examples/ux-heuristic-audit-example.md)
- [WCAG 2.2 audit](examples/wcag-audit-example.md)
- [Mobile app design review](examples/mobile-app-design-example.md)
- [Landing page review](examples/landing-page-example.md)

## Validate

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```

## Contributing

Issues and pull requests welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). New skills should solve a real, repeated agent failure and include a worked example.

## Licence

MIT — see [LICENSE](LICENSE).
