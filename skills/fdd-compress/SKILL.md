---
name: fdd-compress
description: "Adapter-driven FDD history rotation with v1 naming."
---
Use adapter-injected variables only.

Rules:
1. Operate on `${FDD_HISTORY_HOT}` and `history.<n>.xml` under `${FDD_TARGET_PATH}`.
2. New hot file index 0 must be `type="cs"`.
3. Use v1 tags: `src`, `done`, `stage`, `blk`, `next`.
4. Never modify existing archive files.
5. Never mix old and v1 names in the same file.
