# E2E Minimal Flow (Focus -> Sprint -> Commit)

讓 AI 學會 Sprint：用最小可跑流程驗證 Focus -> Sprint -> Commit。

This example demonstrates a full dry-run with sample XML under `examples/e2e/`.

## 1) Set Workspace and Adapter

```bash
export WORKSPACE_ROOT="$(pwd)/examples/e2e"
export ADAPTER_PATH="$(pwd)/adapters/examples/adapter.generic.yaml"
```

## 2) Run Preflight

```bash
python runner/preflight.py \
  --adapter "$ADAPTER_PATH" \
  --core-root . \
  --workspace-root "$WORKSPACE_ROOT"
```

Expected output:
- `[OK] adapter schema validated`
- `[OK] path prefix guard passed`

## 3) Resolve Target Files from Current Spec Pointer

```bash
python runner/path_resolution.py \
  --adapter "$ADAPTER_PATH" \
  --workspace-root "$WORKSPACE_ROOT" \
  --format env
```

Expected output includes:
- `export FDD_TARGET_PATH=.../examples/e2e/document/spec/SampleFeature`
- `export FDD_HISTORY_HOT=.../history.xml`

## 4) Inject Runtime Variables (Shell Example)

```bash
eval "$(python runner/path_resolution.py --adapter "$ADAPTER_PATH" --workspace-root "$WORKSPACE_ROOT" --format env)"
export FDD_SPEC_ROOT="$FDD_WORKSPACE_ROOT/document/spec"
export FDD_CURRENT_SPEC_FILE="$FDD_SPEC_ROOT/.current-spec.xml"
export FDD_FLOW_LLM="$FDD_WORKSPACE_ROOT/document/flow.llm.md"
export FDD_FLOW_FULL="$FDD_WORKSPACE_ROOT/document/flow.md"
```

## 5) Use Skills

- `fdd-focus`: reads `.current-spec.xml`, points to `SampleFeature`.
- `fdd-sprint`: reads `history.xml` -> `plan.xml` -> `check.xml`.
- `fdd-commit`: scopes commit based on resolved spec and changed files.

## Notes
- The sample is for flow verification, not business logic testing.
- Use your project adapter in real runs.
