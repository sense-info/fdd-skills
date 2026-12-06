# XML Naming Mapping v1

讓 AI 學會 Sprint：以統一命名降低跨階段溝通與執行成本。

Scope: `history.xml`, `plan.xml`, `check.xml`.

## history.xml
- `source_archive` -> `src`
- `completed_summary` -> `done`
- `current_stage` -> `stage`
- `blockers` -> `blk`
- `next_steps` -> `next`
- `type="cycle_summary"` -> `type="cs"`

## plan.xml
- `spec_plan` -> `plan`
- `metadata` -> `meta`
- `spec_pointer` -> `spec`
- `idea_reference` -> `idea`
- `updated_at` -> `upd`
- `framework` -> `fw`
- `stages` -> `stgs`
- `stage` -> `stg`
- `task` -> `tsk`
- `acceptance` -> `acc`
- `fallback` -> `fb`

## check.xml
- `spec_acceptance_suite` -> `check`
- `metadata` -> `meta`
- `spec_pointer` -> `spec`
- `idea_reference` -> `idea`
- `plan_reference` -> `plan`
- `last_verified_at` -> `ver`
- `framework` -> `fw`
- `scenarios` -> `scns`
- `scenario` -> `scn`
- `title` -> `ttl`
- `context_ref` -> `ctx`
- `given` -> `giv`
- `state` -> `st`
- `when` -> `whn`
- `action` -> `act`
- `then` -> `thn`
- `expected_outcome` -> `exp`
- `evidence` -> `evd`
- `verification_command` -> `cmd`
- `exit_code` -> `code`
- `execution_hash` -> `hash`
- `refactor_assessment` -> `ra`
- `convention_drift_detected` -> `drift`
- `priority_tier` -> `tier`
- `action_required` -> `req`
- `document_sync_checklist` -> `sync`
- `item` -> `it`

## No-Mix Rule
Old and v1 names must not coexist in the same file.
