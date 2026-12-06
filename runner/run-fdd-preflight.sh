#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  run-fdd-preflight.sh <adapter-path> [options]

Options:
  --core-root <path>       fdd-skills-core root (default: script parent)
  --workspace-root <path>  workspace root (default: current directory)
  --format <env|json>      output format from path_resolution (default: env)
  --env-file <path>        write env output to file (only for --format env)
  --strict-env             fail if required env vars are missing in preflight
  --template-mode          skip path existence checks in preflight
  -h, --help               show this help

Examples:
  ./runner/run-fdd-preflight.sh .github/fdd-adapter.yaml
  eval "$(./runner/run-fdd-preflight.sh .github/fdd-adapter.yaml --workspace-root "$PWD")"
  ./runner/run-fdd-preflight.sh .github/fdd-adapter.yaml --env-file .fdd.env
EOF
}

if [[ $# -lt 1 ]]; then
  usage
  exit 1
fi

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi

ADAPTER_PATH="$1"
shift

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CORE_ROOT_DEFAULT="$(cd "$SCRIPT_DIR/.." && pwd)"

CORE_ROOT="$CORE_ROOT_DEFAULT"
WORKSPACE_ROOT="$PWD"
OUTPUT_FORMAT="env"
ENV_FILE=""
STRICT_ENV=0
TEMPLATE_MODE=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --core-root)
      CORE_ROOT="$2"
      shift 2
      ;;
    --workspace-root)
      WORKSPACE_ROOT="$2"
      shift 2
      ;;
    --format)
      OUTPUT_FORMAT="$2"
      shift 2
      ;;
    --env-file)
      ENV_FILE="$2"
      shift 2
      ;;
    --strict-env)
      STRICT_ENV=1
      shift
      ;;
    --template-mode)
      TEMPLATE_MODE=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [[ "$OUTPUT_FORMAT" != "env" && "$OUTPUT_FORMAT" != "json" ]]; then
  echo "Invalid --format: $OUTPUT_FORMAT (expected env or json)" >&2
  exit 1
fi

if [[ ! -f "$CORE_ROOT/runner/preflight.py" ]]; then
  echo "Missing preflight script: $CORE_ROOT/runner/preflight.py" >&2
  exit 1
fi

if [[ ! -f "$CORE_ROOT/runner/path_resolution.py" ]]; then
  echo "Missing path-resolution script: $CORE_ROOT/runner/path_resolution.py" >&2
  exit 1
fi

PYTHON_BIN="python3"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  echo "python3 not found in PATH" >&2
  exit 1
fi

preflight_cmd=(
  "$PYTHON_BIN" "$CORE_ROOT/runner/preflight.py"
  --adapter "$ADAPTER_PATH"
  --core-root "$CORE_ROOT"
  --workspace-root "$WORKSPACE_ROOT"
)

if [[ $STRICT_ENV -eq 1 ]]; then
  preflight_cmd+=(--strict-env)
fi

if [[ $TEMPLATE_MODE -eq 1 ]]; then
  preflight_cmd+=(--template-mode)
fi

"${preflight_cmd[@]}" >&2

resolution_output="$($PYTHON_BIN "$CORE_ROOT/runner/path_resolution.py" \
  --adapter "$ADAPTER_PATH" \
  --workspace-root "$WORKSPACE_ROOT" \
  --format "$OUTPUT_FORMAT")"

if [[ -n "$ENV_FILE" ]]; then
  if [[ "$OUTPUT_FORMAT" != "env" ]]; then
    echo "--env-file is only supported when --format env" >&2
    exit 1
  fi
  printf '%s\n' "$resolution_output" > "$ENV_FILE"
  echo "[OK] wrote env exports to: $ENV_FILE" >&2
fi

printf '%s\n' "$resolution_output"
