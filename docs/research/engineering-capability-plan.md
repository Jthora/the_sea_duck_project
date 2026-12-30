# Plan: build the aircraft and the ability to build aircraft, for $0

*Written 2026-12-29 17:18 CST, rewritten 2026-12-29 17:49 CST. The airframe group has finished and Wave 1 is running. Waves 2 and 3 still need approval.*

**What changed:** the project has no budget. The first version made later work wait for a physical model. That was a mistake, and those conditions are gone. **Digital work can continue without buying anything.**

## The money rule

- Required work costs $0: free software, public data and an ordinary laptop.
- We assume no grants, income, investors or donated work. If any arrive, they are a bonus.
- **AI use is a real cost to whoever runs it.** Each group states its size before it starts and reports what it used. A task that one agent or one script can do does not get a group.
- Work that needs a bigger computer is prepared, saved and put aside. It never stops other work.
- **Baseline computer:** 8 GB of memory, 5 GB of free disk, no special graphics card. Every required calculation must run on it.
- A bigger job gets a card with its question, input files, estimated hours and memory, and a way to pause. Anyone with a suitable machine may offer to run it.

## Two tracks

| Track | State | What it produces |
|---|---|---|
| **Digital aircraft and tools** | Active | A design, its calculations, and proof that our methods can reproduce real tests |
| **Physical build** | Optional, waiting | Ready-to-use files and test plans for whoever has the means later |

The Sea Duck should be the first product of an engineering capability that can go on to make other vehicles. The aircraft leads. A tool becomes shared infrastructure only after a real task has used it.

## Other people already did the experiments

The United States spent decades towing flying-boat hulls through tanks, and it published the measurements. If our calculations can predict those results, we have a reason to trust them on similar shapes.

| Test | Why it matters to us | State |
|---|---|---|
| Sikorsky S-40 hull, 1934, [TN 512](https://ntrs.nasa.gov/citations/19930081307) | 321 readings already in our files | [Compared](../../validation/V-01_s40-hull/README.md). Our formulas fail near takeoff speed |
| Savoia S-55-X hull, 1938, [TN 635](https://ntrs.nasa.gov/citations/19930081474) | From a real twin-boom flying boat, with hull dimensions | To do first |
| Latécoère 521 hull, 1941, [TN 836](https://ntrs.nasa.gov/citations/19930081590) | 1/10-size model with a long rear hull | To do |
| Convair Skate 7, 1949, [RM SL9H31](https://ntrs.nasa.gov/citations/20050030039) | Landing and takeoff in waves, 1/13 size | To do |
| Wings, flutter, panels and landing loads | Six more cases in the [validation list](../../validation/README.md) | One tried and missed; five open |

NASA's records mark these four hull reports as public and free to use.

**The limit:** matching an old test shows that a method works for shapes and speeds like that test. It does not prove that our aircraft is safe, and nothing digital can make it airworthy.

## How we avoid endless research

Removing the physical conditions brings back a risk: a computer can produce reports forever. These rules replace them.

1. Every group names the decision it will settle, and leaves something that runs, a checked dataset or a settled question.
2. **Predictions are saved before anyone looks at the answer.** Some test data stays hidden from whoever adjusts the method.
3. Every miss is published. Adjusting a method until it matches does not count as a pass.
4. A serious open finding blocks the next step until evidence settles it, or the project lead accepts it in writing.
5. **Wave 2 waits** until one tank test has been predicted this way. The method must meet its pass mark, or we write down where it cannot be used.
6. **Wave 3 waits** until one aircraft meets a useful mission even if it comes out heavy, or we record that the mission or layout must change.

## The groups

### Finished: a lighter, slicker airframe

**Result:** a slimmer aircraft of about 6,200 kg, not yet drawn. See the [summary](airframe-think-tank/README.md).

This is still the most important work. The best trial aircraft is 7,059 kg empty, and the full mission needs about 5,760 kg. The group sorts the 1,300 kg gap into real savings, items left ashore and errors in our estimate. It also compares different layouts, so today's shape may not survive.

### Wave 1

| | Claims check, 3 agents | Virtual test laboratory, 6 agents |
|---|---|---|
| **Decision** | Which results can we rely on, and what could sink the project? | Which of our methods can we trust, and where? |
| **Members** | Claims and sources; failure analyst; skeptic | Test finder; water; air and stability; structure; laboratory builder; skeptic |
| **Delivers** | A register that marks each main claim as assumed, calculated, simulated, matched to a published test, rejected or replaced. The weight gap sorted by cause. A story of failure in 2032 and how to prevent it | Old tests rebuilt as files that run with one command, on the baseline computer. Predictions, misses and safe ranges for each method. A ranked list of tests worth adding |
| **Done when** | A stranger can trace 20 claims | At least two hull tests and two other tests run from start to finish |
| **For the project lead** | Trace five claims by hand | Copy one table from an old report and compare it with ours |

### Wave 2

| | Missions and baseline aircraft, 5 agents | Machine-readable aircraft and build package, 4 agents |
|---|---|---|
| **Decision** | Which mission comes first, at what size? | What is the smallest useful digital record of a part? |
| **Delivers** | Missions as input files, including no fuel at the destination. One baseline aircraft with ranges, and a list of goals that conflict | One part carried from requirement to shape, strength, print file and inspection plan. Existing standards first. Files a workshop could quote from |
| **For the project lead** | Work out one trip's fuel | Change one dimension and follow the effects |

### Wave 3

**Energy, future technology and advanced propulsion, 5 agents.** It gives each technology its maturity today and an estimate for 2028, 2030, 2032 and 2035, with a trigger and a fallback. Unusual propulsion ideas stay separate, each graded by evidence and given an energy and momentum account. The aircraft never depends on them.

Schedules and success levels do not need a group. One page, updated after each wave, is enough.

## Token cost

Today's groups used about 200,000 to 240,000 tokens per agent. The first version of this plan had 44 agents. This one has 23, so expect roughly **5 million tokens** instead of 9 to 11 million. Wave 1 is about 2 million.

## The physical track, for later

These are optional. No step above waits for them.

- **A 1/12-scale radio-controlled seaplane:** 1.91 m span, 5.0 kg, leaving the water at 21 knots. The current hull is 282 mm wide at that scale, which suits a home printer with a bed of about 300 mm. Predictions and drawings can be prepared now.
- **Full-size parts** need an outside shop with industrial equipment.
- Floating and towing need calm water and permission to use it.
- Any flight in the US must follow [FAA rules](https://www.faa.gov/uas/recreational_flyers) for registration and testing.

## Open question

What is the first aircraft's mission? We suggest 500 kg over 200 nm.
