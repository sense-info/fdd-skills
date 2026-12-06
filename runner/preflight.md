# Preflight

讓 AI 學會 Sprint：先驗證，再執行。

Run before every FDD command.

## Checks
1. Adapter file validates against `adapters/interface/adapter.schema.json`.
2. Guard settings are active:
   - `guards.require_preflight_pass = true`
   - `guards.forbid_absolute_paths = true`
3. XML naming version in adapter is supported by loaded skills (`spec/xml_naming_<version>.md` exists).
4. Required paths exist (unless `--template-mode`):
   - `spec_root`
   - `current_spec_file`
   - `flow_llm_file`
   - `flow_full_file`
5. Current spec pointer resolves:
   - `.current-spec.xml` includes `target_path`
   - target path resolves inside workspace
   - target path is under `allowed_path_prefixes`
   - target path exists (unless `--template-mode`)
6. No hardcoded absolute path literals in:
   - `skills/**/SKILL.md`
   - `prompts/**/*.prompt.md`
7. Allowed path prefix guard is enforced for resolved adapter paths.

## Standard Error Codes
- `ADAPTER_INVALID`
- `PATH_NOT_ALLOWED`
- `SPEC_POINTER_MISSING`
- `SPEC_TARGET_UNRESOLVED`
- `NAMING_VERSION_MISMATCH`
- `PREFLIGHT_FAILED`
