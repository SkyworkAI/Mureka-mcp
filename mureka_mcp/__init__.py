"""Official Mureka MCP migration notice package."""

import sys

__version__ = "1.0.0"

MIGRATION_NOTICE = """\
Mureka MCP has migrated to the official hosted remote MCP server.

No local Python package (`uvx mureka-mcp`) and no `MUREKA_API_KEY` are required.
Connect your MCP client directly over Streamable HTTP with OAuth 2.1:

  Endpoint:   https://mcp.mureka.ai/mcp
  Docs:       https://github.com/Mureka-ai/mcp
  Registry:   ai.mureka/mureka

Quick setup examples:
  Claude Code:  claude mcp add --transport http mureka https://mcp.mureka.ai/mcp
  Codex CLI:    codex mcp add mureka --url https://mcp.mureka.ai/mcp
  ChatGPT / Claude / Cursor / VS Code: add remote URL https://mcp.mureka.ai/mcp
"""


def main() -> None:
    print(MIGRATION_NOTICE, file=sys.stderr)
    raise SystemExit(1)
