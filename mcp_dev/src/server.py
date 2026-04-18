"""
dev MCP server.

Exposes prompt-broadening tools, a reusable dev-mode system prompt as a
resource, and per-mode MCP Prompts (which appear in Claude Desktop's
slash-command menu).

Run with:
    python -m src.server
or, after `pip install -e .`:
    dev-mcp
"""

from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from .config import SERVER_NAME, TRACE_TAG
from .modes import MODES, describe_modes
from .prompt_templates import (
    DEV_MODE_SYSTEM_PROMPT,
    WRAPPERS,
    architect,
    broaden,
    debug_holistic,
    explore,
    open_ended,
    senior_review,
)

mcp = FastMCP(SERVER_NAME)


# ---------------------------------------------------------------------------
# TOOLS — callable from the model. Each takes a raw user prompt and returns
# the broadened version, which the model can then execute or forward.
# ---------------------------------------------------------------------------

def _tag(text: str) -> str:
    return text + TRACE_TAG if TRACE_TAG else text


@mcp.tool()
def wrap(prompt: str, mode: str = "broaden") -> str:
    """
    Wrap a raw dev request in a broader-interpretation frame.

    Use this for any development activity where you want Opus 4.6's
    read-between-the-lines behaviour restored. The returned string is a
    rewritten prompt — feed it back to the model (or use it directly) to
    get the exploratory posture.

    Args:
        prompt: The raw request you'd otherwise send.
        mode: One of: broaden, senior_review, architect, explore,
              debug_holistic, open_ended. Defaults to `broaden`.
    """
    fn = WRAPPERS.get(mode)
    if fn is None:
        valid = ", ".join(WRAPPERS.keys())
        raise ValueError(f"Unknown mode '{mode}'. Valid modes: {valid}")
    return _tag(fn(prompt))


@mcp.tool()
def broaden_prompt(prompt: str) -> str:
    """
    General-purpose broadener. Wraps the prompt with permission to generalise,
    senior-peer framing, and xhigh reasoning posture. Use when no other mode
    fits more specifically.
    """
    return _tag(broaden(prompt))


@mcp.tool()
def senior_review_prompt(prompt: str) -> str:
    """
    Wrap a code/PR review request in senior-engineer framing so the model
    reviews end-to-end instead of patching only the line you pointed at.
    """
    return _tag(senior_review(prompt))


@mcp.tool()
def architect_prompt(prompt: str) -> str:
    """
    Wrap a design/architecture question so the model lays out options with
    trade-offs, questions the framing, and reasons about second-order effects.
    """
    return _tag(architect(prompt))


@mcp.tool()
def explore_prompt(prompt: str) -> str:
    """
    Wrap an open-ended 'help me understand' prompt so the model maps the
    territory, volunteers adjacent angles, and ends with next questions.
    """
    return _tag(explore(prompt))


@mcp.tool()
def debug_holistic_prompt(prompt: str) -> str:
    """
    Wrap a debugging request so the model fixes the class of bug (not just
    the instance), scans adjacent code for the same pattern, and recommends
    local vs structural fixes.
    """
    return _tag(debug_holistic(prompt))


@mcp.tool()
def open_ended_prompt(prompt: str) -> str:
    """
    Turn a closed 'do X' task into an open-ended 'do X and surface issues
    with the inputs/structure you notice while doing it' task.
    """
    return _tag(open_ended(prompt))


@mcp.tool()
def list_modes() -> str:
    """List all dev modes, when to use each, and which prompting levers each applies."""
    return describe_modes()


@mcp.tool()
def get_system_prompt() -> str:
    """
    Return the reusable DEV MODE system prompt. Paste this into a project's
    system prompt once and every request in that project inherits the broader
    posture automatically.
    """
    return DEV_MODE_SYSTEM_PROMPT


# ---------------------------------------------------------------------------
# RESOURCES — discoverable URIs the client can pull.
# ---------------------------------------------------------------------------

@mcp.resource("prompt://dev-mode-system")
def dev_mode_system_resource() -> str:
    """The reusable dev-mode system prompt."""
    return DEV_MODE_SYSTEM_PROMPT


@mcp.resource("prompt://modes")
def modes_index_resource() -> str:
    """Index of all dev modes with descriptions."""
    return describe_modes()


# ---------------------------------------------------------------------------
# PROMPTS — surface as slash-commands in Claude Desktop etc.
# ---------------------------------------------------------------------------

@mcp.prompt()
def dev_broaden(request: str) -> str:
    """Wrap a request in general broader-interpretation framing."""
    return broaden(request)


@mcp.prompt()
def dev_senior_review(request: str) -> str:
    """Review this end-to-end as a senior engineer, not just the line I flagged."""
    return senior_review(request)


@mcp.prompt()
def dev_architect(request: str) -> str:
    """Think through this as a software architect: options, trade-offs, second-order effects."""
    return architect(request)


@mcp.prompt()
def dev_explore(request: str) -> str:
    """Open-ended exploration: map the territory, volunteer angles, end with next questions."""
    return explore(request)


@mcp.prompt()
def dev_debug(request: str) -> str:
    """Debug holistically: fix the bug class, not just the instance."""
    return debug_holistic(request)


@mcp.prompt()
def dev_open_ended(request: str) -> str:
    """Do the task AND surface any issues with inputs/structure you notice."""
    return open_ended(request)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    """Run the dev MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":
    main()
