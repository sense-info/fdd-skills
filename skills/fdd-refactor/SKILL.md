---
name: fdd-refactor
description: "Adapter-driven bounded refactor under FDD stage constraints."
---
Use adapter-injected variables only.

Rules:
1. Confirm stage from `${FDD_HISTORY_HOT}` before refactor.
2. Refactor only when drift is stage-blocking.
3. Keep path operations inside adapter guards.
4. Keep history handoff compatible with v1 naming (`next`).
5. Validate with adapter command map.
