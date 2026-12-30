# Technology cards

Each card describes one technology or project that might help the aircraft. The files in `cards/` hold the data, one file per search field. The printable PDF and the spreadsheet are made from them.

```bash
python3 tools/technology_cards.py check      # check every card
```

## What is on a card

| Field | Meaning | Longest |
|---|---|---|
| `id` | Field code and number, such as `PRP-001` | |
| `name` | Common name | 60 characters |
| `group` | A short family name within the field, such as "Quiet propellers" | 40 |
| `what` | What it is, for a newcomer | 220 |
| `benefit` | The gain that was reported, with a number, what it was compared with and who measured it | 240 |
| `use` | Where it could help this aircraft | 200 |
| `catch` | The main drawback or unknown | 200 |
| `first_test` | A cheap first step that would show whether it helps us | 180 |
| `evidence` | A, B, C, D or X. See below | |
| `evidence_note` | Why it has that grade | 160 |
| `rights` | `open`, `expired`, `patented`, `mixed` or `unknown` | |
| `rights_note` | Licence name, patent number and dates, or what was not checked | 160 |
| `open_route` | The open alternative. **Checkers must fill this in for every card marked `patented`, `mixed` or `unknown`.** See below | 200 |
| `ready` | `now`, `soon` (by about 2029), `later` or `watch` | |
| `when` | `first aircraft`, `test aircraft`, `later aircraft`, `ground` or `design tool` | |
| `problems` | Codes from the problem list, such as `["P1", "P6"]`. May be empty | |
| `ai_or_printing` | `ai`, `printing`, `both` or `neither` | |
| `sources` | One to four entries with `title`, `url` and `opened` (true only if the page was read) | |
| `checker_note` | What the checker changed or confirmed | 200 |

## Evidence grades

| Grade | Meaning |
|---|---|
| **A** | In regular use on real aircraft, boats, vehicles or in industry |
| **B** | Measured by someone independent of the maker, and published |
| **C** | Reported by its developer, or by a single study or simulation |
| **D** | Claimed, but we found no adequate measurements |
| **X** | Independent tests contradict the main claim |

A grade describes the evidence for the stated benefit. It does not say that the technology would work on this aircraft.

## Open routes around patents

When a patent stands in the way, the project looks for an open design that does the job as well or better. A useful `open_route` names one of these:

1. **A different design** that leaves out something every independent claim of the patent requires. Say what is left out.
2. **Older public work** that does the same job, such as an expired patent or a NACA report.
3. **An existing open project** that already offers an alternative.
4. **A test or invention we need,** if none of these exists yet.

Copying a patented design and giving it an open licence would still infringe, so that does not count. A patent lawyer checks the route before anything is built or sold.

A rights label records what a search found. It is not legal advice.
