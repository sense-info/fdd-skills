# Changelog

## 0.4.0
- Added executable preflight and path resolution tooling:
  - `runner/preflight.py`
  - `runner/path_resolution.py`
  - `runner/run-fdd-preflight.sh`
- Added template lint utility:
  - `runner/lint_skills.py`
- Added CI validation workflow:
  - `.github/workflows/ci.yml`
- Added minimal E2E sample and guide:
  - `examples/e2e/`
  - `docs/e2e-minimal.md`
- Expanded preflight implementation to match documented checks:
  - naming version support verification
  - current spec target-path resolution checks
  - hardcoded absolute path literal scan in skills/prompts templates

## 0.3.0
- Initial scaffold for fdd-skills-core.
- Added adapter interface schema and examples.
- Added FDD skill templates with adapter-driven path resolution.
- Added XML naming v1 reference.
