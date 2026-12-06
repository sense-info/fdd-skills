---
name: fdd-retrospective
description: "Adapter-driven optimization/retrospective sync for FDD artifacts."
---
Use adapter-injected variables only.

Rules:
1. Confirm optimization readiness from `${FDD_HISTORY_HOT}`, `${FDD_PLAN_FILE}`, `${FDD_CHECK_FILE}`.
2. Sync shared docs without reopening implementation scope.
3. Enforce naming rules from `spec/xml_naming_v1.md`.
4. Block execution on preflight failure.
