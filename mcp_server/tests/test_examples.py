"""
The plans in examples/ must keep working end to end: they validate, the committed
script passes check_generated_script, running a freshly rendered script writes an
arxml, and verify_arxml finds every planned element in it.

Each plan is copied to tmp_path with its output paths redirected there, so the
committed files in examples/ are never rewritten by the test run.
"""

import json
import pathlib
import subprocess
import sys

import pytest

from conftest import REPO_ROOT

PLANS = sorted((REPO_ROOT / "examples").glob("*/*.plan.json"))


def _redirect(plan: dict, out_dir: pathlib.Path) -> dict:
    plan = json.loads(json.dumps(plan))
    for key in ("arxml", "script"):
        plan["output"][key] = str(out_dir / pathlib.Path(plan["output"][key]).name)
    return plan


def test_examples_exist():
    assert len(PLANS) >= 2, "examples/ should hold at least one system and one ECUC plan"


@pytest.mark.parametrize("plan_path", PLANS, ids=lambda p: p.parent.name)
def test_example_plan_runs_end_to_end(srv, tmp_path, plan_path):
    committed = json.loads(plan_path.read_text(encoding="utf-8"))

    # 1. The committed plan is valid as it stands (no auto-correction needed).
    res = srv.validate_plan(committed)
    assert res["valid"], res.get("errors")
    assert not res.get("corrections"), res.get("corrections")

    # 2. The committed script passes the static checks against this plan.
    script = (REPO_ROOT / committed["output"]["script"]).read_text(encoding="utf-8")
    check = srv.check_generated_script(script, committed)
    assert check["ok"], check.get("errors")

    # 3. A freshly rendered script runs and writes an arxml that verify_arxml accepts.
    plan = _redirect(committed, tmp_path)
    rendered = srv.render_script_draft(plan, draft_path=plan["output"]["script"])
    assert rendered["mode"] in ("system_new", "ecuc_defref_postprocess", "ecuc_with_defs", "system_modify")
    run = subprocess.run([sys.executable, plan["output"]["script"]], capture_output=True, text=True,
                         cwd=REPO_ROOT, timeout=300)
    assert run.returncode == 0, run.stderr[-2000:]

    verify = srv.verify_arxml(plan["output"]["arxml"], plan)
    assert verify["ok"], verify
    assert verify["missing_from_plan"] == []
