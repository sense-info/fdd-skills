---
name: fdd-sprint
description: "Adapter-driven FDD sprint execution without hardcoded project paths."
---
Use adapter-injected variables only.

Required references:
- ${FDD_FLOW_LLM}
- ${FDD_FLOW_FULL}
- ${FDD_CURRENT_SPEC_FILE}
- ${FDD_HISTORY_HOT}
- ${FDD_PLAN_FILE}
- ${FDD_CHECK_FILE}
- `spec/xml_naming_v1.md`

Rules:
1. Never hardcode absolute paths.
2. Resolve target spec from `${FDD_CURRENT_SPEC_FILE}`.
3. Read `${FDD_HISTORY_HOT}` first, then `${FDD_PLAN_FILE}` and `${FDD_CHECK_FILE}`.
4. For history v1, use `next` tag in round handoff.
5. Stop immediately on path-guard or preflight failure.
