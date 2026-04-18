# DevMode_OPUS47

A local MCP server (`dev`) that restores Opus 4.6's "read between the lines" behaviour when working with Opus 4.7.

## The problem this solves

Opus 4.7 is a stronger coder and a more reliable agent, but it follows instructions more literally. It no longer silently generalises, infers unstated requirements, or expands scope the way 4.6 did. For **production** work this is a feature — prompts become contracts, scope doesn't creep, tool calls don't go rogue. For **development and exploration** — where you want the model to surface adjacent issues, think like a senior engineer, and volunteer what you should have asked — the literal posture gets in the way.

The `dev` MCP wraps your prompts in framing that explicitly *invites* the broader interpretation that 4.6 gave for free:

- Role framing (senior engineer / architect / consultant)
- Explicit permission to generalise and flag unstated issues
- Reframing closed tasks ("fix this") as open-ended ones ("review and improve, starting with this")
- Encouraging xhigh-style reasoning posture

Use this MCP for **development activities**. Leave it off for production / user-facing generation where literal is what you want.

## Quick start

```bash
git clone <this-repo> DevMode_OPUS47
cd DevMode_OPUS47

# 1. Create the venv and install the MCP (editable)
bash scripts/install.sh

# 2. Wire it into Claude Desktop (cross-platform, idempotent)
.venv/bin/python scripts/install_claude_config.py

# 3. Fully quit and relaunch Claude Desktop.
```

That's it. You should now see `dev` in your MCP list and `/dev_broaden`, `/dev_senior_review`, `/dev_architect`, `/dev_explore`, `/dev_debug`, `/dev_open_ended` in the slash-command menu.

### Platforms

- **macOS** — `scripts/install.sh` plus `scripts/install_claude_config.py` covers the whole flow.
- **Windows / Linux** — create the venv manually (`python -m venv .venv` → activate → `pip install -e mcp_dev`), then run `scripts/install_claude_config.py`. It detects your platform and writes to the correct config path.

## Two usage patterns

**Persistent dev mode (recommended):** ask Claude to call the `dev` MCP's `get_system_prompt` tool, paste the returned text into your project's system prompt. Every request in that project now inherits the broader posture — no per-request overhead.

**Per-request:** use `/dev_senior_review`, `/dev_architect` etc. for one-off prompts without touching project settings.

## Project structure

```
DevMode_OPUS47/
├── mcp_dev/              # The `dev` MCP server (FastMCP)
│   ├── src/
│   │   ├── server.py           # Tools + resources + prompts
│   │   ├── prompt_templates.py # 6 broadening wrappers + system prompt
│   │   ├── modes.py            # Mode metadata
│   │   └── config.py
│   └── pyproject.toml
├── prompts/              # Standalone copies of each mode's system prompt
├── examples/             # Before/after examples of prompt transformation
├── config/               # Example Claude Desktop / Claude Code configs
├── docs/
│   ├── RATIONALE.md            # Why each lever, tied back to Opus 4.7 behaviour
│   └── USAGE.md                # Persistent vs per-request patterns
├── scripts/
│   ├── install.sh              # venv + editable install (macOS/Linux)
│   └── install_claude_config.py # Merge `dev` into Claude Desktop config (cross-platform)
└── tests/
```

## The six dev modes

| Mode | When to use |
|------|-------------|
| `broaden` | General-purpose — when no other mode fits more specifically |
| `senior_review` | Code / PR review. Reviews end-to-end, not just the line you flagged |
| `architect` | Design / architecture. Options, trade-offs, questioning the framing |
| `explore` | "Help me understand this space." Maps territory, volunteers angles |
| `debug_holistic` | Debugging. Fixes the class of bug, not just the instance |
| `open_ended` | Closed tasks you also want commentary on (populating a file, generating boilerplate) |

See `docs/RATIONALE.md` for the prompting levers each mode applies and why, and `examples/before_after.md` for raw-prompt → wrapped-prompt examples.

## Requirements

- Python 3.10+
- An Opus 4.7–capable Claude client (Claude Desktop, Claude Code, or anything that speaks MCP)

## License

MIT — see `LICENSE`.
