# Can the equipment go on a diet?

*Research report. Started 2026-12-29 17:18 CST, finished 2026-12-29 17:26 CST. Later corrections are in [decisions](../../decisions.md).*

**Yes, by about 580 kg (350 to 790) with equipment that is already flying, if we give up the built-in ramp, the heated hold and flight in known ice.** Keeping those three leaves about 340 kg (210 to 460). Another 440 kg may only be error in our weight formulas, so we should not spend it yet. Equipment alone does not close the 1,300 kg gap.

Every item, with its source and price, is in [equipment-diet.csv](../../../data/airframe/equipment-diet.csv). To repeat the sums:

```bash
python3 -B data/airframe/equipment_diet.py
```

## Three kinds of saving

Savings are in kg from the 7,220 kg concept, and include the 5% growth allowance. Brackets put every item at its low end, then every item at its high end. Each row includes the row above it.

| Technology case | Removed | Moved to a kit or the shore | Corrected estimate |
|---|---|---|---|
| Proven: in certified aircraft today | 444 (268 to 609) | 136 (79 to 178) | 444 (205 to 604) |
| Improved: plausible for 2032 | 570 (318 to 808) | 136 (79 to 178) | no change |
| Radical: no wheels in flight | 570 (318 to 808) | 556 (425 to 724) | no change |

The best candidate from [AP-005](../../../analysis/AP-005_closure/README.md) already has smaller propellers. From its 7,059 kg, the proven removed and moved savings are 514 kg (304 to 698). We claim no drag saving.

## Line by line

These figures leave out the growth allowance. Engine systems, fuel system (197 kg together) and nacelles (149 kg) are unchanged and unchecked.

| Group | Now, kg | Is the formula right? | After, kg | What changes |
|---|---|---|---|---|
| Wheels | 639 | Probably too heavy | 460 | Nothing. This is a correction |
| Engines | 442 | Right: 221 kg each on the [data sheet](https://www.easa.europa.eu/en/downloads/7669/en) | 442 | Nothing yet |
| Floor, ramp, doors | 363 | Unknown | 258 | A watertight door that lifts, with loose ramps |
| Furnishings | 315 | Somewhat heavy | 150 | A bare hold |
| Propellers | 300 | Too heavy | 160 | 63 kg from size, 77 kg correction |
| Electrics | 291 | Too heavy | 206 | Correction |
| Air and anti-ice | 211 | About right | 86 | Heat the cockpit only; no ice approval |
| Controls, hydraulics | 195 | Hydraulics look heavy | 165 | Small electric units |
| Avionics | 181 | Too heavy | 100 | Correction |
| Floats | 136 | Unknown | 96 | Half the volume |
| Anchor gear | 36 | Unknown | 11 | Kit |

**Wheels.** Some floats are sold both with and without wheels, so the difference shows what retracting wheels weigh. On a [Twin Otter](https://dehavilland.com/wp-content/uploads/2026/07/DHC_Twin_Otter_300-G_FLOATS_V2_Digital.pdf) it is 287 kg, or 5.1% of takeoff weight. Five aircraft give 397 to 487 kg at our weight. The PBY-5A flying boat, whose wheels fold into the hull sides as ours do, suggests 517 to 579 kg. We found no weights for single-wheel or trailing-link legs.

**Propellers.** A certified [five-blade propeller](https://www.easa.europa.eu/en/downloads/7839/en) weighs about 74 kg without its spinner. It is approved for 954 kW at up to 2.70 m across, and our engine gives 783 kW. Fit with our engine still needs a vibration test.

**Smaller engine.** A TPE331-10 is listed at [175 kg and 700 kW](https://en.wikipedia.org/wiki/Honeywell_TPE331). Two would save 92 kg but cost about 1.9 points of climb on one engine, and the candidate has only 0.4 to spare. Look again when the aircraft is lighter.

## What must stay

- 80% spare buoyancy, and staying upright after flooding: [14 CFR 23.2310](https://www.law.cornell.edu/cfr/text/14/23.2310). Rerun the float sum if the hull narrows.
- A second way to lower the wheels where failure would be hazardous, and reliable brakes: [23.2305](https://www.law.cornell.edu/cfr/text/14/23.2305).
- A cabin fire extinguisher the pilot can reach: [23.2325](https://www.law.cornell.edu/cfr/text/14/23.2325).
- Ice protection, if we ask for approval to fly in ice: [23.2540](https://www.law.cornell.edu/cfr/text/14/23.2540). Rubber ice boots are glued on, so they are not an overnight kit.
- Rafts, life jackets and a beacon on long water crossings: [91.509](https://www.law.cornell.edu/cfr/text/14/91.509). These count against payload.

We read summaries of these rules.

## How the method did on a real aircraft

I wrote down five Twin Otter equipment weights at 17:22:45, then opened [NASA's breakdown](https://ntrs.nasa.gov/citations/19810010566) (pages V-1-20 and V-1-24). I already knew that its equipment total was about 200 kg under our formulas.

| Group | My parts list | Our formula | Real, kg |
|---|---|---|---|
| Fixed wheels | 281 | 273 | 275 |
| Electrics | 141 | 220 | 156 |
| Avionics, instruments | 120 | 137 | 61 |
| Air, heat, anti-ice | 75 | 159 | 197 |
| Furnishings | 270 | 423 | 356 |
| Sum | 887 (-15%) | 1,213 (+16%) | 1,045 |

**My method missed badly on three of five groups.** I had expected the air and anti-ice formula to be too heavy, and it was not. I then dropped that correction and raised our furnishings estimate from 120 to 150 kg.

There is a second warning. With NASA's real groups put in, our Twin Otter total goes from 0.6 points too light to 3.6 too light. A point is 1% of takeoff weight. Heavy equipment estimates were hiding light structure estimates.

I also applied the wheel, electrical and avionics corrections to ten real aircraft. The typical miss only fell from 8.0 to 7.5 points. So the corrected 444 kg may reappear in the wing or hull.

## The part to build, and the measurement that could prove us wrong

The part is one bay of cargo floor, 1.0 m long and 2.2 m wide: two aluminium beams 120 mm deep under a honeycomb panel.

| Prediction | Value | Range | Status |
|---|---|---|---|
| Bay weight | 23 kg | 18 to 29 kg | Calculated, with an estimated panel |
| Sag under a still 1,000 kg pallet | 7.5 mm | 6 to 11 mm | Calculated two ways |
| Retracting wheels, complete | 460 kg | 380 to 580 kg | Inferred from others' weights |

Build one bay, weigh it, load it with sandbags on a pallet and measure the sag. We estimate a few hundred dollars. More than 29 kg would weaken the case for a 258 kg floor and door. For the wheels, the cheapest test is to weigh a set removed from an amphibian of similar size.

## Rejected for now

| Option | Why | Reconsider if |
|---|---|---|
| Bolt-on beaching wheels | Saves about 400 kg more, but there are no runway landings | We build a water-only test aircraft first |
| Fixed wheels | Drag, and a hazard on water | A tow test shows otherwise |
| Wheels in floats or side shoes | Active patents | A patent lawyer clears it |

Our wheels still fold into closed hull-side wells, the [open route](../open-alternatives.md) that needs a patent lawyer's check.

## Not verified

- Door, frame, furnishings and electrical weights are estimates.
- The King Air figure behind the avionics estimate is a trade-article claim.
- Some Wipaire float weights came from search excerpts. We opened only the Caravan table.
- Spray wear, float strength in waves and cargo fire class are unchecked.
