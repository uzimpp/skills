---
name: ask
description: Ask which skill, command, or context move fits a situation. Router over all 29 personal skills plus Claude Code built-ins (/clear, /compact, /loop, /code-review). Use when the user types /ask, asks which skill or command to use, asks whether to /clear, /compact, or hand off, or asks how to chain skills together.
disable-model-invocation: true
argument-hint: "[question or task]"
---

Help the user pick the right skill or context move.

## Step 1: Read before you describe

This skill lives at `skills/orchestrate/ask/SKILL.md` in the skills repo, or `~/.claude/skills/ask/SKILL.md` when installed by symlink.

Before stating what any personal skill does, what its default target is, or recommending that a step be skipped, **read that skill's `SKILL.md` first**. Resolve its path from this file's directory:

- Groups sit next to each other under `skills/`: from this file's directory, read `../../<group>/<name>/SKILL.md` (`../../review/interrogate/SKILL.md`, `../../workflow/grill/SKILL.md`, etc.). When installed via `~/.claude/skills/ask/SKILL.md` symlink, resolving symlinks lands in the same repo tree.
- This map is orientation only. If a skill's `SKILL.md` disagrees with this file, trust `SKILL.md` and mention the difference in one clause if it matters.
- Do not guess built-in command behavior either. On Claude Code, `/clear` wipes the current context and starts fresh (the old session stays resumable with `/resume`), and `/compact <instructions>` compresses context into a summary. `/handoff` in our set is **our skill** `handoff` (`skills/workflow/handoff/SKILL.md`), which writes a portable timestamped markdown file. It is not a built-in Claude-only resume command.

## Step 2: Help question or work request?

**Help question** signals: "which skill", "should I use X or Y", "how do I", "when do I", "what's the difference", `/ask <question about which command or context move>`.
**Work request** signals: "use <skill> to fix/review/write this", "just handle X", "run the review and fix what it finds", or "do it" after a recommendation.

### Help question reply format (strict)

Give exactly three parts and stop:

1. **Recommendation** in 1 to 3 plain sentences: name the skill or built-in command (`/name`), and say why it fits the user's exact situation. Add at most one line naming the close runner-up and why it loses here if there is a real close call.
2. **One example prompt** in a single fenced code block, filled in with the user's real file paths, branch, or ticket name. Never give two competing example blocks.
3. **Source line:** `Source: skills/<group>/<name>/SKILL.md` (also reachable as `~/.claude/skills/<name>/SKILL.md` once installed). For built-in commands or context boundaries, use `Source: skills/orchestrate/ask/references/phase-boundaries.md`.

Then **stop**:
- Do not start the work (do not review the diff, run tests on the diff, write the plan, or edit files).
- Do not run `/compact`, `/clear`, or `/loop` yourself (you cannot clear your own context anyway).
- Do not end with `Want me to run /interrogate now?` or `Want me to review it?`. End on the source line or one short line: `Paste that prompt to run it.`
- Mention cost or missing project setup only if it changes the answer (for example no `.claude/skills/verify-*` exists yet when the user wants real-app proof: mention `verify` setup mode in one line). Never nag about setup wizards.
- Never tell the user to `git commit` or push unless they asked to commit.

### Work request routing

1. Read the matching skill's `SKILL.md` first.
2. If that skill is model-invocable (no `disable-model-invocation: true`), call the Skill tool with its name (if no Skill tool exists in this runtime, read its `SKILL.md` by path and follow it).
3. If that skill is manual-only (`disable-model-invocation: true`), do **not** try to call it through the Skill tool. Hand back the one exact `/name` prompt for the user to send, in a code block, and stop. Respect manual gates.

## Main flow: idea to shipped PR

Keep `grill` -> `to-plan` in one unbroken context window when headroom allows, because later steps want the reasoning verbatim. Once `to-plan` writes a self-contained plan file with tickets and acceptance checks, later ticket runs only need that file and the ticket.

1. `/sharpen` (manual): vague request -> five-field brief. Or deepen a prompt before sending it.
2. `/grill`: settle design decisions in rounds. Optional `domain-modeling` if the user wants `GLOSSARY.md` terms or an ADR; `domain-modeling` never runs uninvited to create files.
   - Open module or interface shape: `codebase-design` (paper designs) or `/arena` (build competing candidates and judge).
   - Question only running code or looking at UI can settle: `prototype` detour.
