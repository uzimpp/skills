---
name: poc
description: Run a proof of concept or compare options with fair, measured numbers. Use when the user asks for a POC, spike, benchmark, feasibility check, or which option is better. Also covers throwaway UI mock-ups.
---

POC code is throwaway. Keep it apart from product code and label it.

## Fix the rules before running
1. The question, and what answer would change the decision.
2. Measures with units, and the pass mark.
3. The same data, hardware, versions and time budget for every option. Include the simplest baseline or what exists today.
4. Equal effort: tune each option to its documented recommended settings, not only the favorite.

Show these and the expected cost to the user if the run is expensive or the measures involve a preference.

## Run
Warm up, repeat at least 5 times, alternate the order of options, and record median and spread. Check outputs are correct, since a fast wrong option loses. Keep one script that reproduces everything. Do not change the measures after seeing results; if one was wrong, say so and rerun all options.

## Report
| Option | Measure 1 | Measure 2 | Pass? |
|---|---|---|---|

Numbers only, no "faster" or "better" without them. Report how spread was calculated and the absolute and percentage difference from baseline. If the effect is within normal variation, call the result inconclusive and add runs when the decision warrants it; spread alone does not establish statistical significance. Say where the winner loses, what was not tested, and what result would flip the choice.

## UI mock-ups
When the question is how something should look or feel, build 3 clearly different versions that can be switched in one place. The user judges; do not invent scores.
