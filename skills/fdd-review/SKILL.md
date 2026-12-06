---
name: fdd-review
description: "Adapter-driven FDD drift and alignment review."
---
Use adapter-injected variables only.

Rules:
1. Resolve active spec from `${FDD_CURRENT_SPEC_FILE}`.
2. Read `${FDD_HISTORY_HOT}` first for stage and handoff.
3. Verify `${FDD_PLAN_FILE}` and `${FDD_CHECK_FILE}` alignment.
4. Report findings by severity before edits.
5. Use adapter validation mode commands when runtime evidence is needed.
