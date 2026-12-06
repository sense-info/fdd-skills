#!/usr/bin/env python3
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

try:
    import yaml  # type: ignore
except Exception:
    yaml = None


def fail(message: str) -> None:
    print(f"[PATH_RESOLUTION_ERROR] {message}", file=sys.stderr)
    sys.exit(1)


def load_adapter(path: Path):
    if not path.exists():
        fail(f"adapter not found: {path}")
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)
    if yaml is None:
        fail("PyYAML is required for YAML adapter files (pip install pyyaml)")
    return yaml.safe_load(text)


def normalize_prefix(prefix: str) -> str:
    return prefix.strip().lstrip("./").rstrip("/") + "/"


def is_allowed(rel_path: str, prefixes):
    rel = rel_path.strip().lstrip("./")
    rel_slash = rel + ("" if rel.endswith("/") else "/")
    for p in prefixes:
        if rel_slash.startswith(normalize_prefix(p)):
            return True
    return False


def main():
    parser = argparse.ArgumentParser(description="Resolve target spec paths from current-spec pointer")
    parser.add_argument("--adapter", required=True, help="adapter yaml/json path")
    parser.add_argument("--workspace-root", default=".", help="target workspace root")
    parser.add_argument("--format", choices=["env", "json"], default="env")
    args = parser.parse_args()

    adapter = load_adapter(Path(args.adapter))
    workspace_root = Path(args.workspace_root).resolve()
    paths = adapter["paths"]
    guards = adapter["guards"]
    allowed_prefixes = guards["allowed_path_prefixes"]

    adapter_workspace = Path(paths["workspace_root"])
    if adapter_workspace.is_absolute():
        resolved_workspace = adapter_workspace
    else:
        resolved_workspace = (workspace_root / adapter_workspace).resolve()

    current_spec = Path(paths["current_spec_file"])
    if not current_spec.is_absolute():
        current_spec = (resolved_workspace / current_spec).resolve()
    if not current_spec.exists():
        fail(f"current spec pointer missing: {current_spec}")

    tree = ET.parse(current_spec)
    root = tree.getroot()
    target_node = root.find("target_path")
    if target_node is None or not (target_node.text or "").strip():
        fail("missing target_path in current spec pointer")

    target_rel = (target_node.text or "").strip()
    target_abs = (resolved_workspace / target_rel).resolve()
    try:
        target_rel_norm = target_abs.relative_to(resolved_workspace).as_posix()
    except Exception:
        fail("target path resolves outside workspace")

    if not is_allowed(target_rel_norm, allowed_prefixes):
        fail(f"target path not under allowed prefixes: {target_rel_norm}")

    result = {
        "FDD_WORKSPACE_ROOT": str(resolved_workspace),
        "FDD_TARGET_PATH": str(target_abs),
        "FDD_HISTORY_HOT": str(target_abs / "history.xml"),
        "FDD_PLAN_FILE": str(target_abs / "plan.xml"),
        "FDD_CHECK_FILE": str(target_abs / "check.xml"),
    }

    if args.format == "json":
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return

    for k, v in result.items():
        print(f"export {k}='{v}'")


if __name__ == "__main__":
    main()
