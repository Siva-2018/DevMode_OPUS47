# `dev` MCP server

Restores Opus 4.6's "read between the lines" behaviour on Opus 4.7 by wrapping
your dev-time prompts in framing that explicitly invites the broader
interpretation.

## Install

```bash
cd mcp_dev
pip install -e .
```

This installs a `dev-mcp` console script and a `src` package.

## Run

```bash
dev-mcp                  # after install
# or
python -m src.server     # from this directory
```

The server speaks MCP over stdio.

## Register with your client

### Claude Desktop

Add to `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS)
or the Windows equivalent:

```json
{
  "mcpServers": {
    "dev": {
      "command": "dev-mcp"
    }
  }
}
```

See `../config/claude_desktop_config.example.json` for a full example.

### Claude Code (CLI)

```bash
claude mcp add dev -- dev-mcp
```

## What you get

**Tools** (callable by the model):
- `wrap(prompt, mode)` — master tool; mode is one of `broaden`, `senior_review`, `architect`, `explore`, `debug_holistic`, `open_ended`
- `broaden_prompt`, `senior_review_prompt`, `architect_prompt`, `explore_prompt`, `debug_holistic_prompt`, `open_ended_prompt` — direct mode calls
- `list_modes()` — describes each mode
- `get_system_prompt()` — returns the reusable dev-mode system prompt

**Resources** (discoverable URIs):
- `prompt://dev-mode-system` — the reusable system prompt
- `prompt://modes` — index of all modes

**Prompts** (slash-commands in Claude Desktop):
- `/dev_broaden`, `/dev_senior_review`, `/dev_architect`, `/dev_explore`, `/dev_debug`, `/dev_open_ended`

## Two ways to use it

**Persistent (recommended):** call `get_system_prompt()` once, paste the result into your project's system prompt, and every request in that project inherits the broader posture automatically. Zero per-request overhead after that.

**Per-request:** invoke a mode slash-command or call `wrap()` on a specific prompt when you want broader interpretation for just that one request.
