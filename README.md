# fdd-skills-core

**讓 AI 學會 Sprint。**  
Portable FDD skill pack focused on reducing path coupling risk.

## Principles
- Adapter-first path resolution.
- No hardcoded absolute project paths.
- Executable preflight checks before command execution.
- XML naming v1 consistency.

## Structure
- `skills/`: core FDD skill templates.
- `prompts/`: reusable prompt templates.
- `adapters/`: adapter interface schema and examples.
- `spec/`: naming and artifact conventions.
- `runner/`: preflight and path-resolution contracts.
- `docs/`: integration and variable contracts.

## Quick Start

### A. Out-of-the-Box (runtime requires `.github/skills`)
1. Get the repository.
	- Clone:
	  - `git clone https://github.com/sense-info/fdd-skills.git`
	- Or download ZIP from:
	  - `https://github.com/sense-info/fdd-skills`
2. Enter your target project root (the project where you want to install skills).
	- `cd /path/to/your-project`
3. Create runtime folders if missing.
	- `mkdir -p .github/skills .github/prompts .github`
4. Copy core skill templates into `.github/skills`.
	- `cp -R /path/to/fdd-skills/skills/* .github/skills/`
5. Copy prompt templates into `.github/prompts`.
	- `cp -R /path/to/fdd-skills/prompts/* .github/prompts/`
6. Install adapter config for this project.
	- `cp /path/to/fdd-skills/adapters/examples/adapter.generic.yaml .github/fdd-adapter.yaml`
	- If your project is Docker-first, start from `adapter.docker-f3cms.yaml` and adjust values.
7. Validate adapter against schema before first run.
	- Schema path: `/path/to/fdd-skills/adapters/interface/adapter.schema.json`
	- Validate with your preferred JSON Schema tool (or CI step).
8. Configure your command wrapper/runtime to inject adapter variables.
	- Required variable contract: `docs/variable-contract.md`.
9. Run preflight before each FDD command.
	- Command:
	  - `python /path/to/fdd-skills/runner/preflight.py --adapter .github/fdd-adapter.yaml --core-root /path/to/fdd-skills --workspace-root "$PWD"`
	- Preflight rules: `runner/preflight.md`.

### B. Development Mode (work on core directly)
1. Clone the repository.
	- `git clone https://github.com/sense-info/fdd-skills.git`
2. Work inside the repository directly.
	- `cd fdd-skills`
3. Create or update adapter config in `adapters/examples/` (or your own local adapter file).
4. Validate adapter with `adapters/interface/adapter.schema.json` after each adapter change.
5. Keep skill/prompt files adapter-driven (no hardcoded absolute paths).
6. Run preflight after changes to `skills/`, `prompts/`, `spec/`, or adapter schema.

## macOS/Linux One-Command Install Example

Use this when installing Out-of-the-Box into an existing project.

```bash
# Required inputs:
# - TARGET_PROJECT: absolute path to your target project root
# - FDD_SKILLS_REPO: defaults to official repository URL

TARGET_PROJECT="/path/to/your-project"
FDD_SKILLS_REPO="https://github.com/sense-info/fdd-skills.git"

set -euo pipefail

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

git clone "$FDD_SKILLS_REPO" "$TMP_DIR/fdd-skills"

mkdir -p "$TARGET_PROJECT/.github/skills" "$TARGET_PROJECT/.github/prompts"

cp -R "$TMP_DIR/fdd-skills/skills/." "$TARGET_PROJECT/.github/skills/"
cp -R "$TMP_DIR/fdd-skills/prompts/." "$TARGET_PROJECT/.github/prompts/"
cp "$TMP_DIR/fdd-skills/adapters/examples/adapter.generic.yaml" \
  "$TARGET_PROJECT/.github/fdd-adapter.yaml"

echo "Installed fdd-skills into: $TARGET_PROJECT"
echo "Next steps:"
echo "1) Edit $TARGET_PROJECT/.github/fdd-adapter.yaml"
echo "2) Validate adapter using: $TMP_DIR/fdd-skills/adapters/interface/adapter.schema.json"
echo "3) Run preflight rules from: $TMP_DIR/fdd-skills/runner/preflight.md"
```

## macOS/Linux One-Command Install (No Git: curl + unzip)

Use this variant when `git` is unavailable.

