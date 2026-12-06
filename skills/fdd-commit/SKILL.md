---
name: fdd-commit
description: "Adapter-driven FDD commit preparation with scope safety."
---
Use adapter-injected variables only.

Rules:
1. Resolve current spec with `${FDD_CURRENT_SPEC_FILE}`.
2. Derive commit scope from changed files + `${FDD_HISTORY_HOT}`/`${FDD_PLAN_FILE}`/`${FDD_CHECK_FILE}`.
3. Keep commit limited to confirmed in-scope files.
4. Do not use interactive git operations.
5. Do not commit before explicit user confirmation.
