# Phase boundaries and context resets

A **phase** is one coherent chunk of work inside a session: grilling a design, writing a plan, building ticket 1, running QA on the UI. A phase ends when you can honestly say "that part is settled". The gap between two phases is a **phase boundary**.

Make context decisions **at boundaries**. Mid-phase there is no reset decision to make: keep going, or delegate a well-scoped chunk to a subagent. Running `/compact` in the middle of a half-held reasoning chain loses the thread you are actively using.

## What the five options actually do

Know what each command does before recommending it. Do not invent semantics.

| Option | What it really does | What you lose | What you keep |
|---|---|---|---|
| **Continue** | Keep working in this session and context window. | Nothing. Costs nothing. | Full primary source: every word of reasoning, rejected options, and constraints. |
| **`/clear`** | Claude Code built-in. Empties the current context and starts a fresh session state. The old session is **not** deleted and stays resumable via `/resume`. It does **not** keep your session going with a summary. | Everything not written to disk or `/resume`able from the old transcript. | Whatever is already saved in files (`docs/plans/...`, `GLOSSARY.md`, code, tickets). |
| **`/compact <instructions>`** | Claude Code built-in. Compresses this conversation into a summary and continues from that summary. Pass instructions telling it what to preserve. | Nuance the summary flattens (secondary source instead of primary source). | A lossy summary shaped by your `<instructions>` plus files on disk. |
| **`/handoff`** | **Our skill** `handoff` (`skills/workflow/handoff/SKILL.md`, manual). Writes a timestamped markdown file (default `$TMPDIR`) linking artifacts, listing deferred items and next skills. | Nothing in the current session; the new reader sees a curated file. | A portable file you can open in a new Claude session, in Codex, on another machine, or hand to a colleague. |
| **Subagent** | Spawn an agent with its own fresh context window (or use a skill that spawns one, such as `interrogate` on own code or `research`). | Only what you leave out of its brief. | Your session context stays untouched; only the subagent's report comes back. |

`/recall` (model-invocable skill) is complementary: after a `/clear` or in a brand-new session days later, `recall` reconstructs what happened on a topic from past Claude and Codex transcripts plus git branches and PRs.

## The ordered tree

Work top to bottom at a phase boundary. The **first yes** wins.

### 1. Can you just Continue?

Yes when either holds:
- The next phase needs **this phase's reasoning as a primary source**. Classic case: `grill` straight into `to-plan` in the same window, so spec synthesis sees why each decision was made, not a summary of conclusions. Grilling into a small first ticket right after `to-plan` also often belongs here.
- You have enough sharp-context headroom left for the whole next phase to fit comfortably. A rough heuristic for the smart zone is around 150k tokens of sharp working context. Convert percentages with that in mind: 65% of a 200k window is ~130k used (~70k left before smart-zone degradation, though auto-compaction limits also matter). Do not reflexively reset at 60% or 65% just because a number looks high.

Continue is lossless and free. Rule it out explicitly before reaching for anything else.

### 2. Is everything in this window disposable or already durably on disk?

Yes when the next phase only needs files that are already written and complete on disk: a self-contained `docs/plans/<slug>.md` with tickets, `Delivers`/`Verify`/`Blocked by` fields, and confirmed decisions. Example: between ticket 1 and ticket 2 of a multi-ticket plan, once ticket 1 is implemented and verified, ticket 1's exploration and test failures are noise.

Then **`/clear`** and start with an explicit pointer prompt (`/implement docs/plans/auth-rotation.md ticket 2` or `Read docs/plans/auth-rotation.md and build ticket 2 only...`).

Warning: clearing a **relevant, unwritten** context is a one-way loss. You lose *why* choices were made, and re-reading the git diff does not bring the why back. If decisions live only in chat, capture them to the plan file or choose `/compact` instead.

### 3. Does something need to travel (portability)?

Use **`/handoff`** when any of these is true:
- Swapping harnesses: Claude Code to Codex, Codex to Claude Code, or Claude Code to another coding agent.
- Moving to a different repo, directory, or machine.
- Handing work to a **colleague** (human or agent) who was not in this session.
- Forking a side task **mid-phase** that you want to investigate elsewhere and bring back without derailing this thread.

Our `/handoff` writes a markdown file to `$TMPDIR` (or a path you pass), which works across harnesses and people. When a colleague picks it up next week, pair the handoff file with the repo's own plan/design files (mention that files outside git won't travel if they share a clone; suggest committing or pasting contents only if the user asks, never commit unasked).

For a one-way handoff into a fresh Claude session in the same repo where files already hold everything, `/clear` is cheaper than `/handoff`. Choose `/handoff` when reasoning, open threads, or cross-harness context must travel.

### 4. Can the task run away from keyboard (AFK) with no steering?

Use a **subagent** (or a skill that runs subagents) when the side task is tightly scoped and returns a bounded report:
- Investigating a side question like Postgres index bloat without dumping SQL exploration noise into the main window. Prompt the subagent with the exact question, allowed read-only commands, and a report cap (`<=20 lines plus exact SQL checks`).
- Independent code review (`interrogate` already spawns a fresh `sonnet` subagent when reviewing code written this session).
- Reading external sources (`research` writes a cited markdown file and returns <=10 lines).

The main session receives only the report. That keeps context small without opening a separate terminal or losing the thread in this window.

### 5. Otherwise, `/compact` with explicit instructions

Land here when:
- Relevant reasoning is still needed from chat (or is not cleanly written on disk yet),
- You are staying in the same harness and directory and want to remain in the loop, and
- You are at a phase boundary (or forced by context pressure at a safe stopping point).

`/compact` is the **default landing spot, not the first reach**. Always pass instructions naming what to preserve:

```text
/compact Preserve verbatim: the 5 auth-rotation decisions and rejected alternatives, the chosen refresh-lock design, constraints on clock skew, and the pointer to docs/plans/auth-rotation.md. Drop exploratory dead ends. Next phase: implement ticket 1.
```

After compacting, sanity-check the summary against key decisions before building on it.

## Worked examples

1. **Just finished `grill` and `to-plan`, context ~65% (of ~200k), starting ticket 1 in same session:**
   - Tree Q1 first: ticket 1 is next and reasoning is still warm. If ticket 1 is modest and fits in remaining headroom, **Continue** (cheapest, lossless). If you prefer clean ticket contexts and `docs/plans/<slug>.md` is already self-contained, **`/clear`** then `/implement docs/plans/<slug>.md` on ticket 1 is a clean boundary clear (explain that `/clear` starts fresh and the old session is in `/resume`). Do not recommend `/handoff` just to stay in the same session, and do not say `/clear` keeps your context.
2. **Side question on Postgres index bloat right now, without polluting auth work:**
   - Tree Q4: spawn a **subagent** with a tight read-only brief and a short report cap. Only its summary and concrete SQL check commands enter the main context. Open a separate terminal session only if you want to iterate interactively on the side question yourself.
3. **Colleague on Codex picks up the whole effort next week:**
   - Tree Q3: **`/handoff`** (our skill) to produce a portable timestamped markdown file, or write one to a shared path the colleague can read. Point it at `docs/plans/auth-rotation.md` and ADRs rather than duplicating them. Remind the user that if the colleague clones the repo fresh, untracked or uncommitted files must be committed (only with the user's go-ahead) or sent alongside the handoff file.
