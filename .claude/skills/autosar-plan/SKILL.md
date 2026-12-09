---
name: autosar-plan
description: Plan an AUTOSAR model before any code is written. Turns a plain-language request (a system model with SWCs, ports, interfaces, data types and CAN or Ethernet networks, or an ECUC/BSW module configuration) into a validated plan JSON through a short dialogue, with every name checked against the autosarfactory API. Writes no code. Use when the user wants to model or configure AUTOSAR arxml, or types /autosar-plan.
argument-hint: <what to model, in plain language>
allowed-tools: Read, Write, AskUserQuestion, Bash(PYTHONPATH=./mcp_server python -m autosarfactory_mcp.cli:*), Bash(python -m autosarfactory_mcp.cli:*)
---

# /autosar-plan: AUTOSAR modelling planner

**Request:** $ARGUMENTS

The workflow lives in one file, and the autosarfactory MCP server serves the same file as
its `autosar-plan` prompt. The skill and the MCP prompt therefore can't drift apart.

1. Read `mcp_server/autosarfactory_mcp/workflow/prompts/autosar_plan.md`.
2. Follow it step by step, with the request above in place of `{{REQUEST}}`. If the
   request is empty, ask the user what they want to model.
3. Call the tools it names through the `autosarfactory` MCP server. `.mcp.json` registers
   it for this project, and in Claude Code its tools appear as `mcp__autosarfactory__<tool>`.
   If the server isn't connected, run the same tool from the repo root with
   `PYTHONPATH=./mcp_server python -m autosarfactory_mcp.cli <tool> '<json kwargs>'`. It
   runs in-process and prints the JSON the MCP tool would return.
4. Never use an API name, enum literal or ECUC definition path that a tool didn't return.
5. Stop at the approval step. Once the user approves the plan, suggest
   `/autosar-generate <path to the plan>`.
