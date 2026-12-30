# Weight and balance: does the concept close?

*Research report. Started 2026-12-29 16:33 CST, finished 2026-12-29 16:44 CST. Later corrections are in [decisions](../../decisions.md).*

**No. As drawn, the aircraft is too heavy for its mission.** Our best estimate of empty weight is 7,220 kg, or 84% of the 8,618 kg limit. Carrying 1,000 kg over 600 nm needs 5,775 kg or less. Balance does work on paper. The biggest cause we can fix is the very wide hull.

Empty weight is the aircraft with no people, cargo or fuel. A "point" below means one percent of takeoff weight, or 86 kg for our aircraft.

The working files are in [AP-001](../../../analysis/AP-001_empty-weight/README.md). Run `python3 sea_duck.py` there to repeat everything here. It needs only Python 3.9.

## How far to trust the method

The script adds up 20 groups of parts. Each is a published formula, mostly from NASA, multiplied by a factor fitted to the PBY-5A, Metro II and CV-600. I froze it at 16:38:46 CST, recorded its [fingerprint](../../../analysis/AP-001_empty-weight/results/frozen_v1.json), and then ran it on other aircraft.

| Test aircraft | Predicted | Published | Version 1 miss | Version 2 miss |
|---|---|---|---|---|
| Arava 201 | 3,677 kg | 3,999 kg | **-4.7 points** | -3.0 |
| Twin Otter 300, wheels | 3,327 kg | 3,363 kg | -0.6 | -0.6 |
| Seastar, first version | 3,259 kg | 3,289 kg | -0.6 | -0.6 |
| Seastar, new version | 3,391 kg | 3,800 kg | **-8.0** | -8.0 |

**The 3-point target was missed.** Minus means we predicted too light.

- **The test was not perfectly blind.** I may remember these weights. Before freezing I had seen the new Seastar's weight and two Twin Otter part weights, and I saw the rounded weight shares of all three before I estimated their body sizes. None was used to set a factor.
- **The published figures vary too.** The first Seastar's weight is derived, and the new one is a brochure figure. A Twin Otter 400 without an interior would be a +1.9 point miss.
- **Errors cancel.** NASA's partial [Twin Otter breakdown](https://ntrs.nasa.gov/citations/19810010566) (PDF pages 27 and 32) puts equipment about 200 kg below ours, so our structure is probably too light by a similar amount.
- **Version 2** corrects one fault found by the test: the formula gave short, fat bodies too little skin. Its score is not blind.

I then tried seven more aircraft whose weights I had already seen, with rough inputs. The Albatross, CL-215 and Skyvan came within 1 point. The SkyCourier missed by -5.1, the C-212 by +7.6, the Mallard by +10.3 and the Goose by +20.8. Across all ten types the spread is 8.5 points. The two groups lean opposite ways, so I applied no correction.

## Our aircraft

| Group | kg | Group | kg |
|---|---|---|---|
| Hull | 1,424 | Electrics | 291 |
| Wing | 1,264 | Air and anti-ice | 211 |
| Wheels and retraction | 639 | Engine systems, fuel system | 197 |
| Two engines | 442 | Nacelles (engine housings) | 149 |
| Booms | 398 | Avionics and instruments | 181 |
| Cargo floor, ramp and doors | 363 | Retracting floats | 136 |
| Furnishings | 315 | Controls, hydraulics | 195 |
| Propellers | 300 | Anchor gear | 36 |
| Tail | 296 | Extra paint, sealant, salt protection | 40 |

These add up to 6,876 kg. A 5% growth allowance (estimate) gives **7,220 kg, with an 80% range of 6,230 to 8,230 kg**. For comparison, the new Seastar and the Twin Otter on amphibious floats are both about 75% empty weight.

Nothing is added for 3D printing. Printed parts could be heavier until their strength is proven.

## Cargo and range

This assumes 130 knots, a 10-knot headwind, and reserves of 10% distance, 100 nm to an alternate and 45 minutes of holding. A negative number means the aircraft is over the limit even with no cargo.

| Empty weight | Cargo at 100 nm | 200 nm | 300 nm | 600 nm |
|---|---|---|---|---|
| Light end, 6,226 kg | 1,541 kg | 1,339 kg | 1,138 kg | 549 kg |
| **Best estimate, 7,220 kg** | **548 kg** | **345 kg** | **144 kg** | **-445 kg** |
| Heavy end, 8,226 kg | -459 kg | -661 kg | -862 kg | -1,451 kg |

The model gives the full mission about a 3% chance. As a generous check, I took off the 8 points by which the method overpredicted four real amphibians. The aircraft would then carry about 280 kg over 600 nm.

## Balance

Positions are fractions of the average wing chord, the wing's front-to-back depth (2.71 m), measured from its front edge.

| Loading | Balance point |
|---|---|
| Empty | 20.8% |
| Crew only | 15.6% |
| Crew, full fuel, no cargo | 18.5% |
| 1,000 kg forward, full / low fuel | 14.0% / 13.9% |
| 1,000 kg aft, full / low fuel | 25.5% / 25.5% |

"Full" means fuel up to the weight limit. With 1,000 kg aboard, that is only about 200 kg, far too little for the mission.

**Proposed limits: 12% to 27%.** The rear limit keeps the aircraft from tipping onto its tail on the main wheels. Stability would allow about 52%, according to member 3's [first results](../../../analysis/AP-003_stability-and-loads/stability.json). The centre of a 1,000 kg load must stay between 7.1 and 10.5 m from the nose. A 2.5 m long load fits those limits anywhere in the assumed hold. Part positions are estimates from an empty shell, so allow about 4 percentage points of chord either way.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| The hull is 3.4 m wide and high | 2.6 m wide by 2.8 m high saves about 520 kg | Check that the hold, floating and water takeoff still work |
| The wing carries itself without struts | Struts save about 240 kg but add drag, not counted here | Drag calculation, then a wing beam model |
| The wing is large | 50 m² saves about 190 kg, but needs a faster takeoff | AP-002 takeoff run |
| Heavy propellers | Four blades, 3.0 m across, save about 70 kg | Maker's quoted weight, AP-002 thrust |
| The method is off by up to 21 points | Replace formulas with calculated parts, starting with hull, wing and booms | Rebuild the PBY-5A hull weight from its itemized list within 10% |

All four changes together give about 6,240 kg, or 72%. That aircraft carries about 470 kg over 600 nm or 1,290 kg over 200 nm. To meet the full mission it would need a takeoff weight of about 9,600 kg. The present shape would need about 11,450 kg. Both exceed the 8,618 kg limit for the small-aircraft rules.

**Recommendation.** Redraw the hull around the cargo, then rerun this package. Until then, plan around roughly 500 kg over 600 nm, or 1,000 kg over 300 nm, and treat both as goals for the redesigned aircraft. No patent stood in the way of this work.

## Not verified

- Tail areas, body widths, propellers and speeds for several comparison aircraft are estimates. The Metro II and CV-600 tail areas come from a rule of thumb.
- Two textbook formulas (propeller weight and the wing's thickness term) are recalled, not opened.
- No person has checked the formulas against their source pages.
- The engine is a stand-in with the weight and power of a PT6A-60A. No engine has been chosen.
