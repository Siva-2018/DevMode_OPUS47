"""
Mode metadata — human-readable descriptions of each dev mode, used by the
MCP to expose discoverable tool descriptions and to power the `list_modes`
tool.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Mode:
    name: str
    when_to_use: str
    levers: str  # Which levers from RATIONALE.md this mode applies


MODES: dict[str, Mode] = {
    "broaden": Mode(
        name="broaden",
        when_to_use=(
            "General-purpose. Use when you want 4.6-style broader interpretation "
            "and no other mode fits more specifically."
        ),
        levers="L2 (permission to generalise), L3 (peer engineer framing), L1 (xhigh reasoning)",
    ),
    "senior_review": Mode(
        name="senior_review",
        when_to_use=(
            "Code review, PR review, or 'look at this and tell me what's wrong'. "
            "Pushes the model to review end-to-end instead of patching the exact "
            "line you pointed at."
        ),
        levers="L3 (senior reviewer role), L4 (closed→open reframing), L2 (permission to generalise)",
    ),
    "architect": Mode(
        name="architect",
        when_to_use=(
            "Design and architecture decisions. Forces option-laying, trade-off "
            "analysis, and challenging the framing of the question."
        ),
        levers="L3 (architect role), L1 (xhigh reasoning), L2 (surface second-order consequences)",
    ),
    "explore": Mode(
        name="explore",
        when_to_use=(
            "Open-ended 'what's going on here' / 'help me understand' prompts. "
            "Maps territory, volunteers angles, ends with next questions."
        ),
        levers="L4 (open-ended reframing), L1 (depth over brevity), L2 (volunteer adjacent angles)",
    ),
    "debug_holistic": Mode(
        name="debug_holistic",
        when_to_use=(
            "Debugging. Fixes the class of bug, not just the instance. Checks "
            "adjacent code for the same pattern and recommends local vs structural fix."
        ),
        levers="L2 (generalise the bug class), L3 (careful engineer role), L4 (open-ended scope)",
    ),
    "open_ended": Mode(
        name="open_ended",
        when_to_use=(
            "Any closed 'do X' task where you want X done AND commentary on "
            "issues you didn't ask about. Populating a file, running an analysis, "
            "generating boilerplate."
        ),
        levers="L4 (closed→open reframing), L2 (volunteer issues with inputs)",
    ),
}


def describe_modes() -> str:
    """Human-readable summary of all modes — used by the `list_modes` tool."""
    lines = ["Available dev modes:\n"]
    for mode in MODES.values():
        lines.append(f"• {mode.name}")
        lines.append(f"    when to use: {mode.when_to_use}")
        lines.append(f"    levers:      {mode.levers}")
        lines.append("")
    lines.append(
        "Use `wrap(prompt, mode=<name>)` to wrap a prompt in a given mode, or "
        "call the mode directly as its own tool."
    )
    return "\n".join(lines)
