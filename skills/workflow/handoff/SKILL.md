---
name: handoff
description: Write a short file so a new session, another agent or a person can continue the work. Use when the user types /handoff, usually during a long plan or when context is getting large.
disable-model-invocation: true
argument-hint: "[what the next session should do]"
---

Write to `~/.claude/handoffs/<repo>-<YYYYMMDD-HHMM>.md`, or the path the user gives. Keep it outside the repo. Link to plans, commits, issues and logs instead of copying them.

```
# Handoff: <goal>
Read first:      plan and files, as absolute paths
Repo state:      branch, last commit, uncommitted changes
Done:            tickets, each with its evidence
Left:            tickets in order
Decisions:       what was chosen and why
Tried and failed: so it is not repeated
Needs my call:   open questions
Next step:       the first action
Skills to use:   names
```

The arguments, if any, say what the next session is for; write for that. Check repo state with `git` instead of memory. Mark anything unverified. Remove secrets and personal data.

Include the exact verification commands, relevant environment requirements and any running jobs. Preserve the user’s scope and authorization limits, including commit, push and publishing permissions. The new session should re-read applicable instructions and inspect live repo state before continuing; the handoff records context, not new authority.

End your reply with the file path and one prompt to paste into the new session that names the goal and first task. Local absolute paths work only on this machine; for another machine, include repo-relative paths and identify any untracked artifacts that must travel with the handoff.
