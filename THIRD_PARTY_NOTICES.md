# Third-party notices

This repository includes code and data from
[autosarfactory](https://github.com/girishchandranc/autosarfactory) by Girish Chandran,
used under the MIT License. All of it comes from commit `ede5741` of autosarfactory's
`MCP-skills` branch.

| Path | Origin |
|---|---|
| `autosarfactory/` | The autosarfactory library, vendored unchanged (without its Tk viewer). Its license is in `autosarfactory/LICENSE`. |
| `mcp_server/autosarfactory_mcp/server.py` | Started from autosarfactory's MCP server (the API and ECUC lookup tools). The plan/generate workflow tools and prompts were added by Karthik Krishnan. |
| `mcp_server/autosarfactory_mcp/db/`, `mcp_server/autosarfactory_mcp/ar_map/` | autosarfactory's API reference, ECUC parameter definitions and AUTOSAR element map. |
| `mcp_server/kb_builder/`, `mcp_server/paramDefDbBuilder/` | autosarfactory's knowledge-base and ECUC database builders. |

The workflow package (`mcp_server/autosarfactory_mcp/workflow/`), the offline CLI, the
tests, the eval harness and the Claude Code skills were written by Karthik Krishnan. The
same work is on autosarfactory's `MCP-skills` branch.

## autosarfactory license

```
MIT License

Copyright (c) Girish Chandran<girishchandran.tpm@gmail.com>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
