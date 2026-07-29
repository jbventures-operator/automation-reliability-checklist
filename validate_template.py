#!/usr/bin/env python3
"""Validate the structure of an Automation Reliability Checklist JSON file."""
import json
import sys
from pathlib import Path

REQUIRED_TOP_LEVEL = {"schemaVersion", "title", "evidencePolicy", "checks"}
REQUIRED_CHECK = {"id", "category", "severity", "question", "evidence", "owner"}
ALLOWED_SEVERITIES = {"critical", "high", "medium", "low"}


def validate(document: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(document, dict):
        return ["document must be a JSON object"]
    missing = REQUIRED_TOP_LEVEL - set(document)
    if missing:
        errors.append("missing top-level keys: " + ", ".join(sorted(missing)))
    if document.get("schemaVersion") != 1:
        errors.append("schemaVersion must be 1")
    for key in ("title", "evidencePolicy"):
        if not isinstance(document.get(key), str) or not document.get(key).strip():
            errors.append(f"{key} must be a non-empty string")
    checks = document.get("checks")
    if not isinstance(checks, list) or not checks:
        errors.append("checks must be a non-empty list")
        return errors
    ids: set[str] = set()
    for index, check in enumerate(checks, start=1):
        prefix = f"checks[{index}]"
        if not isinstance(check, dict):
            errors.append(f"{prefix} must be an object")
            continue
        missing_check = REQUIRED_CHECK - set(check)
        if missing_check:
            errors.append(f"{prefix} missing keys: " + ", ".join(sorted(missing_check)))
        for key in REQUIRED_CHECK:
            if key in check and (not isinstance(check[key], str) or not check[key].strip()):
                errors.append(f"{prefix}.{key} must be a non-empty string")
        check_id = check.get("id")
        if isinstance(check_id, str) and check_id.strip():
            if check_id in ids:
                errors.append(f"duplicate check id: {check_id}")
            ids.add(check_id)
        if check.get("severity") not in ALLOWED_SEVERITIES:
            errors.append(f"{prefix}.severity must be one of: " + ", ".join(sorted(ALLOWED_SEVERITIES)))
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python validate_template.py <checklist.json>", file=sys.stderr)
        return 2
    try:
        document = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"invalid input: {exc}", file=sys.stderr)
        return 2
    errors = validate(document)
    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        return 1
    print("VALID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
