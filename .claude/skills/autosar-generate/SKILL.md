---
name: autosar-generate
description: Turn an approved /autosar-plan plan into a checked autosarfactory Python script, then, only with the user's permission, run it and verify the arxml it writes. Covers system models and ECUC configuration with or without an ECUC definition arxml. Use after /autosar-plan, or when the user types /autosar-generate.
argument-hint: [path/to/plan.json]
allowed-tools: Read, Write, Edit, AskUserQuestion, Bash(PYTHONPATH=./mcp_server python -m autosarfactory_mcp.cli:*), Bash(python -m autosarfactory_mcp.cli:*)
---

# /autosar-generate: AUTOSAR code generator

**Plan:** $ARGUMENTS

If no plan is given, use the most recent approved plan in this conversation. If there is
none, stop and suggest `/autosar-plan`.

The workflow lives in one file, and the autosarfactory MCP server serves the same file as
its `autosar-generate` prompt.

1. Read `mcp_server/autosarfactory_mcp/workflow/prompts/autosar_generate.md`.
2. Follow it step by step, with the plan above in place of `{{PLAN}}`.
3. Call the tools it names through the `autosarfactory` MCP server (`mcp__autosarfactory__<tool>`
   in Claude Code). If the server isn't connected, run the same tool from the repo root with
   `PYTHONPATH=./mcp_server python -m autosarfactory_mcp.cli <tool> '<json kwargs>'`.
4. Ask before running the generated script. For the `system_modify` mode, warn that the
   input arxml files are rewritten in place. After a run, always call `verify_arxml`.
