# Next work, split so that it can run in parallel

*Written 2026-12-30. Each job below can be done by one person or one AI agent without waiting for the others in its group.*

## Where we stand

The main design is a 17-tonne amphibious aircraft in two versions, kerosene and hydrogen fuel cells, [on one airframe](../analysis/AP-030_two-versions-one-airframe/README.md).

**Group A is finished.** Each result was repeated in a clean copy before it was accepted.

| Job | Answer |
|---|---|
| A1. [Wing and wheels](../analysis/AP-028_wing-and-wheels/README.md) | The aircraft is likely about 200 kg heavier than we thought: 10,770 kg empty. The planning weight stays at 11,640 kg. The strut is optional |
| A2. [Leaving the water](../analysis/AP-029_leaving-the-water/README.md) | Very likely, by calculation, in calm water. Bouncing is open |
| A3. [Two versions, one airframe](../analysis/AP-030_two-versions-one-airframe/README.md) | Kerosene and fuel cells balance on one airframe. Hydrogen turboprops do not. Fuel cells must become more compact |
| A4. [Small compressor](../analysis/AP-031_small-compressor/README.md) | About half of the hoped gain is within reach |
| A5. [Island stop](../analysis/AP-032_island-stop/README.md) | A still hydrogen tank must be tended within an hour |
| A6. [Crash cloud](../analysis/AP-033_crash-cloud/README.md) | Gas can collect in the hold and the pod skin. Survival is not shown |
| L1. [Shared power](../analysis/AP-034_shared-power-failures/README.md) | Three sections in three places, and motors set back from the propellers |

**What this does to cargo.** Added up by hand, on an expected day at the most likely weight, kerosene falls from 2,210 to about 1,930 kg, or 1,830 if built ready for conversion. Fuel cells fall from 3,890 to about 3,520 kg. At the cautious planning weight, kerosene carries about 1,000 kg, just at the goal, or 900 if built for conversion. Job B1 will calculate this properly.

## Group B: next

| Job | Waits for | It settles |
|---|---|---|
| **B1. One aircraft, revision 3** | nothing now | Puts every group A result into one design and one set of numbers, with the strut decision. **Do this first,** because the other jobs should use it |
| **B2. Climb on one engine** | nothing | Predict a second aircraft. We [missed the first](../validation/V-16_cn-235/README.md), and this rule limits takeoff weight |
| **B3. Bouncing and landing loads** | B1 for our hull | Two sealed tests: the [bouncing limits of NACA's long hulls](https://ntrs.nasa.gov/citations/19930093044), and the JRS-1 landings (V-08) |
| **B4. Pod, wake and radiators** | B1 | Drag of a published pod and of a ducted radiator, then the pod's wake on our tail |
| **B5. Gas drawn from a still hydrogen tank** | nothing | The fix for the island stop rests on it, and no test has checked it |
| **B6. Hydrogen entering the hold** | B1 | A flow simulation, after the program matches a published spill beside a building |
| **B7. Compact fuel cells** | nothing | The best published size for each kilowatt, and a housing that fits. Without it the hydrogen version does not fit |
| **B8. Flutter of a whole model** | B1 | A published model with engines and booms. Needed before any claim about our booms |
| **B9. A trip in real time** | B1, B5 | A power system that warms up, changes load and loses parts, stepped through a whole flight |

B1, B2, B5 and B7 can start together. The rest should follow B1.

**Kept for later:** the hydrogen tank wall and foam, tip-gap control in the small compressor, and a hydrogen turboprop with its turbines at the front.

## Group C: towards something an engineer can review

| Job | Waits for | Result |
|---|---|---|
| **C1. Rules to evidence** | B1 | Each of the 65 topics that drive the design, linked to a calculation or marked "missing" |
| **C2. Inside structure** | B1, B3 | Frames, spars and floor sized for the loads, then weighed again |
| **C3. A stranger repeats it** | B1 | Somebody new runs the main results from the instructions alone |

## Rules that keep parallel work safe

1. **One owner for each folder.** Nobody edits another job's folder.
2. **Shared files belong to the lead:** this page, `decisions.md`, `problems.md`, the index pages, `source-log.csv` and `cases.json`. Each job hands in its proposed changes as text.
3. **Seal, then look.** Save the prediction and its pass mark, and push them to Git before opening the measured results. Hide answers when reading inputs from the same report.
4. **One heavy job at a time on a computer.** Only one job uses 3D or flow tools. The others should stay below 1 GB.
5. **Stop at the answer.** A clear miss is a finished job. Write down where the method cannot be used, then stop.
6. **Report in one page:** the answer first, then test result, effect on cargo, limits and proposed edits.
7. **Two checkers must not both delete.** Only the lead removes duplicates.

## Work for researchers and brainstormers

These need no engineering tools, and they feed groups B and C.

| Job | Useful result |
|---|---|
| **R1. Find test data** | For B2 to B8: public reports with both shape and measurements. Give the link and page, but **not the measured answers**, so that our predictions stay blind |
| **R2. More ways past the obstacles** | For each of the [twenty unsolved problems](research/breakthrough-think-tank/frontier.md): new mechanisms, why each could work, and what would break it |
| **R3. Borrowed solutions** | Other industries that already solved one of the twenty, and what changes at our size |
| **R4. Ideas that help each other** | Pairs where one part's waste or weakness is another's need |
| **R5. Questions we have not asked** | Missing risks, rules, users and parts, ranked by the harm they could do |
| **R6. Rival filer** | For each [published idea](prior-art/index.md): the narrow version that somebody could still patent, and the text that would prevent it |
| **R7. Mission and people** | Who needs these flights, what they carry, and what the islands allow |
