# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 flxk1
"""The analyse-risks skill script: impact x likelihood, and no silent empty result."""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "analyse-risks" / "scripts" / "run.py"


def _run(payload):
    env = dict(os.environ, PYTHONPATH=str(ROOT / "src"), PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run([sys.executable, str(SCRIPT)], input=json.dumps(payload),
                          capture_output=True, text=True, env=env)


def test_documented_call_multiplies_impact_by_likelihood():
    proc = _run({"method": "expected_utility",
                 "payoffs": {"a": {"a": 8}, "b": {"b": 3}, "c": {"c": 6}},
                 "probabilities": {"a": 0.05, "b": 0.45, "c": 0.3}})
    assert proc.returncode == 0, proc.stderr
    result = json.loads(proc.stdout)["result"]
    assert result["ranking"] == ["c", "b", "a"]
    assert result["scores"] == {"a": 0.4, "b": 1.35, "c": 1.8}


def test_empty_ranking_is_an_error():
    proc = _run({"method": "expected_utility", "vectors": {"a": [8, 0.05]}})
    assert proc.returncode == 2 and "ranking is empty" in proc.stderr and not proc.stdout
