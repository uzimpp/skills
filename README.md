# Personal skills

One personal skill set for Claude Code, Codex, and OpenCode. It merges and replaces two duplicate `mattpocock/skills` plugin installs, `pstack-claude`, `pr-review-toolkit`, and `claude-md-management` with 29 skills in one repo.

Design rationale and sources: [docs/DESIGN.md](docs/DESIGN.md). Credits: [NOTICE](NOTICE).

## Install

Installs use the standard [`skills`](https://www.npmjs.com/package/skills) CLI (`npx skills`). Requires Node.js >= 22.20.0 (`node -v`).

Run these in a normal terminal, not inside an agent shell. Inside an agent session `skills` auto-detects a non-interactive run and skips confirmation prompts, and `skills add` overwrites same-name target folders. None of the 29 names here collide with your separate UI, Obsidian, or Orca skills.

```bash
# Optional: turn off skills CLI anonymous telemetry and audit requests
export DISABLE_TELEMETRY=1

# List what the CLI discovers in this checkout (read-only)
npx skills add /Users/uzimp/Documents/Personal/skills --list

# Install all skills globally for Claude Code from this local folder (no push needed)
npx skills add /Users/uzimp/Documents/Personal/skills -g -a claude-code

# Or install for Claude Code, Codex, and OpenCode together
npx skills add /Users/uzimp/Documents/Personal/skills -g -a claude-code -a codex -a opencode

# Once this repo is committed and pushed (only with your explicit approval):
npx skills add uzimpp/skills -g -a claude-code
```

- Omit `-g` to install into the current project's `./<agent>/skills/` instead of `~/<agent>/skills/`. Omit `-a` in an interactive terminal to pick agents from a menu.
- Local folder installs copy each skill folder into the target (`~/.claude/skills/<name>`). Re-run the same `npx skills add ...` command after editing this repo. `npx skills update` skips local-folder sources.
- GitHub installs (`uzimpp/skills`) place one shared copy in `~/.agents/skills/<name>` and symlink each agent's folder to it. `npx skills update -g` updates them from pushed commits.
- Avoid `-y` around existing skills: without prompts, `add` replaces an existing same-name folder.

Manage installed skills:

```bash
npx skills list -g -a claude-code
npx skills update -g -a claude-code        # GitHub-sourced installs only
npx skills remove -g bro grill -a claude-code -y   # remove named skills
# Or remove every lock-tracked skill from this source (leaves untracked skills alone):
npx skills remove uzimpp/skills -g -a claude-code
```

Check skill integrity before installing or opening a PR:

```bash
python3 scripts/check-skills.py
```

## Invocation modes

- **Manual (`M`)** has `disable-model-invocation: true`. Only you typing `/name` runs it. Other skills and subagents cannot load it through the Skill tool.
- **Auto (`A`)** omits `disable-model-invocation`. Both you typing `/name` and the model or another skill calling the Skill tool work. That means one skill per job instead of manual/auto twin pairs.
- `grill` is `A` so `wayfinder` and `poteto-mode` can call it from an interview step; you can still run `/grill` yourself.
- `interrogate` is `A` because it never edits files, so `implement` and `poteto-mode` can call it for review without risking unrequested edits.
- `poteto-mode` is `M` and never auto-fires. Only you can start it.

## Skills (29)

### Workflow (`skills/workflow`)

| Skill | Mode | Use it to |
|---|---|---|
| `/bro` | M | Restate the last reply (or your goal) in plain words without losing claims or uncertainties |
| `/sharpen` | M | Turn a vague request into Goal / Done when / Constraints / Out of scope / Assumptions, or deepen a prompt |
| `/grill` | A | Stress-test a design in frontier question rounds with recommended answers |
| `domain-modeling` | A | Keep `GLOSSARY.md` jargon-clean and write ADRs only for hard, surprising trade-offs |
| `to-plan` | A | Synthesize a spec and thin vertical tickets into `docs/plans/<slug>.md` |
| `/wayfinder` | M | Map a huge, foggy multi-session effort into decision tickets in `docs/wayfinder/` |
| `/implement` | M | Build a plan or tickets with `tdd`, `verify`, and `interrogate`, never committing unasked |
| `tdd` | A | Red-green vertical slices through one confirmed test seam, mocking only boundaries |
| `diagnose` | A | Debug with a failing loop first, hypothesis probes, premise attacks, and perf/forensics refs |
| `verify` | A | Prove behavior on the real UI, CLI, or robot surface, or generate a `verify-<app>` harness |
| `pr` | A | Write or create a PR body (repo template first, else Summary / Evidence / Merge Danger) |
| `/babysit` | M | Drive a PR to merge-ready (`READY` predicate, bounded loops, never merges or force-pushes) |
| `merge-conflicts` | A | Resolve an in-progress merge or rebase by preserving both sides' intent and running checks |
| `/handoff` | M | Write a timestamped handoff in `$TMPDIR` with links, deferred items, and next skills |
| `/ketchup` | M | Catch up on what changed in this chat since your last message plus decisions waiting on you |

### Review (`skills/review`)

| Skill | Mode | Use it to |
|---|---|---|
| `interrogate` | A | Report-only defect review with fresh-subagent independence and command proof per finding |
| `/tighten` | M | Cut code structure complexity in a diff with baseline tests and net line deltas |
| `/deslop` | M | Run `tighten`, then clean narration comments and stale or duplicated docs with proof |
| `unslop` | A | Strip AI writing patterns from prose and write docs in one clear mode |

### Design (`skills/design`)

| Skill | Mode | Use it to |
|---|---|---|
| `codebase-design` | A | Compare 3 module shapes in plain words, run a `git log` hotspot survey, or design deep modules |
| `prototype` | A | Answer one logic question with a single HTML state file or one UI question with `?variant=` |
| `/arena` | M | Build N candidates from one brief in isolated worktrees, judge on a rubric, graft the best |

### Learn (`skills/learn`)

| Skill | Mode | Use it to |
|---|---|---|
| `teach` | A | Explain how and why code works with progressive diagrams, history, and optional quiz or hints |
| `research` | A | Gather primary-source facts with exact quotes and URLs into `.scratch/research/` |
| `/retro` | M | Turn session friction into durable checks, skills, or pruned docs (prose last) |
| `recall` | A | Reconstruct past work on a topic across Claude/Codex transcripts and git/PR history |

### Orchestrate (`skills/orchestrate`)

| Skill | Mode | Use it to |
|---|---|---|
| `/swarm` | M | Split work across parallel subagents in worktrees with explicit models and `PASS`/`ISSUES` reports |
| `/poteto-mode` | M | Opt-in rigor mode: goal-first routing, 22 principles reference, long-run loop, TSV decision log |
| `/ask` | M | Ask which skill or context move fits; returns an exact prompt and file path without starting work |

## Main workflow

```text
/sharpen -> /grill -> to-plan -> /implement (tdd + verify + interrogate)
  -> tighten / deslop -> pr -> /babysit -> /retro

Side doors:
  huge and foggy: /wayfinder -> to-plan
  stuck on a bug: diagnose (loads references/perf.md for perf or latency numbers)
  structure fork: codebase-design (or /arena for running-code bakeoffs)
  catch up:       /bro (last reply), /ketchup (this chat), recall (across sessions)
  session break:  /handoff out, /handoff in next session
  unsure which:   /ask
```

## Five rules shared by build and review skills

1. **Commit and push gate:** never commit, push, force-push, or open a PR unless the user explicitly asked in that request (or explicitly granted drive permission for commits).
2. **Scope gate:** touch only requested or ticket files. Report out-of-scope bugs instead of fixing them; never write unrequested docs or comments.
3. **Real-artifact proof gate:** quote fresh command, UI, or ROS output for "done", or write `Not verified: <reason>`. `INCONCLUSIVE` is not a pass.
4. **Attack the premise:** after two failed fixes sharing one assumption, stop patching and test the assumption.
5. **Plain short words:** answer first, one idea per sentence, five-word gloss for jargon, no em dashes, label measured vs inferred vs guess.

## What stays separate

This set does not touch `design-taste-frontend`, `gpt-taste`, `high-end-visual-design`, `ui-ux-pro-max`, Obsidian skills, Orca skills, `defuddle`, `diagram-design`, `frontend-design`, `context7`, `figma`, LSP plugins, Herdr or GitKraken hooks, or `autoMode` permission guardrails.

## Adding or editing a skill

Folder `skills/<group>/<name>/SKILL.md` (`name` equals folder name, `description` holds every trigger phrase, body targets about 150 lines and stays under 500). Deep checklists go in `references/`, deterministic helpers in `scripts/`.

Test loop: run a fresh subagent without the skill on a pressure scenario in a temp dir outside this repo, write or edit the skill, then rerun a fresh subagent with the skill and iterate. Never commit or push unless explicitly asked.