3. `to-plan`: turn settled design into `docs/plans/<slug>.md` with thin vertical tickets, `Blocked by` edges, `Verify` and `Learn`.
4. `/implement` (manual): executes tickets with `tdd` (red-green at confirmed seams), `verify` (real UI/CLI/ROS proof), and `interrogate` (report-only review). Never commits unasked.
   - Independent tickets in parallel, or large multi-slice work: `implement` parallel mode or `/swarm` with isolated worktrees.
5. Clean and review: `/tighten` (structure cuts) -> `/deslop` (code + comments + docs slop) -> `interrogate` (proven defects, Standards + Spec axes).
6. `pr`: write PR body (repo template first; else Summary / Evidence / Merge Danger) and create only if user asked. Then `/babysit` (manual) to drive to `READY` (never merges). Merge or rebase conflicts along the way: `merge-conflicts`.
7. Close the loop: `/retro` (manual, run before `/clear` or point it at the session transcript path) and `teach` when the user wants to understand what was built.

## On-ramps and standalone jobs

| Situation | Route to |
|---|---|
| Bug, crash, flake, or failing test that resists first look | `diagnose` (loads `references/perf.md` when the complaint is slow RTF/latency/throughput numbers) |
| Prove a change works on the real app, UI, CLI, or robot | `verify` (`verify setup` if the project lacks a `verify-<app>` harness) |
| Need cited external facts, API docs, library behavior | `research` (uses `context7` for library docs when available) |
| Huge effort spanning many sessions with unknowns still foggy | `/wayfinder` (manual). Resolves decision tickets one per session, then hands off to `to-plan`. Never jump straight from a big foggy map to `/implement`. |
| Module structure keeps rotting, hotspots unclear | `codebase-design` survey mode (`git log` hotspots -> ranked markdown table), then `grill` on a chosen item |
| Repeating the same correction across sessions or wants fewer doc rules | `/retro` (manual) |
| All-day high-rigor style on demand | `/poteto-mode` (manual, opt-in; never auto-fires) |

## Close calls

| User is torn between | How to choose |
|---|---|
| `bro` vs `ketchup` vs `recall` vs `teach` vs `handoff` | `bro`: re-say your last reply (or restate user's goal) in plain words, no new info. `/ketchup`: what changed **in this chat since your last message** plus decisions waiting on you. `recall`: rebuild what happened on a topic **across past sessions** (Claude/Codex logs + git/PRs). `teach`: understand how and why code works, with diagrams and optional quiz or no-spoiler steps. `/handoff`: write a portable file for a new session, harness (Codex), directory, or person. |
| `interrogate` vs `/code-review` vs `/tighten` vs `/deslop` | `interrogate`: strict report-only defect hunt with command proof per finding, Standards + Spec axes, never edits. Built-in `/code-review`: quick general review pass. `/tighten`: edits code in the diff to cut structure complexity while tests stay green. `/deslop`: runs `tighten` plus comment and stale/duplicate doc cleanup. |
| `swarm` vs `arena` | `/swarm` splits work into non-overlapping slices in parallel worktrees and aggregates reports (or races workers only if you ask). `/arena` gives the **same** brief to N candidates and merges the best base plus best parts of losers. |
| `grill` vs `sharpen` vs `wayfinder` | `/sharpen`: 5-field brief with <=3 questions, minutes, no interview tree. `/grill`: one session's design decisions via question rounds. `/wayfinder`: decisions you cannot even state sharply yet across many sessions; outputs decisions, then `to-plan`. |
| `domain-modeling` vs `codebase-design` vs `to-plan` | `domain-modeling`: domain words in `GLOSSARY.md` and hard-to-reverse ADRs. `codebase-design`: module boundaries, depth, interfaces, seams, data ownership. `to-plan`: ordered build tickets and test seams. |
| `tdd` vs `verify` vs `diagnose` | `tdd`: build behavior red-green through public interfaces. `verify`: prove it works on the real running app/robot, not just unit tests. `diagnose`: find why something is broken with a failing loop and premise checks. |

## Phase boundaries (context window)

When the user asks whether to Continue, `/clear`, `/compact`, `/handoff`, or use a subagent (or `/recall` after clearing), **read [references/phase-boundaries.md](references/phase-boundaries.md)** and follow its ordered 5-question tree. Always decide at a phase boundary, never reflexively mid-phase. Summarize the pick in 1 to 3 sentences with exact next commands or prompts in the single code block, and cite `skills/orchestrate/ask/references/phase-boundaries.md` plus `skills/workflow/handoff/SKILL.md` if handoff is involved.
