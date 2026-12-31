---
name: to-plan
description: Turn a settled design into a written plan of thin, verifiable tickets. Use after grill/design, when the user wants an implementation plan before coding.
---

Input: decisions already agreed (from `grill`, `design-codebase`, or the conversation). If key decisions are unresolved, say which and stop.

Write `docs/plans/<slug>.md` (create dirs if needed) with:

```
# <title>
## Problem        what is wrong/missing, who feels it (3 sentences max)
## Approach       the chosen design in plain words + a small file/flow sketch
## Test seams     where behavior is checked (prefer ONE seam); how to run it
## Tickets        (below)
## Out of scope
## Risks / unknowns
```

Each ticket is a thin vertical slice: it touches every layer needed and ends in something runnable, never "build the database layer" alone.
```
### T1 <title>
Delivers:    what works after this, observable
Blocked by:  T-numbers or none
Verify:      exact command or manual check that proves it
Learn:       one sentence on the concept the user will understand by doing this
```
Rules:
- Order by dependency. T1 is the tracer bullet: the thinnest path that runs from entry point to output (e.g. the CLI command plus one library call), nothing else.
- Size each ticket to finish in one focused session. Split if larger.
- Wide renames/migrations use expand, migrate, contract rather than one slice.
- The Markdown file is the source of truth and must be readable by someone who was not in the chat. If asked for a shareable page, render it as a single HTML file beside it; publish it only if asked.
- Do not write implementation code. Stop after writing and ask the user to review the plan, unless they already said to continue into implementation.
