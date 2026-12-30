# Breakthrough think tank: 400 cards and 20 unsolved problems

*Research report. Started 2026-12-30 00:14 CST, finished 2026-12-30 01:34 CST. Later corrections are in [decisions](../../decisions.md).*

This study asks what would have to be invented, or engineered for the first time, to build the kerosene and hydrogen versions of the 17-tonne Sea Duck. Ten AI agents wrote cards, two more checked them, and the lead then relabelled the whole set.

**Start with [twenty unsolved problems](frontier.md).** It explains how each important breakthrough works, what nobody can do yet, how it might be solved, and the test that would decide.

- [Roster](../../../data/breakthroughs/roster.md): all 400 cards in one line each. The full cards are in `data/breakthroughs/`, one file for each subject.
- [38 further ideas](../../prior-art/ideas-breakthroughs.md) that we did not find published.

## What the 400 cards really are

| Kind | Cards | Meaning |
|---|---|---|
| Frontier | 45 | Nobody has shown the key effect in usable conditions |
| Development | 257 | Shown somewhere, but not in the form we need |
| Practice | 98 | A known method to apply |

Most of the way to a better Sea Duck is therefore engineering. We could design 182 of the cards ourselves. Another 140 depend on other people's work, and 78 need both.

## How far to trust them

- **Read sources are the exception.** Only 86 cards have an outside source that somebody opened. Another 89 are marked "measured, source not read", because the measurement is known only from a search summary.
- **Never add the cargo figures.** Many cards compete for the same job. Another 126 explain how to reach a value that [AP-026](../../../analysis/AP-026_breakthrough-sea-duck/README.md) already assumes. `review.json` marks both.
- **"In service" often means in a car, ship or rocket.** The cards with large gains now say where the idea was used.
- **The kinds are judgements,** made from each card's text by one AI. No person has checked them.
- **Two cards were almost lost.** Both checkers deleted the same pair as duplicates, each expecting the other to keep it. They were recovered from the agents' records.

## What the checkers corrected

They merged or removed 29 cards and rewrote 132. Examples:

- A foam card had the physics backwards: it proposed a gas that would have insulated worse.
- A flame detector was described as blind to sunlight, at wavelengths that sunlight contains.
- One card called titanium fuel cell plates a laboratory idea. Cars have used them since 2014.
- Four ideas each planned to use the same 50 to 100 kW of cooling from the hydrogen. It can be spent only once.

## Next

The [last section of the problems page](frontier.md#what-to-work-on-first) picks five to begin with. All five start with free calculations against published tests.

**Rebuild the roster:** `python3 data/breakthroughs/build.py`. It also reports missing fields and references that lead nowhere.
