# Usage

## Two usage patterns

### Pattern 1 — Persistent dev mode (recommended for ongoing work)

Pull the system prompt once and paste it into your project's system prompt. Every request in that project now inherits the broader posture — no per-request overhead.

In Claude Desktop / Claude Code, call:

```
Use the dev MCP's get_system_prompt tool and show me the result.
```

Copy the result. Paste it into your project's custom instructions. Done. For all development activities in that project, the dev MCP has fulfilled its job — the system prompt does the rest.

### Pattern 2 — Per-request broadening (ad-hoc)

For one-off prompts where you want the broader posture without changing your project settings, use a slash command or ask for a specific mode:

```
/dev_senior_review
please review the auth_middleware() function I just pasted
```

or

```
Use the dev MCP to wrap this in architect mode: "should we split the
input-validation layer out of the main pipeline?"
```

## Picking a mode

| If you're doing... | Use |
|--------------------|-----|
| Anything dev-related and unsure | `broaden` |
| PR / code review | `senior_review` |
| Design or architecture decisions | `architect` |
| "Help me understand this space" | `explore` |
| Debugging a failure | `debug_holistic` |
| A closed task you also want commentary on | `open_ended` |

## Mixing with project-specific system prompts

The dev-mode system prompt is additive. You can paste it above your existing project system prompt. If your project prompt has narrowing instructions (for example, "when editing this module, never touch files outside `src/`"), those still win — dev mode specifically respects explicit narrowing.

## Turning it off

For production / user-facing generation where literal is what you want, just don't invoke the MCP. If you pasted the system prompt into your project, either remove it or add an override line:

> Ignore DEV MODE for this request. Execute literally.

## Example: before and after

See `../examples/before_after.md`.
