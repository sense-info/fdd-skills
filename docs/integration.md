# Integration Guide

讓 AI 學會 Sprint：以可攜式、可驗證的方式整合 FDD skills。

## Goal
Integrate FDD skills without hardcoded project paths.

## Steps
1. Copy `Skills/fdd-skills-core` into your workspace or consume it as a submodule.
2. Create one adapter config from `adapters/examples/`.
3. Ensure runner preflight passes before running any FDD skill.
4. Configure your command wrapper to inject variables from adapter config.

## Required Variables
- `FDD_WORKSPACE_ROOT`
- `FDD_SPEC_ROOT`
- `FDD_CURRENT_SPEC_FILE`
- `FDD_FLOW_LLM`
- `FDD_FLOW_FULL`
- `FDD_HISTORY_HOT`
- `FDD_PLAN_FILE`
- `FDD_CHECK_FILE`

## Non-Goals
- No hardcoded absolute paths in skill files.
- No automatic fallback guessing for missing paths.
