---
name: FDD Compress (Core)
description: Adapter-driven history rotation prompt using XML naming v1.
---

Context variables:
- ${FDD_CURRENT_SPEC_FILE}
- ${FDD_TARGET_PATH}
- ${FDD_HISTORY_HOT}

Execution requirements:
1. Resolve target spec from `${FDD_CURRENT_SPEC_FILE}`.
2. Rotate `${FDD_HISTORY_HOT}` forward-only to `history.<n>.xml`.
3. Create new hot file index 0 with `type="cs"`.
4. Use v1 tags only: `src`, `done`, `stage`, `blk`, `next`.
5. Fail if old and v1 tags are mixed.
