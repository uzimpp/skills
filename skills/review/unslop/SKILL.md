---
name: unslop
description: Rewrite AI-sounding, wordy or unclear prose so it reads plainly. Use when the user types /unslop, asks to humanize text, or says writing sounds like AI, and for docs, PR bodies and commit messages that need it.
argument-hint: "[file, pasted text, or empty for the last reply]"
---

Target: the named files or pasted text, else your last reply. Keep the meaning, the author's voice, and every fact, number, name, command and path. Leave code blocks alone.

## Cut
- Sentences with no fact: hype, praise, scene-setting, closing summaries, offers of more help.
- Stock AI words (delve, robust, seamless, leverage, crucial, comprehensive) and hedges stacked on hedges.
- "Not just X, but Y", forced groups of three, rhetorical questions, trailing "-ing" clauses that add commentary.
- Em and en dashes, decorative emoji, bold labels on every bullet, headings over one short paragraph.

## Write
- The answer or action first.
- One idea per sentence, in active voice with a named actor.
- The everyday word. The same term for the same thing each time.
- A list only for real steps or parallel items; a table only for comparisons.

Never invent a number or example to replace a vague claim. Flag claims you cannot verify. Read the result once against the original for lost facts.

Edited files: name them and what changed in a few lines. Pasted text: return only the rewrite, plus a note if something was flagged.
