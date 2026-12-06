#!/usr/bin/env python3
import re
import sys
from pathlib import Path


def check_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return f"missing frontmatter start in {path}"
    end = text.find("\n---\n", 4)
    if end == -1:
        return f"missing frontmatter end in {path}"
    fm = text[4:end]
    if not re.search(r"^name:\s*.+$", fm, re.M):
        return f"missing 'name' in frontmatter: {path}"
    if not re.search(r"^description:\s*.+$", fm, re.M):
        return f"missing 'description' in frontmatter: {path}"
    return None


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    errors = []

    skill_files = sorted((root / "skills").glob("**/SKILL.md"))
    prompt_files = sorted((root / "prompts").glob("*.prompt.md"))

    if not skill_files:
        errors.append("no skill files found")

    for p in skill_files + prompt_files:
        err = check_frontmatter(p)
        if err:
            errors.append(err)

    if errors:
        for e in errors:
            print(f"[LINT_ERROR] {e}", file=sys.stderr)
        sys.exit(1)

    print(f"[OK] lint passed ({len(skill_files)} skills, {len(prompt_files)} prompts)")


if __name__ == "__main__":
    main()
