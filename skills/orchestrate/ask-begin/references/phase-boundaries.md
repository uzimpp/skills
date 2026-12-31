# Choosing how to continue

Make context decisions at a safe boundary, such as a completed design or verified ticket. Do not reset while important decisions exist only in chat.

| Choice | Use when | Preserve first |
|---|---|---|
| Continue | The next step benefits from this discussion and fits in the available context | Nothing extra |
| Compact | Staying in this session but reducing its context | Goal, decisions, constraints, evidence, failed attempts and next step |
| Fresh session | The plan and repo already contain everything needed | A prompt naming the plan, ticket and required checks |
| `handoff` | A new session needs unwritten context, or another person or harness will continue | Repo state, artifacts, decisions, failed attempts, permission limits and first action |
| Subagent | A bounded side task benefits from independent work and delegation is authorized | Target, necessary context, allowed actions and expected report |

Use the current harness's documented context controls. `/clear`, `/compact` and `/resume` are Claude Code commands; do not assume they exist or behave identically elsewhere. Never infer a universal token threshold or promise compaction preserves every detail.

Prefer continuing when practical. Before starting fresh, verify that the saved plan is self-contained. A handoff outside git will not travel with a clone: identify untracked files and logs that the next session needs. Do not commit them without authorization.
