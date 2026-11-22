# skills

Personal Claude Code skills: design first, then build, and understand what was built.
Design rationale and sources: [docs/DESIGN.md](docs/DESIGN.md). Credits: [NOTICE](NOTICE).

## Install
```bash
./install.sh              # symlinks every skill into ~/.claude/skills
./install.sh --uninstall  # removes only those symlinks
```
Edits in this repo take effect immediately (symlinks).

## Skills
Manual = you type it. Auto = Claude may load it when the description matches.

| Skill | Mode | Use it to |
|---|---|---|
| `/bro` | manual | Restate the last message in plain words |
| `/sharpen` | manual | Make a vague request precise and checkable |
| `/grill` | manual | Get design decisions made via question rounds |
| `to-plan` | auto | Turn a design into thin, verifiable tickets |
| `design-codebase` | auto | Compare 3 code structures in plain terms, then choose |
| `/babysit` | manual | Drive a PR to merge-ready; never merges |
| `pr` | auto | Write a PR body: Summary, Evidence, Merge Danger |
| `diagnose` | auto | Debug with a failing loop first |
| `/interrogate` | manual | Strict review; only proven findings; report only |
| `/tighten` | manual | Stricter simplify; tests stay green; shows line delta |
| `/deslop` | manual | Cuts AI slop and stale docs in a diff or a whole repo; proves each cut; reports line delta |
| `teach` | auto | Explain how code works, then quiz you |
| `/retro` | manual | Turn session friction into durable fixes |

## Workflow
`sharpen` -> `grill` -> `design-codebase` -> `to-plan` -> build (`diagnose` when stuck) -> `tighten` -> `deslop` -> `interrogate` -> `pr` -> `babysit` -> `teach` -> `retro`

## Adding a skill
Folder `skills/<group>/<name>/SKILL.md`, frontmatter `name` equal to the folder, a trigger-style `description`. Test it first on a scenario without the skill, note how it fails, write the skill to fix that, rerun.
