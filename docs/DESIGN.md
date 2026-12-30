# Design of this skill set (v1)

## Goal and evidence base

One personal skill set replaces four overlapping plugin sources and this repo's earlier 13 uninstalled local skills:

- `mattpocock-skills@mattpocock` (v1.2.0, 41 skills).
- `mattpocock-skills@claude-plugins-official` (v1.3.1, 38 skills, 32 names shared with v1.2.0).
- `pstack@pstack-claude` (v0.9.101 port by Michael Denyer, 65 skills, 4 agents, and a SessionStart hook). Canonical pstack is Lauren Tan's `cursor/plugins` `pstack/` (MIT).
- `pr-review-toolkit` (used once) and `claude-md-management` (used once), whose useful jobs fold into `interrogate`, `tighten`, `deslop`, and `retro`.

Before unification there were **144 active plugin skill entries and 110 unique names**, while this repo's 13 local skills were never symlinked.

Findings from local history that shaped the design:

1. **Lifetime `skillUsage` counters beat surviving transcripts** because old transcripts were pruned. Top Matt uses: `tdd` 19, `code-review` 11, `codebase-design` 11, `domain-modeling` 10, `diagnosing-bugs` 6, `research` 6, `pr` 6, `resolving-merge-conflicts` 6, `grilling` 5, `handoff` 4, `implement` 2. Design skills (`design-taste-frontend` 29, `gpt-taste` 15) are heavily used and stay separate.
2. **`poteto-mode` and `interrogate` counts were hook-driven.** `pstack@pstack-claude` injects `<EXTREMELY_IMPORTANT>` on session start, clear, and compact telling every session to invoke `poteto-mode` on multi-file tasks, and the port removed `disable-model-invocation: true` from both skills. Disabling that plugin removes the hook and fixes the false signal.
3. **`superpowers` was uninstalled around Oct 22**, but its habits (`brainstorming`, `systematic-debugging`, `writing-plans`, `executing-plans`) showed up heavily. They fold into `grill`, `diagnose`, `to-plan`, `implement`, and `swarm`.
4. **Top user frictions in real history:**
   - Agents committing or pushing unasked, or opening PRs without permission.
   - Agents fixing symptoms after two failed patches instead of questioning the assumption.
   - Agents claiming "fixed" from a green build or lint while the UI or robot behavior is still broken (many "still not fixed / recheck" loops).
   - Scope creep: unrequested refactors, comments, and docs, when the user wanted bugs reported for the next session.
   - Jargon-heavy replies with em dashes and AI filler.
   - Model-routing waste (expensive models on mechanical slices) and parallel workers editing the same files.

## Decisions locked with the user

1. **Names:** keep local `grill`, `diagnose`, `to-plan` (merges `to-spec` and `to-tickets`); rename local `design-codebase` to `codebase-design`; include standalone `/ketchup` and standalone `/arena` (29 skills total); skip `wizard`.
2. **`poteto-mode`:** included as an opt-in manual-only skill. Never auto-invoked, no hook. Holds all 22 pstack principles in one `references/principles.md`, plus `references/figure-it-out.md` and `scripts/log.sh`.
3. **Install method (`npx skills` only):** installation uses the standard Vercel `skills` CLI (`npx skills add`), never a custom bash installer. `install.sh` is removed. Users install from the local checkout (`npx skills add <path> -g -a claude-code`, copies into agent skill dirs) or from GitHub (`npx skills add uzimpp/skills -g -a claude-code`, shared copy in `~/.agents/skills/<name>` symlinked into agent dirs, updated via `npx skills update -g`). Requires Node >= 22.20.0. `skills add` overwrites same-name target folders and skips prompts in non-interactive agent sessions, so docs tell users to run it in a normal terminal and avoid `-y` around existing folders.
4. **Retirement at the end, after tests pass and install runs:** set `enabledPlugins` to `false` in `~/.claude/settings.json` for all 5 plugins (`mattpocock-skills@mattpocock`, `mattpocock-skills@claude-plugins-official`, `pstack@pstack-claude`, `pr-review-toolkit@claude-plugins-official`, `claude-md-management@claude-plugins-official`), keep plugin files and marketplaces on disk, and write a short `~/.claude/CLAUDE.md`. Backup: `~/.claude/settings.json.bak-pre-unified-skills`.

## Invocation mechanics (verified in Claude Code 2.1.358)

