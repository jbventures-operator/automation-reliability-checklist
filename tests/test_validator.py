#!/usr/bin/env python3
import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validator", ROOT / "validate_template.py")
validator = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(validator)

source = json.loads((ROOT / "automation-reliability.template.json").read_text(encoding="utf-8"))
assert validator.validate(source) == []

broken = copy.deepcopy(source)
broken["checks"][1]["id"] = broken["checks"][0]["id"]
errors = validator.validate(broken)
assert any("duplicate check id" in error for error in errors)

with tempfile.TemporaryDirectory() as directory:
    path = Path(directory) / "checklist.json"
    path.write_text(json.dumps(source), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(ROOT / "validate_template.py"), str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "VALID", result.stdout

print("validator tests passed")
