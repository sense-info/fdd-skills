# Path Resolution

讓 AI 學會 Sprint：以 adapter 驅動的路徑解析避免執行漂移。

## Inputs
- `FDD_CURRENT_SPEC_FILE`
- `FDD_SPEC_ROOT`

## Resolution Algorithm
1. Read `FDD_CURRENT_SPEC_FILE`.
2. Parse `target_path` from XML pointer.
3. Normalize against `FDD_WORKSPACE_ROOT`.
4. Verify path prefix is allowed.
5. Set:
   - `FDD_TARGET_PATH`
   - `FDD_HISTORY_HOT`
   - `FDD_PLAN_FILE`
   - `FDD_CHECK_FILE`

## Failure Behavior
- Never guess paths.
- Return an explicit error code and stop.