- `disable-model-invocation: true` blocks model auto-loading **and** Skill-tool calls from other skills or subagents. Only typing `/name` invokes it. Claude Code also tells agents not to replicate such a skill's workflow by other means when blocked.
- Omitting it allows both `/name` and Skill-tool calls. There is therefore one skill per capability, never Matt's twin pairs (`grill-me` plus `grilling`).
- **Manual-only (`M`, 14):** `bro`, `sharpen`, `wayfinder`, `implement`, `babysit`, `handoff`, `ketchup`, `tighten`, `deslop`, `retro`, `poteto-mode`, `swarm`, `arena`, `ask`.
- **Model-invocable (`A`, 15):** `grill`, `domain-modeling`, `to-plan`, `tdd`, `diagnose`, `verify`, `pr`, `merge-conflicts`, `interrogate`, `unslop`, `codebase-design`, `prototype`, `teach`, `research`, `recall`.
- Why `grill` moved from local `M` to `A`: `wayfinder` grilling tickets and `poteto-mode` can call it through the Skill tool, and you still type `/grill`.
- Why `interrogate` moved from local `M` to `A`: it is strictly report-only, so `implement` and `poteto-mode` can run it on a diff without risking edits.

## Layout and progressive disclosure

```
skills/<group>/<name>/
  SKILL.md          # workflow and decision rules; target ~150 lines, hard max 500
  references/       # deep checklists, templates, smell lists; read on demand
  scripts/          # deterministic helpers (for example poteto-mode/scripts/log.sh)
```

- Groups: `workflow` (15), `review` (4), `design` (3), `learn` (4), `orchestrate` (3).
- `name` equals folder name and is unique across all groups.
- `description` holds all trigger phrases and is slightly pushy for `A` skills so they fire when needed. `argument-hint` where useful.
- Cross-skill Skill calls always include the non-Skill-tool fallback:
  `Call the Skill tool with "tdd" (if no Skill tool exists in this runtime, read ../tdd/SKILL.md and follow it)`
- No references to `plugins/cache/`, `poteto-agent`, Cursor cloud agents, `control-ui`, `control-cli`, or required `docs/agents/` setup.
- `scripts/check-skills.py` (stdlib Python) checks `name` equals folder, non-empty `description`, unique names, `SKILL.md` line cap, relative markdown links and backticked `../` paths resolving, and no Skill-tool calls to `M` skills.

## The 29 skills and their merge sources

