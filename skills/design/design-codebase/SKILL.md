---
name: design-codebase
description: Design a project's or module's structure by producing several alternative layouts and comparing them in plain words. Use when starting a project, adding a major feature, or the user asks how to structure code.
---

Goal: the user chooses a structure knowing the trade-offs. No code until they choose.

## 1. Ground (max 3 questions, look up the rest)
Learn: what it does, who calls it, what will change most, language/stack, team size, scale. Read existing code if any. Recommend answers to your own questions.

## 2. Design three, independently
If you cannot spawn agents, say so and design the three yourself, keeping them genuinely different. Otherwise spawn 3 fresh subagents in parallel (Agent tool, `model: sonnet`), each given the same brief but a different constraint:
- **A Minimal:** fewest files, fewest concepts, entry points kept to 1-3.
- **B Flexible:** easy to swap parts (database, API, strategy) later.
- **C Common-caller:** optimised for the most frequent change or use case.
Each returns only: a file tree (max 25 lines), the 2-4 key interfaces (signatures only), and how one typical request flows through it. Add a fourth (ports-and-adapters) if the domain has several external systems.

## 3. Compare in simple terms
```
|                        | A | B | C |
| Shape                  |   |   |   |
| Easy because           |   |   |   |
| Painful because        |   |   |   |
| Cost of changing later |   |   |   |
| Best if                |   |   |   |
```
Table cells use words a non-programmer knows: no "interface", "coupling", or "adapter". Judge with two tests (the second applies to cost, not to option B's flexibility by itself; say when a seam is for a future need the user confirmed):
- **Deletion test:** if this layer vanished, would complexity vanish (it was pointless) or spread to many callers (it earns its place)?
- **Two adapters:** one implementation behind an interface is speculation; add the seam only when there are two real ones.

## 4. Recommend and stop
Give one pick (or a named hybrid) with the reason in two sentences, the main risk, and the first thing to build to test the choice. Use idioms of the language: Go packages by domain with `internal/`; C headers exposing opaque structs; Python modules by feature, not by type. Ask the user to choose, then record it as one line: `Chosen: <A|B|C|hybrid> - <reason>` (in the plan file if one exists), which `to-plan` reads.
