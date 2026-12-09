# Examples

Each folder holds one request carried through the whole pipeline:

| File | Produced by |
|---|---|
| `*.plan.json` | the approved plan, in the format `/autosar-plan` writes (`get_plan_schema`) |
| `gen_*.py` | `render_script_draft`, then `check_generated_script` (passed with no errors or warnings) |
| `*.arxml` | running the script |
| `*.verify.json` | `verify_arxml`: the file loads and contains every element the plan creates |

| Example | Mode | Steps | Result |
|---|---|---|---|
| [`vehicle-speed-sr/`](vehicle-speed-sr/) | `system_new` | 12 | A `uint8` data type, the sender-receiver interface `SrIf_Speed` and the SWC `SpeedSender` with a P-port that provides it |
| [`os-config-ecuc/`](os-config-ecuc/) | `ecuc_defref_postprocess` | 22 | An Os configuration with a 10 ms task, every mandatory `OsOS` option, the OS hooks and a default application mode. With no Os definition arxml available, the 20 `DEFINITION-REF`s are patched into the file after `AF.save()` |

The ECUC plan shows the validator at work. The first draft of step S16 created the
`OsHooks` container with `new_Container`. `validate_plan(fix=True)` corrected it to
`new_SubContainer`, the method a container nested in another container needs.

Regenerate an example from the repo root:

```bash
export PYTHONPATH=./mcp_server
python -m autosarfactory_mcp.cli render_script_draft \
  '{"plan": "examples/vehicle-speed-sr/vehicle_speed.plan.json", "draft_path": "examples/vehicle-speed-sr/gen_vehicle_speed.py"}'
python examples/vehicle-speed-sr/gen_vehicle_speed.py
python -m autosarfactory_mcp.cli verify_arxml \
  '{"arxml_path": "examples/vehicle-speed-sr/vehicle_speed.arxml", "plan": "examples/vehicle-speed-sr/vehicle_speed.plan.json"}'
```

The committed scripts differ from the raw tool output in one line: the `sys.path`
fallback points at the repo root relative to the script, not at the absolute path of the
machine that rendered it. `pytest mcp_server/tests` re-runs both examples on every push.