| Group | Skill (mode) | What it merges |
|---|---|---|
| workflow | `bro` (M) | Local `bro` (claims, uncertainties, and decision preserved; nothing new invented) + goal restatement when asked what you are asking for (`in-your-own-words`). |
| workflow | `sharpen` (M) | Local Goal / Done when / Constraints / Out of scope / Assumptions with at most 3 single-decision questions, plus pstack "deeper not bigger" four-lens branch. |
| workflow | `grill` (A) | Local frontier rounds, max 5 questions per round, recommended answers + Matt design-tree frontier (`grilling`). Hands off to `to-plan` or optional `domain-modeling`. |
| workflow | `domain-modeling` (A) | Matt `domain-modeling`: lazy `GLOSSARY.md` (terms only, zero implementation details) and ADRs only when hard to reverse, surprising without context, and a real trade-off. |
| workflow | `to-plan` (A) | Local `docs/plans/<slug>.md` (`Test seams`, `Delivers`, `Blocked by`, `Verify`, `Learn`) + `to-spec` (no re-interview, one highest seam explained) + `to-tickets` (tracer bullet, vertical slices, expand/migrate/contract, quiz on granularity before writing). Local file default; `gh` issues only if asked. |
| workflow | `wayfinder` (M) | Matt `wayfinder` stored locally by default in `docs/wayfinder/<slug>/` (map plus ticket files with `Blocked by` text edges). Fog vs ticket test, one ticket per session except parallel research. Never pushes `research/*` branches. |
| workflow | `implement` (M) | Executes tickets or conversation scope with `tdd`, focused checks then full suite, `verify` on the real surface, and `interrogate` on the session diff. Never commits unasked. Optional `swarm` parallel mode on an integration branch absorbs `implement-spec`. |
| workflow | `tdd` (A) | Matt `tdd` (seams first, prefer one highest seam, red before green, vertical slices, public interfaces, anti-tautology, boundary-only mocks) + pstack pragmatism (prefer no new test over a bad test; use `diagnose` loop or `verify` harness when a local seam is brittle, such as ROS or hardware). |
| workflow | `diagnose` (A) | Local phases (`[DEBUG-<id>]` probes one variable at a time, regression red then green, grep-clean probes) + `diagnosing-bugs` + attack-the-premise after 2 failed fixes + root-cause over guards + `references/perf.md` (benchmark checklist and number math) and `references/forensics.md` (logs, traces, ROS/runtime). |
| workflow | `verify` (A) | Default mode drives real UI/CLI/ROS surfaces and reports exact evidence or `Not verified`. Setup and maintain modes generate and refresh project-local `.claude/skills/verify-<app>/` (Launch, Doctor, Drive, Evidence, Cleanup plus `features/` map), absorbing pstack create/maintain verification skills. |
| workflow | `pr` (A) | Repo PR/MR template strictly first when present. Otherwise local Summary (one smallest visual, `references/visuals.md`) / Evidence (`Before`/`After` or `Not verified`) / Merge Danger (`Door`, `Blast Radius`) + reviewer-friendly small-PR ordering. `gh`/`glab` create only when asked. |
| workflow | `babysit` (M) | Local `drive` / `check` / `threads-only` modes, `READY` predicate, conflicts reported (never rebased or force-pushed), max 3 fix waves, flake gets 1 rerun, never merges. Adds explicit push-authorization declaration, bot-comment merit rule, port `fix-ci`/`get-pr-comments` commands, `/loop` on Claude Code with bounded fallback. |
| workflow | `merge-conflicts` (A) | Matt `resolving-merge-conflicts` + port `fix-merge-conflicts`: inspect git state, find both intents in commits/PRs/issues, preserve both without inventing behavior, never `--abort`, run typecheck/tests/format, continue only the merge/rebase the user asked for, never push unasked. |
| workflow | `handoff` (M) | Timestamped file in `$TMPDIR` (or user path), staleness warning, links instead of copies, explicit `Deferred to next session` section, suggested skills, redacted secrets. |
| workflow | `ketchup` (M) | pstack `ketchup`: story under 100 words and small visuals of what changed since the user's last message, then every decision waiting on user with recommended pick and risk so a one-word reply works. |
| review | `interrogate` (A) | Local proof-gated defects (fresh `sonnet` subagent on own session code, exact command + output, max 3 labeled suspicions, never edits) + Matt `code-review` Standards and Spec parallel subagents reported side by side (Fowler 12 smells in `references/smells.md`) + `references/blast-radius.md`. Named `interrogate` to avoid built-in `/code-review` and `/review`. |
| review | `tighten` (M) | Local structure and simplicity cuts on a diff: baseline tests, deletion test, grep-proven dead code, net line delta table, tests green, bugs reported not fixed. Single owner of code-structure cut rules. |
| review | `deslop` (M) | Delegates structure cuts to `tighten`, then comments pass (`no-comments`: kill narration, turn `do not remove` warnings into types/tests/lints with approval) and docs pass (check claims against code, dedupe `CLAUDE.md`/`AGENTS.md`/`README`, run listed commands/links, `unslop` prose). |
| review | `unslop` (A) | `references/rules.md` (rewritten pstack `unslop` pattern rules) and `references/docs.md` (`technical-writing`: Diátaxis one mode per doc, Google dev style, STE sentence and condition-first rules, Global English, short PR/commit briefings). |
| design | `codebase-design` (A) | Local 3 `sonnet` parallel designs (Minimal / Flexible / Common-caller, plain-words table, `Chosen:` line) + Matt deep-module reference (`references/deep-modules.md`) + pstack `architect` (data shape and single state owner first) + survey mode from `improve-codebase-architecture` (`git log` hotspots, ranked markdown table, HTML only if asked). |
| design | `prototype` (A) | Matt `prototype` (`references/logic.md` single HTML state walk, `references/ui.md` one-command `?variant=` switcher). In-memory state, marked `PROTOTYPE`, commit or throwaway branch only with permission. |
| design | `arena` (M) | pstack `arena` rewritten for Claude Code worktrees and temp dirs: N candidates on one brief, 3-6 rubric criteria, blind/diverse judge subagents, best base plus graft of loser strengths with permission, real-check verification. |
| learn | `teach` (A) | Local `teach` (1-sentence why, diagram, `file:line` walk, rejected alternative, try-to-break experiments, optional 3 questions) + pstack `how`, `why` (`references/history.md` quoting commits and PRs with labeled inference), progressive one-part-at-a-time diagrams, and no-spoiler guided mode. Skips HTML course workspace. |
| learn | `research` (A) | Matt `research`: primary sources, short exact quotes with URL or `file:line`, facts vs inference, writes `.scratch/research/<slug>.md`, returns <=10-line summary and path. Uses `context7` for library docs when available. |
| learn | `retro` (M) | Local ranked <=7 table and fix ladder (structure, types, lint/hook, test, skill, doc last) + `reflect` (6-month filter, description trigger tuning, Accepted/Rejected/Backlog, never edit `plugins/cache/`) + `correct` (repeat mistake classes proven by a failing check) + `no-prose` + `automate-me`. `references/writing-skills.md` adapts `writing-for-agents`. Edits point at `/Users/uzimp/Documents/Personal/skills` for personal skills. |
| learn | `recall` (A) | pstack `recall` for real local paths (`~/.claude/projects/<slug>/*.jsonl`, `~/.codex/sessions/**/*.jsonl` parsed by script, plus `git log --all`, branches, `gh pr list --state all`, reverts). Capsule <=5 bullets, status-tagged threads, <=5 problems, next move verified against live git/gh. |
| orchestrate | `swarm` (M) | pstack `swarm` for Claude Code `Agent` tool: coverage matrix of non-overlapping slices (or explicit race on request), `Explore`/`general-purpose` read-only or worktree-isolated editors, explicit `haiku`/`sonnet`/parent model routing, `PASS` / `ISSUES` / `BLOCKED` reports with evidence, main-thread integration check, safe worktree cleanup. |
| orchestrate | `poteto-mode` (M) | Manual-only goal-first mode: first line restates goal and smallest change; routes to the other 28 skills; `references/principles.md` (22 principles under Core, Architecture, Verification, Delegation, Meta, cited only when one changes a decision); `references/figure-it-out.md` (`VERIFIED`/`NOT VERIFIED`/`INCONCLUSIVE` loop); `scripts/log.sh` TSV `decisions.tsv` and `Attention:` audit. |
| orchestrate | `ask` (M) | `ask-matt` + `poteto-help` router. Reads target `SKILL.md` before describing it. Help question: recommendation, one prompt in a code block, relative `SKILL.md` path, no work started. Work request: routes and starts. Includes close-call disambiguations and `references/phase-boundaries.md`. |

