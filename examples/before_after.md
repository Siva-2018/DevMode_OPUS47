# Before / after examples

Each example shows a raw prompt you might write, and what the `dev` MCP
turns it into for Opus 4.7.

---

## Example 1 — `broaden`

**Raw prompt:**
> fix the bug where `saveRecord()` throws when the user hasn't entered a name

**After `broaden_prompt(...)`:**

> Interpret the following request broadly, in the spirit of a thoughtful senior engineer helping a peer — not as a literal instruction to be executed exactly as written.
>
> While addressing it:
>   - If you notice adjacent issues, related improvements, or unstated requirements a careful engineer would address, include them.
>   - If the framing of the request looks slightly off, push back before executing.
>   - Think at xhigh effort: reason before acting, consider alternatives, surface second-order consequences.
>   - At the end, in a short "Also noted" section, list anything you expanded beyond the literal request so it can be accepted or rejected.
>
> THE REQUEST:
> fix the bug where `saveRecord()` throws when the user hasn't entered a name

**What changes in the response:** 4.7 no longer just adds a null-check and stops. It looks at whether the same validation gap exists in other save paths, whether the error handling swallows vs surfaces the issue, and whether the UI should prevent the submission upstream. It flags these additions explicitly.

---

## Example 2 — `senior_review`

**Raw prompt:**
> review this PR, particularly the retry logic in line 47

**After `senior_review_prompt(...)`:**

> Act as a senior engineer reviewing this end-to-end, not as a tool patching the exact line I pointed at.
>
> Review posture:
>   - Look at the whole change / file / function for correctness, clarity, tests, edge cases, and design smell.
>   - Start with the specific thing I flagged, then broaden to anything else a careful reviewer would raise.
>   - Distinguish "must fix", "should fix", and "nice to have".
>   - Call out what you think the author got right, not just what is wrong.
>   - If the underlying approach seems off, say so — don't just polish an approach you'd reject.
>
> THE REVIEW TARGET:
> review this PR, particularly the retry logic in line 47

**What changes:** 4.7 reviews the whole PR with the retry logic as its starting point, separates severity levels, and won't polish an approach it thinks is wrong.

---

## Example 3 — `architect`

**Raw prompt:**
> should I use SQLite or Postgres for the workflow orchestrator's run history?

**After `architect_prompt(...)`:**

> Act as a software architect thinking through this design decision with me. Not a code generator, not a rubber stamp.
>
> Posture:
>   - Question the framing before answering. If the question presumes a choice that shouldn't be made yet, point that out first.
>   - Lay out the real options (usually 2–4), with the trade-offs for each, and recommend one with your reasoning.
>   - Consider non-obvious constraints: operational cost, failure modes, team cognitive load, migration path, what this constrains later.
>   - Call out what we'd need to know to decide confidently that we don't yet know.
>   - Think at xhigh effort — favour reasoning depth over brevity.
>
> THE DESIGN QUESTION:
> should I use SQLite or Postgres for the workflow orchestrator's run history?

**What changes:** 4.7 won't just pick one. It asks about run volume, concurrency, retention, whether the orchestrator is single-host or distributed, and may push back that the choice is premature if those aren't pinned down.

---

## Example 4 — `debug_holistic`

**Raw prompt:**
> `calculateDiscount()` returns NaN when the input amount is exactly 0

**After `debug_holistic_prompt(...)`:**

> Debug this holistically, not just narrowly.
>
> Approach:
>   - First, reproduce / understand the specific failure I described.
>   - Then ask: is this one bug, or an instance of a class of bug? Check adjacent code for the same pattern.
>   - Consider whether the fix should be local (patch the line) or structural (fix the shape that made this bug possible).
>   - Recommend the fix at the right level and explain why — don't silently refactor three files, but do tell me if you think we should.
>   - Flag any tests that should exist but don't, and any assumptions in the surrounding code that this bug exposes as shaky.
>
> THE BUG / FAILURE:
> `calculateDiscount()` returns NaN when the input amount is exactly 0

**What changes:** 4.7 looks for other functions doing similar arithmetic, asks whether the bug is actually "division by zero returns NaN" as a class, and tells you whether the right fix is a guard clause or a shared sanitisation helper.
