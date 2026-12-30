# Next work, split so that it can run in parallel

*Written 2026-12-30. Each job below can be done by one person or one AI agent without waiting for the others in its group.*

## Where we stand

The main design is a 17-tonne amphibious aircraft in two versions, kerosene and hydrogen, on one airframe. On paper the kerosene version carries [about 1,100 to 2,200 kg](../analysis/AP-022_generator-2/README.md) from Ecuador to the Galápagos and back. Four questions could still sink it:

| Question | Why it matters most |
|---|---|
| What does it really weigh? | Our cautious and most likely weights differ by about 1,080 kg, and so does the cargo |
| Can it leave the water? | [Not proved](research/virtual-lab/5-skeptic.md). Our hull is longer and more heavily loaded than any hull we have tested our sums on |
| Do both versions fit one airframe? | The hydrogen pod, its balance and the paths of broken propeller blades have only been estimated |
| Is a hydrogen crash survivable? | A bad answer would move the tank and change the design |

## Group A: ready to start

Six jobs. None needs a result from another.

| Job | Folders it owns | Test to predict before looking | It settles |
|---|---|---|---|
| **A1. Weigh the wing and the folding wheels** | `validation/V-19_*`, `analysis/AP-028_*` | Published weights of one strut-braced wing, and of landing gear that folds into a hull or body, within 15% each | Whether planning weight can fall from 11,640 kg towards 10,560. Also whether the wing strut pays |
| **A2. Leave the water** | `V-20_*`, `AP-029_*` | The Latécoère 521 hull, [NACA TN 836](https://ntrs.nasa.gov/citations/19930081590): drag within 15% at the hump and 25% near takeoff | Takeoff limit from water, with an honest range, or the hull change it needs |
| **A3. Draw both versions on one airframe** | `AP-030_*`, `models/large/` | None. Checks are geometric: repeat today's numbers with the pod removed | Pod place, blade zones, nacelle room, and one wing position that balances both |
| **A4. Find a better small compressor** | `V-21_*`, `AP-031_*` | Efficiency at several tip gaps of a small 6:1 NASA compressor, [TM X-3552](https://ntrs.nasa.gov/api/citations/19770018140/downloads/19770018140.pdf) or [TP-1091](https://ntrs.nasa.gov/api/citations/19780003059/downloads/19780003059.pdf), within 2 points | Whether [580 kg of cargo](../analysis/AP-027_heat-saving-turboprop/README.md) is within reach, and by which route |
| **A5. Seal the hydrogen tank on the island** | `V-22_*`, `AP-032_*` | Pressure rise in NASA's [4.89 m³ hydrogen tank](https://ntrs.nasa.gov/citations/19920009200), within 25% | How long the aircraft can wait. NASA reports that pressure rose several times faster than a well-mixed sum, which is the kind of sum we use |
| **A6. Follow the hydrogen after a crash** | `V-23_*`, `AP-033_*` | Cloud size in a published large hydrogen spill, within a factor of 2. Find the measured report first | Whether gas can collect between pod, wing and hull |

**The lead works alongside on L1:** a search of every single failure in the shared power system (`AP-034_*`), and a hostile check of each result as it arrives.

**If only three can run,** choose A1, A2 and A3. They decide the airframe that every other study uses.

## Group B: after group A

| Job | Waits for | It settles |
|---|---|---|
| **B1. One aircraft, revision 3** | A1, A2, A3 | Combines the results into one frozen design. The generator then uses the new weight and water limit |
| **B2. Climb on one engine** | nothing | Predict a second aircraft. We [missed the first](../validation/V-16_cn-235/README.md), and this rule limits takeoff weight |
| **B3. Landing loads** | A2 | V-08: the JRS-1 landings. They size the hull skin |
| **B4. Pod drag and radiator drag** | A3 | Two wind-tunnel predictions. Pod drag is worth about 290 kg |
| **B5. Hydrogen tank wall and foam** | A5 | The cracking temperature of thin and thick carbon layers, and the weight of a third flown tank |
| **B6. A trip in real time** | A5, L1 | A power system that warms up, changes load and loses parts, stepped through a whole flight |
| **B7. Flutter of a whole model** | A1, A3 | A published model with engines and booms. Needed before any claim about our booms |

B2 waits for nothing, so it can replace any job in group A.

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
4. **One heavy job at a time on a computer.** A3 may use the 3D tools. The others should stay below 1 GB.
5. **Stop at the answer.** A clear miss is a finished job. Write down where the method cannot be used, then stop.
6. **Report in one page:** the answer first, then test result, effect on cargo, limits and proposed edits.
7. **Two checkers must not both delete.** Only the lead removes duplicates.

## Work for researchers and brainstormers

These need no engineering tools, and they feed groups B and C.

| Job | Useful result |
|---|---|
| **R1. Find test data** | For B2 to B7: public reports with both shape and measurements. Give the link and page, but **not the measured answers**, so that our predictions stay blind |
| **R2. More ways past the obstacles** | For each of the [twenty unsolved problems](research/breakthrough-think-tank/frontier.md): new mechanisms, why each could work, and what would break it |
| **R3. Borrowed solutions** | Other industries that already solved one of the twenty, and what changes at our size |
| **R4. Ideas that help each other** | Pairs where one part's waste or weakness is another's need |
| **R5. Questions we have not asked** | Missing risks, rules, users and parts, ranked by the harm they could do |
| **R6. Rival filer** | For each [published idea](prior-art/index.md): the narrow version that somebody could still patent, and the text that would prevent it |
| **R7. Mission and people** | Who needs these flights, what they carry, and what the islands allow |
