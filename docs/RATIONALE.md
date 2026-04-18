# Rationale

## Why this MCP exists

Opus 4.7 follows instructions more literally than 4.6. For production, that's a win — prompts become contracts, scope doesn't creep, tool calls don't go rogue. For **development**, the same property is annoying: you want the model to read between the lines, surface adjacent issues, think like a senior peer. 4.6 did that for free; 4.7 does it well but only when asked.

Rather than hand-writing broadening preambles each time, the `dev` MCP packages the levers up as tools you can call from any MCP-capable Claude client.

## The five levers

The MCP's templates apply some combination of these five levers:

**L1. Raise the effort level.** Literal scoping is most aggressive at low and medium effort. High and xhigh reason more and are more willing to expand the frame. Every template includes an explicit "reason at xhigh effort" instruction.

**L2. Give explicit permission to generalise.** A model that isn't told it *may* go broader, won't. So every template has an explicit invitation: "if you spot adjacent issues, related improvements, or unstated requirements a thoughtful engineer would address, include them — and flag what you added."

**L3. Use role framing.** Role framing tells the model what scope to operate at, which is exactly the information 4.6 used to infer silently. "Senior engineer reviewing this end-to-end" is a scope signal. "Architect thinking through this with me" is a scope signal. Different modes use different roles because the right scope differs by task.

**L4. Reframe closed tasks as open-ended.** "Fix this bug" is closed — 4.7 will fix the bug and stop. "Review this function and improve it, starting with the bug I flagged" is open — 4.7 will do more. The `senior_review`, `open_ended`, and `debug_holistic` modes apply this transformation to their inputs.

**L5. Few-shot the pattern.** Not currently done at the template level because examples are situation-specific. Add project-specific few-shots to your system prompt alongside the `get_system_prompt()` output if you want them.

## Which mode uses which lever

| Mode | L1 | L2 | L3 | L4 |
|------|----|----|----|----|
| `broaden` | ✓ | ✓ | ✓ | — |
| `senior_review` | — | ✓ | ✓ (senior reviewer) | ✓ |
| `architect` | ✓ | ✓ | ✓ (architect) | — |
| `explore` | ✓ | ✓ | — | ✓ |
| `debug_holistic` | — | ✓ | ✓ (careful engineer) | ✓ |
| `open_ended` | — | ✓ | — | ✓ |

## Why not just set a higher default effort globally?

Effort affects latency and cost. Setting xhigh as a global default means every trivial request pays for reasoning it doesn't need. Per-mode effort cues let you raise the dial only where it helps — design work, exploration, broad review — and leave narrow tasks fast and cheap.

## Why not just stay on Opus 4.6?

Because 4.7 is a better model overall — stronger coding benchmarks, better vision, self-verification behaviour on long agentic traces, and the more predictable scoping is itself valuable in production. The right move is to adopt 4.7 and restore 4.6's looser interpretation selectively for dev work, not to stay on 4.6 to avoid re-writing prompts.
