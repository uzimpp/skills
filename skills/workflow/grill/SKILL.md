---
name: grill
description: Stress-test a plan or design by interviewing the user in rounds before building. Use when the user types /grill or wants a design decided before code is written.
disable-model-invocation: true
---

Goal: reach shared understanding of a design, one decision tree at a time. No code until the tree is resolved.

Loop:
1. List every open decision, noting which depend on which (the "frontier" = decisions whose parents are settled).
2. Facts come from the repo, docs, or a subagent, never from the user. Only ask what is a real choice or only the user knows.
3. Ask the whole frontier in one round, numbered. Each question:
   `Q1 - <title>: <one-paragraph context, plain words>`
   `Recommended: <your answer and the one-line reason>` (worded so "yes" accepts it).
4. Apply the answers, update the tree, repeat with the new frontier.
5. Stop when the frontier is empty. Print the decisions one per line as `decision | choice | reason`.

Run after `sharpen` if it was used; do not repeat its questions. Grill covers design decisions only.

Rules:
- Explain each question like the user is a smart learner: say what the choice trades off, not just the options.
- Challenge answers that conflict with earlier ones or with the code; say what conflicts.
- Max 5 questions per round. If more, ask the ones that unblock the most others first.
- Do not implement. Hand off to `to-plan` when done.
