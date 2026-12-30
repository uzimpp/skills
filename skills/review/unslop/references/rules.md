# Slop pattern rules

Rewrite in original words. Keep technical identifiers, code, paths, URLs, and command flags byte-for-byte exact (their own hyphens and slashes are real syntax, not prose punctuation).

## Punctuation and formatting

1. **Dashes:** never use em dashes (`—`), en dashes (`–`), or a spaced hyphen (` - `) as sentence punctuation. Also do not swap a dash for parentheses just to dodge the rule when the aside is a full thought. Use a period, a comma, or a new sentence. Hyphens inside compound words (`thread-safe`, `read-before-write`) are fine.
2. **Colons:** use a colon only right before a list, a code block, or a concrete example. Never use a colon as a mid-sentence connector between two clauses (`The fix is clear: add a lock` becomes `The fix is to add a lock`, or `The fix has two parts:` followed by a list).
3. **Semicolons and slashes:** split semicolon-joined clauses into two sentences. Never use `/` or `and/or` to mean "or" in prose (`validates and/or rotates` -> `validates or rotates`, or say which one happens when). Real paths (`src/app.py`), routes (`POST /charges`), and flags keep their slashes.
4. **Parentheticals and `(s)`:** keep `(` `)` only for short grammatical units like units or acronyms (`(2500 ms)`). Never write `file(s)` or `option(s)`; write `files` or `one or more files`.
5. **Quotes:** straight `"` and `'` only. Convert `“`, `”`, `‘`, `’` (including apostrophes like `It’s` -> `It's`).
6. **Emoji:** remove decorative emoji from headings, bullets, and prose (`🚀`, `✨`, `✅` used as decoration). Keep an emoji only if the user explicitly asked for emoji in that text.
7. **Headings:** sentence case (`## Retry limits`, not `## Key Benefits` or `## How To Retry`). One `h1` per document. Do not skip heading levels. Headings state a point or a real section name, not hype.
8. **Bold:** use bold sparingly. Never bold every proper noun, acronym, or parameter. Never write a bullet whose bold label and colon merely repeat the line (`- **Performance:** Performance improved...` or `- **Core logic:** Made the...`). Fold the fact into one plain sentence or bullet without the label.

## Sentence structure and rhythm

9. **One idea per sentence.** Split any sentence the reader must read twice. Soft targets: at most 25 words for explanation, at most 20 for a step.
10. **Whole sentences.** Every sentence or bullet has a subject, a verb, and its articles (`a`, `the`), or is a direct imperative step (`Run pytest`). No clipped fragments like `Made the token store thread-safe` unless the whole document is a changelog of terse imperative bullets (`Make token refresh atomic`).
11. **Active voice.** Name who or what does the action (`The middleware rotates the token`, not `The token is rotated`). Passive is fine only when the actor is unknown or beside the point (`The key expires after 24 hours` or `The commit was merged in May` if the merger does not matter).
12. **No forced threes.** Do not bend facts into groups of three adjectives or three nouns (`simple, clean, and elegant`). State the real number of items, even if that is one, two, or four.
13. **No fake ranges.** No `from X to Y` unless X and Y are endpoints of a real scale (`from 20 ms to 80 ms` is real; `from a laptop to a global fleet` is fake).
14. **No trailing `-ing` filler.** Cut `, ensuring...`, `, highlighting...`, `, showcasing...`, `, making it...` when they add no new fact. Keep `-ing` when it names a concrete mechanism with substance (`running the check inside one transaction`).
15. **No "not just" or "not only".** Delete `not just X, but Y` and `not only X, but also Y`. State the point directly (`It cuts p99 latency and survives leader failover`).
16. **One name per thing.** Pick one name for a concept and repeat it (`token store`, not `token store` then `credential layer` then `auth substrate`). Avoid pronoun drift: `it`, `this`, `they`, and `which` must point to one obvious noun, never a whole clause.

## Words to cut or replace

17. **AI buzzwords and hype adjectives:** cut or replace with a plain, specific word:
    `delve` (use `look at` or `read`), `leverage` / `utilize` (use `use`), `additionally` (use `also` or merge into a sentence), `crucial` (say why or cut), `enhance` (say what improves), `foster`, `landscape`, `pivotal`, `seamless` / `seamlessly`, `showcase`, `testament`, `underscore`, `vibrant`, `robust` (name what failure it survives, such as `survives broker restarts`), `game-changer`, `cornerstone`, `realm`, `tapestry`, `myriad`, `plethora`, `unlock` (as hype verb), `elevate`, `empower`, `streamline` (say what steps were removed), `magic`.
    Also delete empty scene-setters like `In today's fast-paced...`, `In the world of...`, `When it comes to...`.
18. **Metaphor nouns and figurative verbs:** do not use `substrate`, `wedge`, `nexus`, `paradigm`, `ratchet`, `north star`, `flywheel`, `vector` (unless math), `primitive` (unless a named language primitive), `surface` (unless a real UI or API surface you name), `harness` (unless a real `test harness`), `scaffolding` (unless a build tool), or personify code. Use the concrete noun and a literal verb (`the queue`, `the check`, `rejects invalid codes`).
19. **Inflated copulas:** write `is` or `has` instead of `serves as`, `stands as`, `boasts`, or `features` (`The helper has a 4-attempt cap`, not `The helper boasts...` or `serves as a substrate for...`).
20. **Filler phrases:**
    - `in order to` -> `to`.
    - Delete `it is important to note that`, `it should be noted that`, `needless to say`.
    - Cut weak adverbs and intensifiers (`dramatically`, `significantly`, `vastly`, `simply`, `just`, `really`, `quite`, `essentially`). Replace with a number when measured; otherwise delete.

## Claims, hedges, and closers

21. **No vague attributions:** delete `experts believe`, `studies show`, `industry leaders say`, `it is widely known` unless replaced with a named source and link or file reference.
22. **Hedges:** at most one hedge on a genuinely uncertain claim (`may`). Never stack `could potentially` or `might possibly`.
23. **Mechanism over vibe:** say what the code does and give the number or condition. Cut any sentence that could be pasted unchanged into an unrelated project's docs (`This proves that our foundation is solid`).
24. **No generic conclusions:** end on the last fact, command, or decision. Delete `In conclusion...`, `The future looks bright...`, `Whether you're a solo dev or an enterprise...`.
25. **No chatbot or praise openers and closers:** delete `Great question!`, `You're absolutely right!`, `Fair, my bad`, `I hope this helps!`, `Let me know if you have questions!`, and similar meta wrappers. Start on the first fact; stop on the last.
