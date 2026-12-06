#!/usr/bin/env python3
import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

try:
    import yaml  # type: ignore
except Exception:
    yaml = None

try:
    from jsonschema import validate  # type: ignore
    from jsonschema.exceptions import ValidationError  # type: ignore
except Exception:
    validate = None
    ValidationError = Exception

ERRORS = {
    "ADAPTER_INVALID": 2,
    "PATH_NOT_ALLOWED": 3,
    "SPEC_POINTER_MISSING": 4,
    "SPEC_TARGET_UNRESOLVED": 6,
    "NAMING_VERSION_MISMATCH": 7,
    "PREFLIGHT_FAILED": 5,
}

REQ_ENV_VARS = [
    "FDD_WORKSPACE_ROOT",
    "FDD_SPEC_ROOT",
    "FDD_CURRENT_SPEC_FILE",
    "FDD_FLOW_LLM",
    "FDD_FLOW_FULL",
    "FDD_HISTORY_HOT",
    "FDD_PLAN_FILE",
    "FDD_CHECK_FILE",
]

ABSOLUTE_PATH_PATTERNS = [
    re.compile(r"(?<![A-Za-z0-9+.-])/(?![/{])(?:[^/\s\"'`<>|]+/)+[^/\s\"'`<>|]+"),
    re.compile(r"\b[A-Za-z]:\\(?:[^\\\s\"'`<>|]+\\)+[^\\\s\"'`<>|]+"),
]


def fail(code: str, message: str) -> None:
    print(f"[{code}] {message}", file=sys.stderr)
    sys.exit(ERRORS.get(code, 1))


def load_adapter(path: Path):
    if not path.exists():
        fail("ADAPTER_INVALID", f"adapter not found: {path}")
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)
    if yaml is None:
        fail("ADAPTER_INVALID", "PyYAML is required for YAML adapter files (pip install pyyaml)")
    return yaml.safe_load(text)


def normalize_prefix(prefix: str) -> str:
    return prefix.strip().lstrip("./").rstrip("/") + "/"


def is_allowed_rel(rel_path: str, prefixes):
    rel = rel_path.strip().lstrip("./")
    if rel == "":
        return True
    rel_slash = rel + ("" if rel.endswith("/") else "/")
    for p in prefixes:
        np = normalize_prefix(p)
        if rel_slash.startswith(np):
            return True
    return False


def rel_from(root: Path, child: Path) -> str:
    return child.resolve().relative_to(root.resolve()).as_posix()


def scan_hardcoded_absolute_paths(core_root: Path):
    template_files = sorted((core_root / "skills").glob("**/SKILL.md"))
    template_files.extend(sorted((core_root / "prompts").glob("**/*.prompt.md")))
    findings = []

    for file_path in template_files:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        for line_num, line in enumerate(lines, start=1):
            stripped = line.strip()
            if stripped.startswith("http://") or stripped.startswith("https://"):
                continue
            for pattern in ABSOLUTE_PATH_PATTERNS:
                match = pattern.search(line)
                if match:
                    findings.append(f"{file_path}:{line_num}: {match.group(0)}")
                    break

    return findings


def resolve_target_path(current_spec_file: Path, workspace_root: Path, allowed_prefixes):
    try:
        tree = ET.parse(current_spec_file)
    except ET.ParseError as exc:
        fail("SPEC_TARGET_UNRESOLVED", f"cannot parse current spec pointer: {exc}")

    root = tree.getroot()
    target_node = root.find("target_path")
    target_rel = (target_node.text or "").strip() if target_node is not None else ""
    if not target_rel:
        fail("SPEC_TARGET_UNRESOLVED", "missing target_path in current spec pointer")

    target_abs = (workspace_root / target_rel).resolve()
    try:
        target_norm = rel_from(workspace_root, target_abs)
    except Exception:
        fail("PATH_NOT_ALLOWED", f"target path resolves outside workspace: {target_abs}")

    if not is_allowed_rel(target_norm, allowed_prefixes):
        fail("PATH_NOT_ALLOWED", f"target path not under allowed prefixes: {target_norm}")

    if not target_abs.exists():
        fail("SPEC_TARGET_UNRESOLVED", f"target path missing: {target_abs}")