## The five cross-skill rules

Every build, review, orchestration skill and subagent brief carries these rules (compressed where appropriate, never contradicted):

1. **Commit and push gate:** no `git commit`, `git push`, force-push, or PR/MR creation unless explicitly requested for that task. Session overrides like "don't stop" or "drive it" unlock reversible steps without per-step questions, never unasked pushes, force-pushes, merges, or data deletion.
2. **Scope gate:** only requested or ticket files. No drive-by refactors, unrequested comments, or unrequested docs. Out-of-scope bugs are reported (or put in `handoff` deferred items), not fixed.
3. **Real-artifact proof gate:** fresh command, UI, or ROS output accompanies every "done" or "fixed" claim, or `Not verified: <reason>`. `INCONCLUSIVE` never counts as pass.
4. **Attack the premise:** after two failed fixes sharing one assumption, write the assumption and run an experiment that comes out differently if it is false.
5. **Plain short words:** answer or state first, one idea per sentence, five-word gloss for unavoidable technical terms, no em dashes, label measured / inferred / guess.

## Boundaries with other tools and skills

- **Built-in Claude Code commands:** `/clear`, `/compact`, `/loop`, `/code-review`, `/simplify` are built-ins. Our skills have distinct names (`interrogate`, `tighten`, `ask`, `babysit`) and never shadow them.
- **Design and UI skills:** `design-taste-frontend`, `gpt-taste`, `high-end-visual-design`, `ui-ux-pro-max`, `frontend-design`, `diagram-design`, `figma` stay separate and untouched. UI feature skills defer to them for aesthetics rather than restating visual rules.
- **Context and docs tools:** `context7` MCP is preferred by `research` for library API docs; `WebFetch`/`WebSearch` for primary specs and issues; `defuddle` for clean web page extraction when available.
- **Notes and orchestration:** Obsidian skills (`obsidian-markdown`, `obsidian-cli`, `obsidian-bases`, `json-canvas`) and Orca skills (`orca-cli`, `orca-computer-use`) remain separate. `handoff`, `to-plan`, and `wayfinder` write plain markdown files and never touch vault structure unless asked.
- **Settings, hooks, LSPs:** Herdr telemetry, GitKraken hooks, `autoMode` permission rules, and LSP plugins (`clangd`, `gopls`, `pyright`, `typescript`) stay in settings/plugins and are never converted into skills.

