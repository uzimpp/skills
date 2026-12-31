# Personal skills

26 skills for Claude Code, Codex and OpenCode that follow one workflow. Design notes: [docs/DESIGN.md](docs/DESIGN.md). Credits: [NOTICE](NOTICE).

## Workflow

```mermaid
flowchart TD
    begin(["ask-begin: not sure where to start"])

    subgraph plan["Plan"]
        sharpen -->|goal is clear| grill
        grill -->|architecture involved| design["design-codebase"]
        grill --> toplan["to-plan"]
        design --> toplan
    end

    subgraph support["While planning"]
        research
        poc
        prototype
        domain["domain-modeling"]
        glossary
    end

    subgraph work["Build and fix"]
        createverify["create-verify: once per repo"] -.-> implement
        diagnose["diagnose: broken"]
        optimize["optimize: too slow"]
    end

    subgraph finish["Finish"]
        review["peer-review"] --> deslop --> pr --> babysit
    end

    subgraph anytime["Any time"]
        catchup["catch-up"]
        handoff
        recall
        bro
        unslop
        teach
        retro["retro: end of session"]
    end

    begin -->|vague idea| sharpen
    begin -->|fairly clear| grill
    begin -->|bug| diagnose
    begin -->|speed| optimize
    triage["triage: incoming issues"] --> diagnose
    triage --> implement
    support -.-> plan
    toplan --> implement
    implement --> review
    diagnose --> review
    optimize --> review
```

## Skills

`M` is explicit-only in Claude Code and Codex; `A` can also be picked up by the agent. Other harnesses may handle invocation controls differently.

| Skill | Mode | What it does |
|---|---|---|
| `ask-begin` | M | says where to start and which skill fits |
| `sharpen` | M | turns a vague request into a checkable brief |
| `grill` | M | settles design decisions in rounds of questions |
| `design-codebase` | A | compares layouts for new or redesigned code |
| `domain-modeling` | A | models the domain's things, states and rules |
| `glossary` | A | keeps your wording, per repo and across repos |
| `to-plan` | A | writes a shareable plan in small tickets |
| `research` | A | answers from primary sources with citations |
| `poc` | A | compares options with fair, measured numbers |
| `prototype` | A | builds a throwaway version to try and choose |
| `create-verify` | M | records how to run and check a repo's app |
| `implement` | M | builds the tickets, tests them, checks the real app |
| `diagnose` | A | finds the cause of a bug before fixing it |
| `optimize` | A | makes working code faster, with before and after |
| `peer-review` | A | challenges code and design, report only |
| `deslop` | M | cleans code and docs without changing behavior |
| `pr` | A | writes a short PR/MR with real evidence |
| `babysit` | M | watches CI and review comments, never merges |
| `triage` | M | sorts incoming issues and outside PRs |
| `handoff` | M | hands the work to a new session |
| `catch-up` | A | shows todo, doing, done and dropped |
| `recall` | A | finds what happened in earlier sessions |
| `bro` | M | says it again in plain words |
| `unslop` | A | rewrites AI-sounding prose |
| `teach` | A | explains code and checks you understood |
| `retro` | M | proposes fixes after a session |

## Install

Uses the [`skills`](https://www.npmjs.com/package/skills) CLI. It needs Node.js 22.20.0 or later.

```bash
npx skills add uzimpp/skills -g -a claude-code -a codex -a opencode
npx skills update -g      # later
```

From a local checkout, replace `uzimpp/skills` with its path. Local installs are copies, so run the command again after edits. `add` replaces a folder with the same name, so avoid `-y`.

## Editing

One skill per folder: `skills/<group>/<name>/SKILL.md`, with `name` equal to the folder name. Keep it short and put long reference material in `references/`. Check with:

```bash
python3 scripts/check-skills.py
```
