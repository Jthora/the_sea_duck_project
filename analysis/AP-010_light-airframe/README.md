# AP-010: do all the savings still work in one aircraft?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

1. **Claim.** With technology already in certified aircraft (PROVEN), one twin-boom amphibian of 8,618 kg weighs about 5,900 kg empty and carries 500 kg over 200 nm and 1,000 kg over 300 nm, with full reserves. **Supported by calculation only.** The claim that it carries 1,000 kg over 600 nm is **not supported**: it misses by about 150 kg.
2. **Decision.** Which shape and mission the project draws next. If the weight is wrong by 500 kg, the 300 nm mission fails.
3. **Requirement.** GOAL-4, GOAL-5, AC-1, AC-4, AC-5, AC-6, AC-14, problems P1 to P3 and P9.
4. **Design.** [cases.json](inputs/cases.json), using the hull in [AP-006](../AP-006_hull-shape/README.md). The project has no commit yet.
5. **Method.** AP-005's checks, copied, with the members' weights and drag in place of its formulas. Structure is weighed two ways and averaged: AP-001 formulas times [member 4's multipliers](../../data/airframe/materials-and-joints.csv), and [AP-008's](../AP-008_structure-weight/README.md) sums from loads. Drag is [AP-007's](../AP-007_drag/README.md) part list on the new shape, times 1.15 as in that package. The wing, booms and tail slide along the hull until the balance has the most margin.
6. **Inputs.** All in `cases.json`. The ones that matter most:

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Weight method error | 8.5% of takeoff weight | kg | AP-001, ten aircraft | one standard deviation |
   | Share of the promised material saving that arrives | 0.86 | | Member 4, NASA parts | PROVEN -0.45 to 1.7 |
   | Drag scale on the bare part sum | 1.15 | | AP-007 | 0.95 to 1.40 |
   | Rear stern drag | 0.15 | m² | average of two readings of one rule | 0.01 to 0.30 |
   | Share of each drag fix that works | 0.9 | | estimate | 0.4 to 1.1 |
   | Stern cover hinges and latches | 35 | kg | estimate | |
   | Legs, kneeling, loose ramps | 50 | kg | member 1, estimate | |
   | Better flaps, IMPROVED and RADICAL | 30 | kg | estimate | |

7. **Assumptions.** Calm fresh water, sea level, 15 °C. The takeoff sum uses a 2.50 m bottom width, member 1's equivalent; the real one is 2.01 m, which could be kind to us. Hull and hold keep their size when the aircraft is made smaller.
8. **Verification.** `closure.py --self-check` passes. The cargo sum agrees with AP-005's within 2 kg. Member 2's hull drag (0.69 m²) and member 1's (0.68 m²) agree for the new hull, though both belong to the same family of methods.
9. **Validation.** [real_aircraft.txt](results/real_aircraft.txt). Averaging the two structure methods misses real parts by 22% (formulas 23%, loads 28%), and by up to 37% light on a small tail. On the SkyCourier, which has our takeoff weight, the cargo sum gives 400 nm with 2,268 kg at 200 knots; a distributor lists 400 nm without saying how it was measured. The prediction was written first, but a similar figure was half remembered.
10. **Result.** [aircraft.txt](results/aircraft.txt), [checks.txt](results/checks.txt), [payload_range.csv](results/payload_range.csv), [waterfall.csv](results/waterfall.csv).
11. **Sensitivity.** Weight method error, then material savings, then drag.
12. **Limits.** Not for building or flying. No spray, waves, flutter, fatigue, icing, or landing-leg design.

**Run it again**
```bash
source tools/setup/activate.sh
python analysis/AP-010_light-airframe/integrate.py           # everything, 2 minutes, 0.3 GB
python analysis/AP-010_light-airframe/integrate.py --quick   # no random draws, 30 s
python analysis/AP-010_light-airframe/integrate.py --test    # real aircraft only, 2 s
python analysis/AP-010_light-airframe/draw.py                # the picture, 5 s
```

## Where members disagree

| Question | Values | Used, and why |
|---|---|---|
| Hull weight, new shape, metal | 1,010 kg (formula), 1,168 (member 1's parts), 1,446 (loads) | 1,228, the average of formula and loads. The formula cannot see water pressure; the loads method read 12% heavy on the PBY-5A |
| Carbon wing | 961 kg (formula and multiplier), 729 (loads) | 845. The loads method was up to 44% light on real wings |
| Wing struts | Save 221 kg (formula), save nothing (loads) | Kept. The average saves 110 kg for 0.07 m² |
| Drag of the new shape before fixes | 1.71 m² (AP-005's rates), 2.53 (member 6 with its shortfall), 2.78 (member 2) | 2.78, because it was tested on the most aircraft and is the most cautious |
| Carbon hull in PROVEN | Member 4 yes, member 3 no | No. Carbon saves nothing on the bottom, and salt makes repair harder |
| Cost of twin booms | 276 kg and 0.19 m² (member 6), 75 kg and 0.09 m² (member 3) | Both shown. Booms kept |
| Distance between main wheels | 3.1 m (member 1), 3.6 m (here) | 3.6 m. Member 1 used a shortcut for the balance point |
| Spare thrust on the water | 36% (member 1's width), 19% (member 6's rule) | Both shown. The target is 25% |
| Equipment corrections, 444 kg | Member 5 says do not spend them | Not spent |
| Half-size side floats | Saves about 40 kg; member 5 warns against it on a narrow hull | Not taken |

## Changes we recommend

Nothing below has been done.

| File | Change |
|---|---|
| `models/concept/concept.py` | SPAN 25.0; FORE and AFT from `hull_stations_m` in AP-006's `stern_deck.json`, divided by the span; STEP_X 0.3206; WING_X 0.3058; WING_Z 0.1302; ROOT 0.1113; TIP 0.0730; BOOM_Y 0.1420; ENGINE_Z 0.1388; PROP_X 0.2096; PROP_D 0.1076; BLADES 5; tailplane quarter-chord 0.6928, chord 0.0418. The nacelle, boom and fin tables use fixed numbers and must move with the wing. Add struts, main wheels 3.6 m apart, door and lifting cover |
| `requirements/1-project-goals.sdoc` | GOAL-4: 500 kg over 200 nm as the promise, 1,000 kg over 300 nm as the target, 600 nm as a later goal. The owner decides |
| `requirements/2-aircraft-requirements.sdoc` | Add: load is three Euro pallets, not the 2.24 m military pallet; rear edge 0.30 m above still water; main wheels at least 3.6 m apart or proof of less. AC-14: the reason given, "the rear ramp may be under water", no longer applies |
| AP-001 | Drag 2.1 to 3.2 m² for the concept; note that the 18% strut saving is recalled and member 3 finds none; add the certified propeller weight as a second value |
| AP-002 | Repeat NACA's 1948 flying-boat takeoff, which the present sum wrongly fails; add tank data for narrow hulls |
| AP-003 | Rerun flutter with carbon booms and the new tail position |
| AP-005 | Read hull stations from a file; replace the drag rates per m² of skin with AP-007's part list; take cockpit, hold and door positions from the hull file |
| `docs/decisions.md` | Correct the 2.1 m² drag area; record that the struts' saving is disputed and that the wheels need about 3.6 m, not 3.1 m |
| `docs/research/README.md`, `analysis/README.md`, `data/source-log.csv` | Add this package, the seven reports and the sources the members list |
