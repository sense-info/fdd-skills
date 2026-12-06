---
name: fdd-focus
description: "Adapter-driven spec focus switch with safe path resolution."
---
Use adapter-injected variables only.

Rules:
1. Resolve spec under `${FDD_SPEC_ROOT}`.
2. Update pointer at `${FDD_CURRENT_SPEC_FILE}` only after target exists.
3. Read `${FDD_HISTORY_HOT}` then `${FDD_PLAN_FILE}` and `${FDD_CHECK_FILE}`.
4. Enforce XML naming version from adapter (`v1`).
5. Never infer paths outside adapter guards.
