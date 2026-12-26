#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md has frontmatter and required sections."""
import re, sys
from pathlib import Path

REQUIRED = ["## Workflow", "## Checklist", "## Output format", "## Failure modes"]

def validate(root: Path):
    errors = []
    skill_files = sorted((root / "skills").glob("*/SKILL.md"))
    if not skill_files:
        return ["no skills found"]
    for path in skill_files:
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append(f"{path}: missing YAML frontmatter"); continue
        front = text.split("---", 2)[1]
        name = re.search(r"^name:\s*(.+)$", front, re.M)
        desc = re.search(r"^description:\s*(.+)$", front, re.M)
        if not name or name.group(1).strip() != path.parent.name:
            errors.append(f"{path}: frontmatter name must match folder")
        if not desc or len(desc.group(1).strip()) < 40:
            errors.append(f"{path}: description too short")
        for section in REQUIRED:
            if section not in text:
                errors.append(f"{path}: missing {section}")
    return errors

if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    problems = validate(root)
    if problems:
        print("\n".join(problems)); sys.exit(1)
    print(f"OK: {len(list((root/'skills').glob('*/SKILL.md')))} skills valid")