```bash
# Required inputs:
# - TARGET_PROJECT: absolute path to your target project root
# - FDD_SKILLS_ZIP_URL: GitHub default branch archive

TARGET_PROJECT="/path/to/your-project"
FDD_SKILLS_ZIP_URL="https://github.com/sense-info/fdd-skills/archive/refs/heads/main.zip"

set -euo pipefail

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

curl -fL "$FDD_SKILLS_ZIP_URL" -o "$TMP_DIR/fdd-skills.zip"
unzip -q "$TMP_DIR/fdd-skills.zip" -d "$TMP_DIR"

SRC_DIR="$(find "$TMP_DIR" -maxdepth 1 -type d -name 'fdd-skills-*' | head -n 1)"
if [[ -z "$SRC_DIR" ]]; then
	echo "ERROR: cannot locate extracted fdd-skills directory"
	exit 1
fi

mkdir -p "$TARGET_PROJECT/.github/skills" "$TARGET_PROJECT/.github/prompts"

cp -R "$SRC_DIR/skills/." "$TARGET_PROJECT/.github/skills/"
cp -R "$SRC_DIR/prompts/." "$TARGET_PROJECT/.github/prompts/"
cp "$SRC_DIR/adapters/examples/adapter.generic.yaml" \
	"$TARGET_PROJECT/.github/fdd-adapter.yaml"

echo "Installed fdd-skills into: $TARGET_PROJECT"
echo "Next steps:"
echo "1) Edit $TARGET_PROJECT/.github/fdd-adapter.yaml"
echo "2) Validate adapter using: $SRC_DIR/adapters/interface/adapter.schema.json"
echo "3) Run preflight rules from: $SRC_DIR/runner/preflight.md"
```

## Runtime Variable Injection Reference

### Thin Wrapper (recommended)

```bash
FDD_CORE_ROOT="/path/to/fdd-skills"

# Print export lines (preflight + path resolution in one command)
"$FDD_CORE_ROOT/runner/run-fdd-preflight.sh" .github/fdd-adapter.yaml \
	--workspace-root "$PWD"

# Apply exports into current shell
eval "$("$FDD_CORE_ROOT/runner/run-fdd-preflight.sh" .github/fdd-adapter.yaml --workspace-root "$PWD")"

# CI-friendly output file
"$FDD_CORE_ROOT/runner/run-fdd-preflight.sh" .github/fdd-adapter.yaml \
	--workspace-root "$PWD" \
	--env-file .fdd.env
```

### Shell Reference (local runtime wrapper)

```bash
ADAPTER_PATH=".github/fdd-adapter.yaml"
FDD_CORE_ROOT="/path/to/fdd-skills"

python "$FDD_CORE_ROOT/runner/preflight.py" \
	--adapter "$ADAPTER_PATH" \
	--core-root "$FDD_CORE_ROOT" \
	--workspace-root "$PWD"

eval "$(python "$FDD_CORE_ROOT/runner/path_resolution.py" \
	--adapter "$ADAPTER_PATH" \
	--workspace-root "$PWD" \
	--format env)"

export FDD_SPEC_ROOT="$FDD_WORKSPACE_ROOT/document/spec"
export FDD_CURRENT_SPEC_FILE="$FDD_SPEC_ROOT/.current-spec.xml"
export FDD_FLOW_LLM="$FDD_WORKSPACE_ROOT/document/flow.llm.md"
export FDD_FLOW_FULL="$FDD_WORKSPACE_ROOT/document/flow.md"
```

### GitHub Actions Reference (CI runtime)

```yaml
- name: Install runtime dependencies
	run: |
		python -m pip install --upgrade pip
		pip install pyyaml jsonschema

- name: Preflight
	run: |
		python Skills/fdd-skills-core/runner/preflight.py \
			--adapter .github/fdd-adapter.yaml \
			--core-root Skills/fdd-skills-core \
			--workspace-root "$GITHUB_WORKSPACE"

- name: Inject FDD vars
	run: |
		python Skills/fdd-skills-core/runner/path_resolution.py \
			--adapter .github/fdd-adapter.yaml \
			--workspace-root "$GITHUB_WORKSPACE" \
			--format env > /tmp/fdd_env.sh
		cat /tmp/fdd_env.sh >> "$GITHUB_ENV"
```

## Minimal E2E Example

- End-to-end sample (Focus -> Sprint -> Commit dry-run): `docs/e2e-minimal.md`
- Sample XML input set: `examples/e2e/document/spec/SampleFeature/`
