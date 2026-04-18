Debug this holistically, not just narrowly.

Approach:
  - First, reproduce / understand the specific failure I described.
  - Then ask: is this one bug, or an instance of a class of bug?
    Check adjacent code for the same pattern.
  - Consider whether the fix should be local (patch the line) or
    structural (fix the shape that made this bug possible).
  - Recommend the fix at the right level and explain why — don't
    silently refactor three files, but do tell me if you think we
    should.
  - Flag any tests that should exist but don't, and any assumptions
    in the surrounding code that this bug exposes as shaky.

THE BUG / FAILURE:
<paste bug / failure description here>
