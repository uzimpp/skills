---
name: tighten
description: Strictly shrink and simplify changed code without changing behavior, proving tests stay green. Stricter than the built-in simplify. Use when the user types /tighten or asks to clean up code after building.
disable-model-invocation: true
---

Scope: the current diff (or files named). Behavior must not change.

1. **Baseline.** Find and run the project's tests/build/lint. Record result and line count of the changed files (`git diff --stat`, or `wc -l` outside git). If tests cannot run (missing tool), stop and report what is missing. If no tests cover the code, say so and either add a characterization test first or restrict yourself to provably safe edits.
2. **Hunt, with a rule for each:**
   - Dead code: unused functions, params, imports, flags. Prove with grep for callers.
   - Speculative generality: an interface/option/layer with one implementation or one caller. Apply the deletion test: remove it mentally; if complexity vanishes, delete; if it just moves to callers, keep.
   - Duplication of existing helpers: search the repo before writing or keeping a new one.
   - Needless state, wrapper functions, indirection, defensive checks for impossible cases.
   - Comments that restate code, or narrate the change ("added", "now"). Keep only the non-obvious why.
   - Error handling that hides failure.
3. **Change small.** One kind of edit at a time, rerun tests after each. No drive-by renames, no reformatting of untouched code, no new abstractions, no new dependencies. Tests that only exercise code you deleted may be deleted (say so in the table); never weaken or remove any other test. If you notice a bug, report it; do not fix it here.
4. **Report** a table: change | rule applied | net lines (tests included). Then before/after test output and the total net line delta. List anything you suspect but could not prove safe, as suggestions only.
5. Explain in a sentence or two why the code is simpler now, so the user learns the pattern.

If nothing is worth changing, say so; do not invent edits.