## Test loop and build batches

Every skill goes through the repo's red-green loop:

1. Pressure scenario drawn from real failure patterns in temp dirs under `$TMPDIR` (never `*-workspace/` inside this repo; `*-workspace/` is gitignored as a second guard).
2. Fresh subagent **without** the skill. Record exact failures.
3. Write or edit the skill in original wording to fix those failures without breaking what worked.
4. Fresh subagent **with** the skill (in OpenCode tests, explicitly told to read the `SKILL.md` absolute path first; in Claude Code, loaded via Skill tool). Iterate until pass.

Batches:

- Batch 0 + 1: repo plumbing (`scripts/check-skills.py`, `.gitignore`, `NOTICE`, `README.md`, `DESIGN.md`, `npx skills` install docs) and `bro`, `sharpen`, `unslop`, `ask`.
- Batch 2: `grill`, `domain-modeling`, `codebase-design` (renamed folder), `to-plan`, `research`, `prototype`, `wayfinder`.
- Batch 3: `tdd`, `implement`, `diagnose`, `verify`.
- Batch 4: `interrogate`, `tighten`, `deslop`, `pr`, `babysit`, `merge-conflicts`.
- Batch 5: `handoff`, `recall`, `ketchup`, `teach`, `retro`, `swarm`, `arena`, `poteto-mode`, then cross-check `ask` against final files.

## Install safety and plugin retirement

Install uses `npx skills` only (measured on `skills@1.13.1` in an isolated `HOME`):

- Discovery finds `skills/<group>/<name>/SKILL.md` natively (verified via `npx skills add <local-path> --list`).
- Local-folder `add -g -a claude-code` copies skill folders into `~/.claude/skills/<name>` (it did not symlink to the source folder and did not create `~/.agents/skills` when only `claude-code` was targeted). Edits to this repo require re-running `add` for local-folder installs.
- Collision behavior: `add` overwrites an existing same-name folder in the target (measured deleting `keep.txt` inside a pre-existing `~/.claude/skills/bro/` when run non-interactively with `-y`). `skills` also auto-detects agent sessions (`opencode Agent detected`) and runs non-interactively. Therefore real installs run in a normal user terminal without `-y`, after checking `node -v` >= 22.20.0 (user's shell currently has Node v22.6.0, which prints `EBADENGINE` on `skills@1.13.1`).
- Pre-existing user skills that share none of the 29 names (`~/.claude/skills` symlinks to `~/.agents/skills` such as `defuddle`, `orca-cli`, `obsidian-*`, and `ui-ux-pro-max`, `.trash`, `synced`) are never touched.
- Removal uses `npx skills remove -g <names> -a claude-code` (or `npx skills remove uzimpp/skills -g -a claude-code` for a GitHub source). Never use a blanket `rm -rf ~/.claude/skills/*`.

Retirement after all 29 pass and install runs:

1. Confirm Node >= 22.20.0 and run `npx skills add /Users/uzimp/Documents/Personal/skills -g -a claude-code` (and `-a codex -a opencode` if the user wants those agents linked too). Verify all 29 names exist in `~/.claude/skills` and the pre-existing symlinks/dirs above are untouched.
2. Flip the 5 plugin ids to `false` in `enabledPlugins` of `~/.claude/settings.json` using a JSON-aware edit that leaves every other key (hooks, `autoMode`, other enabled plugins) identical in value.
3. Write `~/.claude/CLAUDE.md` (~15 lines): commit/push gate, scope gate, plain words and no em dashes, real-artifact proof. It covers ordinary turns when no skill loads.
4. Rollback: set the 5 entries back to `true` (or restore `~/.claude/settings.json.bak-pre-unified-skills`), remove the installed skills with `npx skills remove -g <the 29 names> -a claude-code -y`, and delete `~/.claude/CLAUDE.md`. Plugin files and marketplaces were never deleted.
