# Variable Contract

讓 AI 學會 Sprint：以一致的變數契約確保每次執行都可重現。

## Path Variables
- `FDD_WORKSPACE_ROOT`: workspace root directory.
- `FDD_SPEC_ROOT`: spec root directory.
- `FDD_CURRENT_SPEC_FILE`: current spec pointer file.
- `FDD_FLOW_LLM`: low-token FDD flow reference file.
- `FDD_FLOW_FULL`: full FDD flow reference file.

## Resolved Target Variables
- `FDD_TARGET_PATH`: resolved spec folder path from current spec pointer.
- `FDD_HISTORY_HOT`: `${FDD_TARGET_PATH}/history.xml`.
- `FDD_PLAN_FILE`: `${FDD_TARGET_PATH}/plan.xml`.
- `FDD_CHECK_FILE`: `${FDD_TARGET_PATH}/check.xml`.

## Runtime Rules
- If any required variable is missing, fail fast.
- If resolved target path is missing, fail fast.
- If a path is outside allowed prefixes, fail fast.
