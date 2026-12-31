---
name: catch-up
description: Show progress on the current work as a table of todo, doing, done and dropped. Use when the user types /catch-up or asks for status, progress, where we are, or what is left.
---

Build it from the plan file, this session, `git status` and `git log`. Check the files; do not rely on memory.

| Status | Ticket or task | Summary | Needs your call | Issues |
|---|---|---|---|---|

- Status is `Doing`, `Todo`, `Done` or `Dropped`. List them in that order.
- Summary: one short line on what it delivers. For `Done`, the evidence; if unproven, say `not verified`. For `Dropped`, why.
- Needs your call: the decision, your recommended answer, and what happens if wrong. Otherwise `-`.
- Issues: current problems, and past ones marked `solved`. Otherwise `-`.

Below the table, one line: the next step. No other prose.
