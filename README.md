# AUTOSAR Agent: plain English to verified ARXML

[![tests](https://github.com/ekarthikp/Autosafactory_genai/actions/workflows/tests.yml/badge.svg)](https://github.com/ekarthikp/Autosafactory_genai/actions/workflows/tests.yml)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![MCP](https://img.shields.io/badge/MCP-server-6f42c1)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

An MCP server and two Claude Code skills that turn an AUTOSAR modelling request in plain
English into a reviewed plan, a checked [autosarfactory](https://github.com/girishchandranc/autosarfactory)
script and a verified `.arxml` file.

```text
/autosar-plan Create an SWC SpeedSender that sends vehicle speed as uint8 over a sender-receiver interface
/autosar-generate examples/vehicle-speed-sr/vehicle_speed.plan.json
```

It works in Claude Code, GitHub Copilot, VS Code or any other MCP client. Without a client,
every tool also runs from an offline CLI.

## Why

Language models writing AUTOSAR code fail in predictable ways. They invent `new_*` methods,
quote enum literals, guess ECUC definition paths and save ECUC files in the wrong order.
This project takes the guessing out:

- **Grounded names.** Every class, method, enum literal and ECUC definition comes from a
  lookup against autosarfactory's API database (2,042 classes, 349 enums) or an ECUC
  parameter-definition database (112 modules).
- **Plan before code.** The agent writes a plan JSON first. `validate_plan` checks it
  against both databases and auto-corrects wrong names before any code exists.
- **Deterministic code.** The script is rendered from the plan, not improvised. One of four
  file workflows is chosen from the plan, then `check_generated_script` checks syntax, API
  names, enums and save order.
- **Human approval, twice.** The user approves the plan, and approves running the script.
  After the run, `verify_arxml` confirms that every planned element is in the file.

## How it works

```mermaid
flowchart TB
    subgraph PLAN ["/autosar-plan"]
        direction LR
        R(["Request in<br/>plain English"]) --> D["detect<br/>request type"] --> C["gather API and<br/>ECUC context"] --> J["write<br/>plan.json"] --> V["validate and<br/>auto-correct"] --> A1{"user<br/>approves"}
    end
    subgraph GEN ["/autosar-generate"]
        direction LR
        RS["render script<br/>from the plan"] --> CK["check syntax,<br/>API names, enums"] --> A2{"user approves<br/>the run"} --> X["python<br/>script.py"] --> VA["verify_arxml"] --> OUT([".arxml with every<br/>planned element"])
    end
    PLAN -- "approved plan.json" --> GEN
```

`/autosar-plan` classifies the request as a system model or an ECUC configuration, asks
3-5 clarifying questions, confirms the scope, gathers the exact API context in one call,
writes the plan, validates it and stops for approval. `/autosar-generate` re-validates the
plan, renders the script, checks it, asks before running it and verifies the output.

The generator picks one of four file workflows from the plan:

| Mode | When | File workflow |
|---|---|---|
| `system_new` | new system model | `AF.new_file(...)` → model → `AF.save()` |
| `system_modify` | change existing arxml | `AF.read(...)` → `AF.get_node(...)` → model → `AF.save()` |
| `ecuc_with_defs` | ECUC, definition arxml available | `AF.read(defs)` → values with `set_definition(...)` → `AF.save([output])` |
| `ecuc_defref_postprocess` | ECUC, no definition arxml | values → `AF.save([output])` → DEFINITION-REFs patched into the saved file |

## Quick start

```bash
git clone https://github.com/ekarthikp/Autosafactory_genai.git
cd Autosafactory_genai
pip install -r requirements.txt
claude
```

Claude Code loads the `autosarfactory` MCP server from [`.mcp.json`](.mcp.json) (approve
it when asked) and the two skills from [`.claude/skills/`](.claude/skills/). Then:

```text
/autosar-plan Configure an Os task Task_10ms with priority 5 and full-preemptive scheduling
```

**Other MCP clients.** Setup for VS Code, Copilot and HTTP transports is in
[`mcp_server/README.md`](mcp_server/README.md). There, the two workflows are the MCP
prompts `autosar-plan` and `autosar-generate`.

**No MCP client.** Every tool and both prompts run in-process:

```bash
export PYTHONPATH=./mcp_server
python -m autosarfactory_mcp.cli list
python -m autosarfactory_mcp.cli validate_plan '{"plan": "examples/os-config-ecuc/os_cfg.plan.json"}'
```

## Tools

| Group | Tools |
|---|---|
| Workflow | `detect_request_type`, `gather_modelling_context`, `get_plan_schema`, `validate_plan`, `render_script_draft`, `check_generated_script`, `verify_arxml` |
| API lookups | `find_creation_chain`, `find_creators_of`, `get_class`, `search_classes`, `get_enum`, `list_enums`, `get_system_element_map` |
| ECUC lookups | `list_ecuc_modules`, `get_ecuc_module`, `get_ecuc_container`, `get_ecuc_param_literals` |
| Templates and search | `new_file_script_template`, `read_file_script_template`, `search_autosar_knowledge` (needs an optional spec knowledge base) |

## Examples

[`examples/`](examples/) holds two requests carried through the whole pipeline: the plan,
the generated script, the arxml it wrote and the verification report.

- **[Vehicle speed sender](examples/vehicle-speed-sr/)** (`system_new`, 12 steps): a
  sender-receiver interface, its data type and an SWC with a P-port.
- **[Os configuration](examples/os-config-ecuc/)** (`ecuc_defref_postprocess`, 22 steps):
  a 10 ms task, every mandatory `OsOS` option, the OS hooks and a default application mode,
  with 20 DEFINITION-REFs patched in after save. While it was being planned,
  `validate_plan` corrected `new_Container` to `new_SubContainer` for a nested container.

## Tests and evals

- **Deterministic tests**: `python -m pytest mcp_server/tests` runs 47 tests. They cover
  every tool, both prompts, the offline CLI, the eval graders against a known-good run, and
  both examples end to end. CI runs them on every push and pull request.
- **Agent evals**: a real coding agent (Claude Code or GitHub Copilot CLI) works through 6
  eval tasks with the MCP server attached, and programmatic graders check the plans,
  scripts and arxml it produces. A baseline configuration runs the same tasks without the
  workflow. Run them locally with
  `python mcp_server/evals/run_agent_evals.py /tmp/evals --agent claude`, or from the
  Actions tab ([`agent-evals.yml`](.github/workflows/agent-evals.yml)). Details are in
  [`mcp_server/evals/README.md`](mcp_server/evals/README.md).

## Repository layout

```text
.claude/skills/            /autosar-plan and /autosar-generate (Claude Code skills)
.mcp.json                  registers the MCP server for Claude Code
mcp_server/
  autosarfactory_mcp/
    server.py              FastMCP server: 21 tools, 2 prompts
    cli.py                 offline CLI: any tool or prompt without an MCP client
    workflow/              detect, context, validate, render, check, verify + the prompts
    db/                    API reference and ECUC parameter definitions (JSON)
    ar_map/                AUTOSAR element map for 14 modelling use cases
  tests/                   deterministic tests
  evals/                   agent evals with fixtures and graders
examples/                  plans run end to end
autosarfactory/            the autosarfactory library, vendored at the version the API database matches
```

## History

Version 1 (November 2025 to March 2026) was a Streamlit app. It used RAG over the AUTOSAR
TPS specification and the library source, supported several LLM providers, and retried
failed scripts up to 10 times. Version 2 replaces retrieval with exact lookups and
validation, and moves the workflow into an MCP server and agent skills. The workflow now
runs inside the tools engineers already use. The version 1 code is kept on the
[`v1-streamlit-rag`](https://github.com/ekarthikp/Autosafactory_genai/tree/v1-streamlit-rag) branch.

## Credits

- [autosarfactory](https://github.com/girishchandranc/autosarfactory) and its original MCP
  server, API databases and element map: Girish Chandran, MIT License. See
  [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- The plan → generate workflow (prompts, validation, rendering, checks, verification), the
  offline CLI, the tests, the eval harness and the Claude Code skills:
  [Karthik Krishnan](https://www.linkedin.com/in/ekkp). This work is also on
  autosarfactory's `MCP-skills` branch.

## License

[MIT](LICENSE)