def main():
    parser = argparse.ArgumentParser(description="FDD preflight checker")
    parser.add_argument("--adapter", required=True, help="adapter yaml/json path")
    parser.add_argument("--core-root", default=".", help="fdd-skills-core root path")
    parser.add_argument("--workspace-root", default=".", help="target workspace root")
    parser.add_argument("--template-mode", action="store_true", help="skip path existence checks")
    parser.add_argument("--strict-env", action="store_true", help="fail when required env vars are missing")
    args = parser.parse_args()

    adapter_path = Path(args.adapter)
    core_root = Path(args.core_root).resolve()
    workspace_root = Path(args.workspace_root).resolve()

    adapter = load_adapter(adapter_path)

    schema_path = core_root / "adapters" / "interface" / "adapter.schema.json"
    if not schema_path.exists():
        fail("ADAPTER_INVALID", f"schema not found: {schema_path}")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    if validate is None:
        fail("ADAPTER_INVALID", "jsonschema is required (pip install jsonschema)")
    try:
        validate(instance=adapter, schema=schema)
    except ValidationError as exc:
        fail("ADAPTER_INVALID", f"schema validation failed: {exc.message}")

    paths = adapter["paths"]
    naming = adapter["naming"]
    guards = adapter["guards"]
    allowed_prefixes = guards["allowed_path_prefixes"]

    if not guards["require_preflight_pass"]:
        fail("PREFLIGHT_FAILED", "guards.require_preflight_pass must be true")

    if not guards["forbid_absolute_paths"]:
        fail("PREFLIGHT_FAILED", "guards.forbid_absolute_paths must be true")

    naming_version = naming["xml_naming_version"]
    naming_spec = core_root / "spec" / f"xml_naming_{naming_version}.md"
    if naming_version != "v1" or not naming_spec.exists():
        fail(
            "NAMING_VERSION_MISMATCH",
            f"unsupported or missing naming spec for version '{naming_version}'",
        )

    adapter_workspace = Path(paths["workspace_root"])
    if adapter_workspace.is_absolute():
        resolved_workspace = adapter_workspace
    else:
        resolved_workspace = (workspace_root / adapter_workspace).resolve()

    def to_abs(path_value: str) -> Path:
        p = Path(path_value)
        return p if p.is_absolute() else (resolved_workspace / p).resolve()

    key_paths = {
        "spec_root": to_abs(paths["spec_root"]),
        "current_spec_file": to_abs(paths["current_spec_file"]),
        "flow_llm_file": to_abs(paths["flow_llm_file"]),
        "flow_full_file": to_abs(paths["flow_full_file"]),
    }

    for k, p in key_paths.items():
        try:
            rel = rel_from(resolved_workspace, p)
        except Exception:
            fail("PATH_NOT_ALLOWED", f"{k} resolves outside workspace: {p}")
        if not is_allowed_rel(rel, allowed_prefixes):
            fail("PATH_NOT_ALLOWED", f"{k} not under allowed prefixes: {rel}")

    if not args.template_mode:
        for k, p in key_paths.items():
            if not p.exists():
                if k == "current_spec_file":
                    fail("SPEC_POINTER_MISSING", f"missing required file: {p}")
                fail("PREFLIGHT_FAILED", f"missing required path: {p}")

        resolve_target_path(key_paths["current_spec_file"], resolved_workspace, allowed_prefixes)

    absolute_path_findings = scan_hardcoded_absolute_paths(core_root)
    if absolute_path_findings:
        preview = "\n".join(absolute_path_findings[:10])
        more_count = len(absolute_path_findings) - 10
        suffix = f"\n... and {more_count} more" if more_count > 0 else ""
        fail(
            "PREFLIGHT_FAILED",
            "hardcoded absolute path literals found in templates:\n" + preview + suffix,
        )

    env_missing = [k for k in REQ_ENV_VARS if not os.environ.get(k)]
    if env_missing and args.strict_env:
        fail("PREFLIGHT_FAILED", f"missing required env vars: {', '.join(env_missing)}")

    print("[OK] adapter schema validated")
    print(f"[OK] workspace: {resolved_workspace}")
    print(f"[OK] naming version supported: {naming_version}")
    print("[OK] path prefix guard passed")
    print("[OK] no hardcoded absolute path literals in templates")
    if env_missing:
        print(f"[WARN] missing env vars (non-strict): {', '.join(env_missing)}")
    else:
        print("[OK] required env vars present")


if __name__ == "__main__":
    main()
