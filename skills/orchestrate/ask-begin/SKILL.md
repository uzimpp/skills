---
name: ask-begin
description: Help the user find where to start and which skill fits. Use when the user types /ask-begin, does not know where to begin, or asks which skill to use or whether to clear, compact or hand off.
disable-model-invocation: true
argument-hint: "[situation or question]"
---

Recommend; do not start the work.

If the user gave no situation, ask what they are trying to do, in one question. Read a skill's installed `SKILL.md` before describing it.

## Where to start

| Situation | Route |
|---|---|
| Unclear idea | `/sharpen`, then `/grill` |
| Fairly clear idea, open choices | `/grill` |
| Architecture, refactor or redesign | `design-codebase` |
| The concepts themselves are muddy | `domain-modeling` |
| A word is being misread | `glossary` |
| Need facts from docs or sources | `research` |
| Need numbers to choose an option | `poc` |
| Need to try how it looks or behaves | `prototype` |
| No recorded way to run and check this app | `/create-verify` |
| Decisions settled | `to-plan`, then `/implement` |
| Bug, crash, flaky failure, regression | `diagnose` |
| Works but too slow or heavy | `optimize` |
| Code done, or challenge existing code | `peer-review` |
| Messy code or stale docs | `/deslop` |
| Ready to ship | `pr`, then `/babysit` |
| Incoming issues and PRs | `/triage` |
| Moving to a new session | `/handoff` |
| Where are we now | `catch-up` |
| What did we do before | `recall` |
| Too jargony | `/bro` |
| Writing sounds like AI | `unslop` |
| Want to understand it | `teach` |
| End of session | `/retro` |

Small clear change: just build it.

## Reply
The recommendation in 1 to 3 sentences, one ready-to-paste prompt in a code block using the user's real files or ticket, then stop.

For continue, `/clear`, `/compact`, `/handoff` or subagent questions, read [references/phase-boundaries.md](references/phase-boundaries.md).
