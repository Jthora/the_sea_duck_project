# Shorter disclosures: sensing, software and controls

| | |
|---|---|
| Disclosure number and version | IDEAS-INTELLIGENCE, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by AI systems |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Flying boats and amphibious aircraft: sensing, software and controls |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

These 16 ideas are shorter than a full disclosure. Each gives the problem, how the idea works, sizes, variations and a test. Problem numbers such as P3 refer to the [problem list](../problems.md). Some ideas may later get a full disclosure of their own. Every number is an estimate unless a source is given.

## INV-A01: Wheel and water check using one laser, a chart and the pilot's choice

**Problem.** Landing on water with a wheel down can flip an amphibian. Present warnings either nag at every landing or need two different light or radio beams. Supports the retractable-wheel working choice.

**How it works.**

Three independent votes say what is below: LAND, WATER or UNKNOWN. Vote 1 is one near-infrared laser rangefinder of a single wavelength, stepped or spread over 5 to 9 beam angles from straight down to about 30 degrees. For each angle the computer keeps, over 1 to 3 seconds, the fraction of pulses with no echo and the scatter of echo strength. Smooth water returns a strong echo near vertical and few echoes at slant angles; land returns echoes at most angles; rough water lies between and is separated by range scatter that moves in time. Two thresholds on (slant echo fraction divided by vertical echo fraction) give WATER or LAND, and anything between gives UNKNOWN. Vote 2 is the satellite position looked up in a stored land-water map, with a buffer strip along every shore marked UNKNOWN because tide and river level move it. Vote 3 is the pilot's selector, WATER or RUNWAY, set before descent. Each wheel and each door reports its position with its own two switches, so one wheel left down is seen. Between about 150 m and 15 m height the logic compares the votes with all wheels. If at least two votes agree, none disagrees, and all wheels match, it says one short phrase, such as 'water, wheels up', once. If any known vote disagrees, or one wheel differs from the others, it gives a different sound and names the fault: 'left wheel down' or 'chart says land'. If two votes are UNKNOWN it says so. It never moves the wheels itself. The radar or radio height sensor may trigger the check by height, but its echo is not used to decide the surface.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Beam angles | 5 to 9 angles between 0 and 30 | degrees | Where slant echoes from smooth water disappear; to be measured |
| Laser wavelength | one value, 850 to 1,550 | nm | Common eye-safe rangefinders |
| Slant/vertical echo ratio for WATER | below 0.2 to 0.4 | ratio | Starting guess for tests |
| Same ratio for LAND | above 0.6 to 0.8 | ratio | Starting guess for tests |
| Shore buffer | 30 to 200 | m | Tide, map error and river level |
| Check height | 150 down to 15 | m | Leaves about 2 to 3 minutes at 1 m/s descent, less on a steeper approach |

**Variations.**

- One spinning or nodding beam in place of fixed beams
- A camera with a polarising filter as vote 1
- Hull or keel touch sensor as a fourth, last-moment vote
- Tide gauge data shrinking the shore buffer
- Votes shown as three lights, with no sound when all agree
- Selector replaced by the runway chosen in the navigation unit
- Same logic for skis on snow or ice

**Why it may be better.** One laser is cheaper than two transceivers, and naming the exact wheel should reduce warnings that pilots learn to ignore. Benefit not yet measured.

**How to test it.** Digital: replay public airborne laser data over lakes and shore and count wrong calls. Physical: carry a hobby rangefinder on a tilt mount under a drone at 10 to 60 m over grass, tarmac, calm and rippled water.

**Closest earlier work found.**

- [US6927702B2 Landing gear warning system (expired)](https://patents.google.com/patent/US6927702B2/en). Compares a surface sensor with wheel position. It does not combine three independent votes or use the fraction of missing laser echoes across several angles
- [US4516124A Wheel position warning system (expired)](https://patents.google.com/patent/US4516124A/en). Asks the pilot to choose land or water. No surface sensor or chart
- [ISPRS Annals 2017: airborne laser and water-surface drop-outs](https://isprs-annals.copernicus.org/articles/IV-2-W4/123/2017/). Explains why smooth water gives missing echoes. Mapping work, not a landing warning

## INV-A02: Landing-direction ring coloured by predicted hull load, not wave height

**Problem.** P5. A wave-height number does not tell a pilot which way to land. The same waves can load the hull many times harder in one direction than another.

**How it works.**

The display is a ring around the aircraft symbol divided into 24 to 72 directions. Each is coloured by the share of the hull's allowed bottom load expected on landing that way. Inputs are the wave spectrum by direction (up to three wave systems, each with height, period and direction), wind, current, aircraft weight and planned sink rate. For each direction and each wave system the computer takes the wave slope s = pi x H / wavelength, the wave speed c, and the angle a between the track and the direction the waves come from, then forms the velocity square to the water, Vn = sink rate + (water speed + c cos a) x s x |cos a| + k x pi x H / T, where k is the chosen share of the vertical water motion. Water speed uses the headwind in that direction. Random phase is handled by drawing 200 to 2,000 wave combinations and keeping a high percentile of Vn. A stored table made beforehand by drop tests or water-entry calculation turns Vn, trim angle and weight into pressure on each hull zone. The worst zone's pressure divided by its limit sets the colour. Crosswind and one-engine limits are drawn as separate blocked arcs, so the crew sees which limit rules. Tapping a direction shows the worst hull zone, the length of water needed and the data's age. Colours fade to grey as the data gets old. The ring advises a person; it does not steer.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Directions | 24 to 72 | count | 5 to 15 degree steps |
| Wave height | 0.1 to 1.2 | m | Working range for this size; limit not yet set |
| Wave period | 2 to 12 | s | Lake chop to ocean swell |
| Percentile kept | 90 to 99.9 | percent | To be set with the certification basis |
| Sink rate | 0.5 to 2.0 | m/s | Glassy to normal landings |
| Load change with direction | about 7 to 12 times between into-wave and along-crest | ratio of Vn squared | Estimate, light hand calculation for this file; not modelled. 0.3 to 0.8 m waves, 36 m/s, 1 m/s sink, regular waves |

**Variations.**

- Spectrum from a moored buoy
- Spectrum from a hovering drone or low pass
- Forecast spectrum used when nothing is measured, shown hatched
- Paper card version: one ring per wave class
- Colour by passenger acceleration instead of hull load
- Same ring for takeoff, including spray reaching the propellers
- Second ring for one engine stopped
- After the first touch, compare measured with predicted load and advise continue or fly away

**Why it may be better.** Shows the reason for a direction in one glance and works on a paper card or a tablet. It could let a crew use water that a single height limit would refuse, once tests support it.

**How to test it.** Digital: run DualSPHysics or strip-theory water entry for one hull section at five Vn values, then compare the ring with random-wave landings. Physical: drop a printed V-panel at several angles into a small wave tank.

**Closest earlier work found.**

- [RU2070142C1 field of possible alighting courses, 1993](https://patents.google.com/patent/RU2070142C1/en). Overlaps a wind limit region and a wave limit region, each with a fixed limit. Does not predict load on the actual hull at the actual weight
- [RU2722811C1 radar method of alighting](https://patents.google.com/patent/RU2722811C1/en). Compares wave height with one limit and always lands square to the wave front
- [Sea Scout robot flying boat, 2006](https://flightglobal.com/flying-boat-uav-makes-a-splash-with-successful-water-landings/67778.article). Chose a landing path from laser wave heights. No hull-load table is described

## INV-A03: Weigh the aircraft and find its balance point while it floats

**Problem.** P7. Scales need a hard floor and wheel-leg sensors read nothing afloat, yet cargo is loaded at the water's edge.

**How it works.**

Four to six small pressure sensors sit in stilling tubes, 3 to 8 mm bore, open at the keel and hull corners, with one more sensor reading air pressure. A two-axis tilt sensor is fixed to the main frame. A water sample or a conductivity and temperature probe gives density. The hull drawing is turned into a table: for each draught, pitch and roll it holds displaced volume and centre of buoyancy, including the wing floats. The computer averages for 5 to 15 minutes, solves for the draught, pitch and roll that best fit all sensors, and reads weight = density x volume. The balance point lies on the vertical line through the centre of buoyancy, so lengthwise and sideways positions come from the same table. Mooring pull and wind push are handled by recording once with lines slack and by adding wind speed as a correction fitted during calibration. The fit residual is the health check: if one sensor disagrees with the others by more than a set amount, a tube is blocked or the hull is touching the bottom, and the result is refused. The crew sees weight, balance point, their uncertainty bars and the difference from the loading sheet. A large difference asks for a recount. After one calibration with known weights moved to three places, the table is adjusted by only two numbers, draught offset and tilt offset, so errors in the hull drawing stay visible.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Sensors | 4 to 6, plus 1 air | count | Three unknowns plus spare readings for the health check |
| Averaging time | 5 to 15 | min | Estimate, light hand calculation for this file; not modelled. 0.1 m chop needs several minutes to reach about 3 mm |
| Mean draught error sought | 2 to 5 | mm | Estimate, light hand calculation for this file; not modelled. about 28 to 38 kg per mm, so 3 mm is 85 to 115 kg, near 1.2% of 8,618 kg |
| Tilt error sought | 0.01 to 0.05 | degrees | Estimate, light hand calculation for this file; not modelled. 0.02 degrees is 11 to 14 mm of balance point, about 0.5% of a 2.7 m mean chord |
| Water density | 995 to 1,030 | kg/m3 | Fresh to sea water; ignoring it causes a 6 to 8 mm draught error |
| Tube bore | 3 to 8 | mm | Slows wave motion without blocking easily |

**Variations.**

- Ultrasonic sensors looking down from the wing or booms
- Painted draught marks read by a phone camera and averaged
- Air-bubble tubes so no sensor touches salt water
- Weighing between two known cargo moves to cancel fixed errors
- Taking the measurement in a floating dock with still water
- Radio link to a tablet, no cockpit wiring
- Use as a check only, with the loading sheet still governing

**Why it may be better.** Needs only cheap sensors and the hull drawing. It checks the loading sheet at a remote beach where no scale exists. Accuracy above is an estimate and is worse in waves.

**How to test it.** Digital: build the table from our hull and add simulated waves and sensor noise. Physical: a 1:10 printed hull in a tub with known weights, then a small boat.

**Closest earlier work found.**

- [US5547327A vessel draft and inclination (expired)](https://patents.google.com/patent/US5547327A/en). Pressure sensors on a barge. No aircraft balance limits, ground contact check or wave filter chosen from an accuracy target
- [US4872118A trim and stability monitoring (expired)](https://patents.google.com/patent/US4872118A/en). Ship system with a heeling device. No aircraft balance envelope
- [US5521827A aircraft weighing by leg pressure](https://patents.google.com/patent/US5521827). Works on wheels only

## INV-A04: Ramp permission from the sill's future height above the water

**Problem.** P3. Cargo rolling over a rear ramp sinks the stern at the moment the door is open. A door switch cannot know that.

**How it works.**

The controller unlocks the ramp and the watertight inner door only when the lowest sill edge will stay above the water through the whole of the next cargo move. It computes: margin = sill height now - drop caused by the next item at its worst position - wave allowance - uncertainty. Sill height now comes from hull draught and tilt sensors, or from two downward distance sensors at the sill corners. The drop is worked out with the item on the ramp tip, on the sill and at its final place: sinkage w/(density x waterplane area) plus tilt w x arm/(pitch stiffness) times the sill's distance from the centre of flotation, with a similar roll term for off-centre items. The wave allowance is the largest rise seen at the sill in the last 10 to 30 minutes multiplied by a factor, so a passing boat's wake counts. The crew enters or scans each item's weight; if unknown, the controller assumes the heaviest item permitted. A light strip on each door post shows green with the remaining millimetres, amber for 'move item forward first' or red. The controller also suggests the order of moves that keeps the largest margin, for example putting the first heavy item ahead of the balance point. If the measured sill falls faster than predicted after an item crosses, it calls for a stop: the item is heavier than stated or water is entering. With the power off, a mechanical lock keeps the inner door closed and a hand release with a clear float gauge remains.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Minimum margin to open | 75 to 250 | mm | Starting range; to be set by flooding calculations |
| Sill drop, 300 kg item at 6 m aft | 38 to 52 | mm | Estimate, light hand calculation for this file; not modelled. 12 m by 3.84 m waterplane |
| Sill drop, 1,000 kg at 5 m aft | 110 to 150 | mm | Estimate, light hand calculation for this file; not modelled. same waterplane |
| Wave record | 10 to 30 | min | Long enough to include wakes |
| Wave factor | 1.2 to 2.0 | ratio | Allowance for a larger wave than any yet seen |
| Stop limit on extra drop | 10 to 30 | mm | About sensor error plus one person walking |

**Variations.**

- Distance sensors at the sill in place of draught sensors
- Float switch at sill level as an independent backstop
- Inflatable or folding sill raised by the same logic
- Ballast or fuel moved forward automatically before a heavy item
- Printed lookup card for aircraft without the computer
- Same method for a side door or a bow door
- Ramp resting on a pontoon or beach, with contact detected by the tilt change
- Light strip replaced by a tablet or a spoken number

**Why it may be better.** Treats the next move, not just the present state. We found no aircraft system like it. It uses the same sensors as INV-A03 and INV-A07.

**How to test it.** Digital: move weights through a hydrostatic model of our hull and compare. Physical: a 1:10 printed hull with an open stern, sliding weights and wave paddle; record the first water over the sill.

**Closest earlier work found.**

- [US4395000A cargo door latch and lock](https://patents.google.com/patent/US4395000). Mechanical interlock between door and ramp; knows nothing about water
- [US5547327A automatic vessel loading (expired)](https://patents.google.com/patent/US5547327A/en). Controls loose cargo by draught; no door sill, waves or next-item forecast
- [US6811368 roll-on roll-off transfer](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6811368). Ramp between ships; found in search only

## INV-A05: Glassy-water landing as the simple backup for a learning autopilot

**Problem.** A learning system may choose better water landings, but nobody can yet prove it always behaves. It needs a backup that is simple enough to prove.

**How it works.**

The aircraft has a learning planner, a small checked monitor and two fixed backups. Backup A is a climb-away. Backup B copies the seaplane pilot's glassy-water method: wings level, fixed pitch, power set to hold a gentle steady descent, no flare, wait for contact, then power off. B needs only attitude, airspeed and a height or descent-rate signal; it uses no camera, wave map or learned part. The monitor compares the planner's commands with fixed limits on speed, bank, pitch, sink and position. The same limits apply to planner and backups, so the planner is never allowed anything a backup is not. Above a gate height Hg a limit break or a lost sensor selects A. Hg is recalculated each second as: height lost while engines and pitch respond at the present sink rate and weight, plus height error, plus a fixed margin. Below Hg the monitor picks between A and B from a table prepared beforehand: B if the water ahead was cleared and attitude, speed and sink are inside the B entry box; otherwise A. The planner must keep the aircraft inside the entry box of at least one backup at all times, and the monitor checks the predicted state 1 to 3 seconds ahead. After a switch the planner stays locked out until the crew resets it. The choice and its reason are spoken and recorded. The proof work then covers the monitor, the table and two short control laws, while the planner can be retrained without repeating it.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Descent rate in B | 0.5 to 1.0 (100 to 200 ft/min) | m/s | AOPA article |
| B start height | 15 to 45 | m | Takes 15 to 90 s and 0.5 to 3.2 km at 36 m/s; estimate |
| Gate height Hg | 8 to 40 | m | Depends on engine response; to be found in simulation |
| Prediction time | 1 to 3 | s | Longer than sensor and actuator delay |
| B entry box | pitch within 2 to 4, bank within 3 to 5 | degrees | Starting guess |
| Monitor rate | 20 to 100 | Hz | Usual autopilot range |

**Variations.**

- Backup B using radar height, laser height or pressure descent rate only
- B with an added rule that ends it after a set distance and climbs away
- Three backups, adding a straight-ahead landing with both engines stopped
- Planner advises a human pilot and the monitor only warns
- Monitor written in a checked language and generated from requirements
- Entry boxes found by reachability analysis or by large numbers of simulations
- Same scheme for an uncrewed scale model

**Why it may be better.** Uses a landing method pilots already trust as the provable part. The learning part becomes optional, so certification work may shrink; that is an estimate and needs the authority's agreement.

**How to test it.** Digital: 10,000 simulated approaches with random faults, counting any case with no backup available. Physical: a radio-controlled flying boat with height sensor, first commanding B only.

**Closest earlier work found.**

- [Black-Box Simplex Architecture](https://arxiv.org/abs/2102.12981). General switch between an unproven controller and a baseline. No water landing or height gate
- [Glassy-water landing technique, AOPA](https://www.aopa.org/news-and-media/all-news/2017/january/flight-training-magazine/technique-glassy-water-landings). Human technique: hold attitude, 100 to 200 ft/min, wait for contact
- [NASA guidance on run-time assurance](https://ntrs.nasa.gov/api/citations/20220015734/downloads/tm-rta-guidance.pdf). General guidance; found in search only

## INV-A06: Hull load record that points to the panel to inspect

**Problem.** P5 and P8. After a hard water landing a crew needs to know which printed panels took the load. One acceleration number for the whole aircraft cannot say.

**How it works.**

Each bottom frame and a few stringers carry strain gauges, about one gauge for every two or three panels. Before first flight, technicians press an air bag or water bag against each panel in turn at known pressure and record all gauges. This gives a measured matrix K, in which column j is the gauge pattern caused by 1 kPa on panel j. In a landing the system samples fast, removes slow drift and temperature, and at each instant finds the panel pressures p that best explain the gauge readings g by minimising |K p - g|^2 + a|p|^2 with p not below zero. Solutions are kept only for panels that can be wet at that moment, judged from speed and attitude, which stops the sum spreading load on to dry panels. The largest value for each panel is divided by that panel's certified pressure limit. The ledger entry holds landing number, printed panel serial number, highest share of limit, its uncertainty, and landing weight and speed. If a panel's value in that one landing passes an inspection level, a hull map marks the panel and names the inspection task. Below the level nothing is asked for. Because every panel carries a printed serial number tied to its build record, a replaced panel starts a new record and the old one keeps its history. The bag test is repeated at major checks; a changed column of K shows a loose joint or a crack near that panel.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Gauges | 12 to 60 | count | One per 2 to 3 bottom panels plus frames |
| Sampling | 1 to 10 | kHz | Local slam peaks last a few milliseconds |
| Bag pressure in calibration | 5 to 30 | kPa | Low enough to stay well inside panel limits |
| Damping term a | 0.001 to 0.1 of the largest squared singular value | ratio | Normal range for this kind of fit; to be tuned on test panels |
| Inspection level | 60 to 90 | percent of panel limit | To be agreed with the structural analysis |
| Match wanted in panel tests | within 15 to 25 | percent | Target, not a result |

**Variations.**

- Glass-fibre strain threads in place of gauges
- Strain sensors printed or bonded inside stringers
- Pressure taps on three panels as a cross-check
- Accelerometers only, on a scale model
- Tap test with an instrumented hammer in place of a bag
- Map shown as coloured paper label for the walk-round
- Same method for floats, wheel-well doors and ramp

**Why it may be better.** Tells the inspector where to look and collects real hull pressures that could improve later designs. Fewer needless inspections is a hope to be tested.

**How to test it.** Digital: shell model of one bay, random wet patches, add noise, recover pressure. Physical: drop one printed bay with pressure sensors for comparison.

**Closest earlier work found.**

- [US6676075B2 hard landing indication](https://patents.google.com/patent/US6676075B2/en). Strain gauges on wheel legs and wings; wheels, not hull panels
- [US12246851B2 impact monitoring](https://patentsgazette.uspto.gov/week10/OG/html/1532-2/US12246851-20250311.html). Alerts from a threshold plus a change over many landings. No panel pressure or panel identity
- [Aalto University ice-load work with strain-to-pressure matrices](https://aaltodoc.aalto.fi/items/9540aff3-f096-4c24-a93d-18a7d42a3b92). Same mathematics for ice on ships

## INV-A07: Find which sealed compartment is leaking from how the aircraft floats

**Problem.** P3. A water alarm in every bay can fail or be fouled. A slow leak overnight at a mooring can go unseen.

**How it works.**

When the aircraft is moored the system stores a starting sinkage, pitch and roll. Water entering compartment i changes them in a fixed ratio set by that compartment's position, so each compartment has its own direction in a three-number space. For every compartment a table gives the change for 25, 50, 100, 200 and 400 kg of water, including the free surface of partly filled spaces. Every minute the computer takes the present change, removes the part explained by tide, fuel drain, known cargo moves and wind heel, then finds the compartment and water mass whose table row fits best. It keeps a running score for each compartment, so a small steady trend is recognised before a single reading would stand out. Simple wet-contact strips at two heights in each compartment give a second, independent answer. The four outcomes are treated differently. Both agree: name the compartment, show litres and rate, and start its pump. Shape changes but strips stay dry: suspect a blocked strip or an unlisted load. Strip wet but no change: suspect spray, rain or a wet strip. Neither: normal. The system then projects the leak forward and reports minutes until the ramp sill, a door or a float reaches its limit, which tells the crew whether to pump, move, beach or leave. A phone message goes to the keeper when nobody is aboard.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Smallest leak found by floating position | 50 to 150 | kg | Estimate, light hand calculation for this file; not modelled. 50 kg gives about 1.5 mm sinkage, 0.03 degrees of pitch and, if 1.2 m off centre, 0.3 degrees of roll |
| Scoring time | 10 to 60 | min | Longer in waves |
| Compartments | 6 to 14 | count | To be set by the hull layout |
| Strip heights | 10 to 40 and 100 to 200 | mm above the lowest point | First water, then real flooding |
| Update | 0.5 to 5 | min | Slow leaks need little power |
| Tilt sensor steadiness | 0.01 to 0.03 | degrees per day | Limits overnight detection |

**Variations.**

- Roll and pitch sensors only, no draught
- Add natural roll period, which shifts with free water
- Air-pressure test: pump each bay to a few kPa and time the fall
- Printed channels that lead all leaks to one visible drain per bay
- Solar-powered unit that works with aircraft power off
- Sound sensor listening for dripping
- Same method for wing floats, whose loss shows mainly in roll

**Why it may be better.** Two different kinds of evidence, few parts, and it names the place and the time left. It shares sensors with INV-A03.

**How to test it.** Digital: flood compartments in the hydrostatic model with noise and find the smallest reliable leak. Physical: the 1:10 hull with syringes adding water to chosen bays.

**Closest earlier work found.**

- [US4872118A trim and stability monitoring (expired)](https://patents.google.com/patent/US4872118A/en). Computes ship stability; does not name a flooded space
- [SensESP water alarms](https://github.com/signalk/sensesp). One sensor per bay with no cross-check
- [US10173752 ship](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10173752). Heel and roll after flooding of a ship; found in search only

## INV-A08: Six-state water and land logic that says what may move

**Problem.** Wheels, water rudder, brakes, propeller reverse, ramp and drains each have a time when moving them is dangerous. Separate switches and placards leave the combinations to memory.

**How it works.**

One small controller decides which of six states the aircraft is in: AIR, PLANING, AFLOAT, WHEELS-TOUCHING (in water, bottom felt), RAMP (climbing out) and LAND. Each state needs agreement of at least two of three different kinds of sign: hull water pressure at three stations, load in the wheel legs, and motion (speed through water, vertical acceleration). A state changes only to its neighbour in a fixed diagram and only after the signs have held for a dwell time, so spray or a bounce cannot jump it from AFLOAT to LAND. If signs conflict, the state is UNSURE, which allows only what is allowed in both candidate states. A single printed table lists every movable item against every state: allowed, allowed after confirmation, or blocked. Examples: wheels down is allowed in AFLOAT below a set speed; water depth is shown first if an echo sounder is fitted; brakes are released in AFLOAT and applied gently in WHEELS-TOUCHING; the ramp is blocked in PLANING and WHEELS-TOUCHING; drains open only in LAND with a set nose-up angle; propeller reverse is limited in RAMP. For leaving the water, WHEELS-TOUCHING is recognised when leg load rises while hull pressure falls and more power gives less speed. The crew can override any block with a guarded switch that records the reason. The table is held as a plain data file, checked by software that tries every state, sign failure and order of events, and the same file prints the cockpit card.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Dwell time | 0.5 to 5 | s | Short in AIR to PLANING, long before LAND |
| Wheels-down speed limit afloat | 0 to 3 | m/s | Starting guess; set by leg strength |
| Leg load that counts as bottom contact | 3 to 15 | percent of static load | Above wave noise; to be measured |
| Hull pressure that counts as wet | 0.3 to 1.0 | kPa | About 30 to 100 mm of water |
| Planing speed | 8 to 40 | m/s | Between hump and flying speed; estimate |
| Pressure stations | 3 to 5 | count | Bow, step and stern |

**Variations.**

- Five states, joining WHEELS-TOUCHING and RAMP
- Conductive strips instead of pressure
- Table used only as crew advice
- Mechanical interlock for the two most dangerous pairs
- Echo sounder and camera added for the beach approach
- Extra states for skis, tow, dock or crane
- Version for bolt-on beaching wheels
- Three small voting controllers in place of one

**Why it may be better.** One table is easier to check and train than many separate rules, and it can be searched exhaustively by a computer. We have not compared accident figures.

**How to test it.** Digital: write the table in NASA FRET or a small model checker and search for any path that opens the ramp while planing. Physical: a radio-controlled amphibian driving in and out of a pond.

**Closest earlier work found.**

- [US7350751B2 anti-flip landing gear (expired)](https://patents.google.com/patent/US7350751B2/en). Water sensor that retracts the wheels by itself; one rule only
- [US9751636B2 landing gear deployment](https://patents.google.com/patent/US9751636B2/en). Approach detection from height, distance and airspeed; no afloat or beach states
- [US11279496B2 surface contact by discharge](https://patents.google.com/patent/US11279496B2/en). Electrical method for wheel contact

## INV-A09: Printer schedule that never gives both halves of a backup pair the same flaw

**Problem.** P8. Two load paths protect an aircraft only if they fail separately. A print farm naturally makes matching parts side by side on one machine from one spool, so one hidden fault can weaken both.

**How it works.**

The structural model exports a list of groups: parts that back each other up, so the group is safe if any one member is sound. Examples are both flanges of a split spar, neighbouring frames, and the two hinges on one control surface. The scheduler treats parts as dots and joins two dots with a line if they share a group. It then gives every part a label made of printer, feedstock lot, build job, heat-treatment load and shift, under the rule that joined parts must differ in as many of these as possible. Printer, lot and heat load are hard rules for the most important groups; operator and shift are soft. A simple method works: sort parts by number of lines, give each the least-used label that breaks no hard rule, then swap pairs to shorten the total time. The scheduler prints the remaining shared causes for each group in plain words, such as 'both from lot 14', and a named person must accept them. The labels follow each part into assembly. When a fault is later found in a printer or lot, the computer lists the affected parts and, first of all, any group with more than one affected member. Reprints are checked again before they start, because a rushed replacement is the likeliest way to break the rule. The aircraft can also be split so that a whole fleet does not have the same pair weakness.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Printers | 6 to 24 | count | Planned size of the farm |
| Causes kept separate | 2 to 5 of printer, lot, job, heat load, shift | count | More causes, longer schedule |
| Chance that any backup pair has two bad parts, spread at random | 4.5 to 7.9 | percent | Estimate, light hand calculation for this file; not modelled. 40 pairs, 2% of printers silently bad, 24 to 6 printers |
| Same chance with the rule | 0.5 to 1.4 | percent | Estimate, light hand calculation for this file; not modelled. same model, 6 to 24 printers |
| Same chance if pairs are printed side by side | 11 to 38 | percent | Estimate, light hand calculation for this file; not modelled. 6 to 24 printers |
| Longer total time accepted | 0 to 15 | percent | Target for the scheduler |

**Variations.**

- Rule only for parts whose loss is serious
- Separate machine types or brands as well as machines
- Different print direction for the two members
- Mirror-image nesting so the same bed position is never used twice
- Solved by integer programming, graph colouring or hand with coloured cards
- Fasteners, adhesive batches and welds included as causes
- Fleet rule: no lot supplies the same group in more than a set share of aircraft
- Repair parts bought from outside treated as a new lot

**Why it may be better.** Costs almost nothing and turns many cheap printers into a safety advantage over one large machine. The gain is a simple probability estimate, not test data.

**How to test it.** Digital: schedule our section list with 6, 12 and 24 simulated printers and count shared causes and lost time. Physical: print paired plastic brackets with one deliberately bad spool and break the pairs.

**Closest earlier work found.**

- [US9778635B2 job shared by several printers](https://patents.google.com/patent/US9778635). Matches job segments to printer ability. The search summary shows no rule about backup pairs
- [Rapid Prototyping Journal 2021: witness builds](https://emerald.com/insight/content/doi/10.1108/RPJ-10-2020-0253/full/html). Watches machine health; does not separate parts
- [NASA fracture control for printed parts that cannot be inspected](https://ntrs.nasa.gov/citations/20240002004). Handles hidden flaws by risk analysis; the summary shows no scheduling rule

## INV-A10: Travelling test bars that show whether machine, material or person changed

**Problem.** P8. A weak test bar from one printer does not say what caused it. Testing every combination would be too expensive.

**How it works.**

Each printer makes one small test bar with each production job. The bar's feedstock lot and operator are not left to chance. They follow a rotating square: for n printers, in week w printer i uses the reserve spool of lot (i + w) mod n and the bar is set up by person (i + 2w) mod n. When n is odd, every printer meets every lot and every person once in n weeks, and every lot meets every person once, so the effects of printer, lot, person and week can be separated with n x n bars instead of n x n x n. Even sizes use a published table of squares. Bars from all machines are broken on one bench in mixed order with the identity hidden. Strength minus the current estimates for lot and person leaves the printer's own part. For each printer, lot and person a running sum is kept: S = max(0, S + (target - result)/spread - k). When S passes h, that cause is put on HOLD: parts already made from it wait, and new parts stop. Other machines carry on, which a single farm-wide average would not allow. To leave HOLD, a fixed number of new bars must pass at a tighter level. The design value used by the stress team allows for slow detection: the drop in strength that the chart would typically miss for ten bars is subtracted first. One shared reference bar from an old, stored batch is broken each week to catch drift of the test bench itself.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Square size n | 5 to 13 | count | Small farm to medium farm |
| Allowance k | 0.25 to 0.75 | standard deviations | Usual range for running-sum charts |
| Alarm h | 3 to 5 | standard deviations | Trade-off between false and late alarms |
| Bars to notice a one-spread drop | about 8 | bars | Estimate, light hand calculation for this file; not modelled. k = 0.5, h = 4, 3,000 simulated runs |
| Bars between false alarms | about 330 | bars | Estimate, light hand calculation for this file; not modelled. same settings, 400 runs |
| Bar size | 20 to 80 | mm long | Small enough to add to each job |

**Variations.**

- Bend, twist or tap-tone test instead of pulling
- Bars printed as tabs on the part and snapped off
- A further cause, such as room humidity, set by (i + 3w) mod n when n is a prime above 3
- Incomplete squares when a machine is down
- Bayesian model in place of fixed sums
- Bars sent between partner workshops by post
- Bars soaked in salt water before testing

**Why it may be better.** Finds the cause with far fewer bars than testing all combinations, and suits many cheap machines spread over several workshops.

**How to test it.** Digital: simulate 7 printers with a hidden bad lot and see how often the right cause is named. Physical: seven small plastic printers, one spool deliberately damp, 49 bars and a simple pull tester.

**Closest earlier work found.**

- [Production acceptance testing, OpenStax](https://openstax.org/books/additive-manufacturing-essentials/pages/6-2-production-acceptance-testing). Witness bars and control charts for each build; no rotation of causes
- [EP4549058A1 build-to-build monitoring](https://patentimages.storage.googleapis.com/78/e4/f2/9866bf0d4eba7f/EP4549058A1.pdf). Groups machine data from many builds and compares variability with limits to adjust a machine
- [ISO/ASTM guide on round robin testing (title only; not opened)](https://store.astm.org/iso-2fastmtr52917-eb.html). Single comparison studies between laboratories, not a running production check

## INV-A11: Open file that says how large a flaw each spot of a part can tolerate

**Problem.** P8. Inspectors often reject a harmless pore or accept a harmful one because a drawing gives one limit for the whole part.

**How it works.**

A small sidecar file travels with the part model. It holds a coarse 3D grid or a value at each surface and interior point, and at each point four numbers: the largest acceptable flaw width if the flaw touches the surface, the same if it is buried, the direction of greatest stress, and the source load case. The value is calculated from the fatigue stress range dS at that point: a = (1/pi) x (dKth / (Y x dS))^2, with dKth the measured crack-growth threshold and Y about 1.12 for surface and 0.64 for buried round flaws; the file stores 2a divided by a stated safety factor. A static limit is applied where it is smaller. Points closer to the surface than one flaw width use the surface value. The file also holds the smallest flaw the chosen inspection can reliably find. Where that is larger than the allowed flaw, the point is marked NOT PROVABLE BY INSPECTION and the design must change or be proved another way. That map is made before printing, so it guides part orientation, extra thickness and test-bar position. After printing, flaws seen by camera, tapping, ultrasound or X-ray are placed on the same grid. Neighbouring flaws nearer than the larger one's width are joined and treated as one. Each is reported as a share of its allowed size: pass, person must review, or reject. The report is plain text plus a coloured picture, and it carries fingerprints of the model, loads, material data and software so an old map cannot be used with a new load.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Crack threshold dKth | 0.5 to 3 | MPa square-root metre | Placeholder range for printed aluminium; must be measured |
| Allowed width at 20 MPa range, surface | about 1.3 | mm | Estimate, light hand calculation for this file; not modelled. dKth 1.0, no safety factor |
| Allowed width at 40 MPa range, surface | about 0.3 | mm | Estimate, light hand calculation for this file; not modelled. same |
| Allowed width at 80 MPa range, surface | about 0.08 | mm | Estimate, light hand calculation for this file; not modelled. same; doubling stress cuts size by four |
| Grid step | 1 to 10 | mm | Smaller near holes and joints |
| Safety factor on size | 2 to 4 | ratio | Starting range; authority decides |

**Variations.**

- Values on surface triangles only
- Tiles of 4 to 8 named zones for hand inspection
- Allowed cluster density added for scattered pores
- Printed as raised zone marks on the part itself
- Probability map in place of a single limit
- Version for plastic parts using stress and layer-bond strength
- Same file used to pick where test bars are cut
- Embedded in 3MF or STEP rather than separate

**Why it may be better.** Shows before printing which places cannot be proved by inspection. An open file lets any scanner and any stress program work together.

**How to test it.** Digital: make the file for one bracket with CalculiX and check three points by hand. Physical: print bars with designed holes on either side of the limit, cycle them and compare.

**Closest earlier work found.**

- [NASA framework for printed parts that cannot be inspected](https://ntrs.nasa.gov/citations/20240002004). Method report with flaw location as a topic; its summary shows no exchange file
- [US12636838 quality metric for multi-laser printing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12636838). Weights predicted defects by stress to tune printing; found in search only
- [US12266090B2 classifying defect voxels](https://patentsgazette.uspto.gov/week13/OG/html/1533-1/US12266090-20250401.html). Decides whether groups of voxels are defects; found in search only

## INV-A12: AI design loop with sealed exam questions and expiry dates on evidence

**Problem.** P1 and the rule against tuning results to match. An AI that sees the answers can fit them, and an old result can outlive the design it described.

**How it works.**

Every design claim, such as 'empty weight is below 5,200 kg', is one record with a value, unit, limit, method and status. Status can be IDEA, CALCULATED, TESTED, SIGNED or STALE. The AI may create the first two. Only a named person can set TESTED or SIGNED. Each record stores the digital fingerprint (SHA-256) of every file it used: geometry, loads, material data, script, tool version. On any change the build tool walks the links and marks everything downstream STALE, showing the shortest path to the cause. A document cannot be released while it cites a STALE record. The exam part works as follows. A person, or a script the AI cannot read, sets aside 10 to 30% of the known test cases, chosen at random but including the extreme ones. A salted fingerprint of the cases, their answers and the pass limits is stored first. The AI builds its method on the rest and freezes it by fingerprint. A separate runner then applies the frozen method to the sealed cases once and records result, method fingerprint and seal fingerprint in one signed line. That ties commitment to run. Each sealed case is spent when opened and moves to the practice set; the count of remaining sealed cases is shown on the front page, because it limits how many more times the method may be changed. Results that fail are kept. The AI also has to enter its expected value and range before each calculation, so over-confidence can be measured over time.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Sealed share | 10 to 30 | percent of cases | Common hold-out range |
| Attempts per sealed set | 1 to 3 | count | More attempts make the exam learnable |
| Fingerprint | 256 | bit | SHA-256 |
| Salt | 128 to 256 | bit | Stops guessing of simple answers |
| People signing | 1 to 2 per claim | count | Second person for safety-related claims |
| Forecast range recorded | 50 and 90 | percent | Lets calibration be scored |

**Variations.**

- Sealed cases that are future physical tests, so no answer exists yet
- Partner workshop holds the seal
- Synthetic aircraft generated by a hidden script
- Records kept in Git with no server
- Two different AIs work separately and disagreements are opened first
- STALE only when the change moves the result by more than a set amount
- Same method for training a defect detector

**Why it may be better.** Uses ordinary Git and checksums, so any small team can run it. It could make AI work easier for an engineer to accept.

**How to test it.** Digital: seal the Arava, Twin Otter and Seastar weights and run the P1 prediction. Physical: seal the result of a panel drop test before the AI predicts it.

**Closest earlier work found.**

- [PRML draft for committing to test criteria](https://datatracker.ietf.org/doc/draft-ozturk-scitt-prml-profile/). Fixes criteria before a run. States that linking the commitment to the run is out of scope
- [Maintaining safety case evidence after a change, 2014](https://arxiv.org/abs/1404.6846). Highlights affected evidence. No AI or sealed tests
- [Black-Box Simplex](https://arxiv.org/abs/2102.12981). Checks a system while it runs, not a design process

## INV-A13: Remote inspection by surprise question and one-time code

**Problem.** P8. Remote video inspection is accepted in principle, but it is hard to know that the picture shows this part, today, at the right place.

**How it works.**

Each printed section carries small raised marks at known places, printed as part of it, and a serial pattern that repeats across the surface so a cut-out patch can be recognised. The inspector's computer holds the drawing and picks at random which features to check, with more weight on important ones. It sends one request at a time: a feature, a viewing direction, and a fresh code of 6 to 8 characters. The person beside the part shows the code on a small battery display with a scale bar and a colour patch, places it next to the feature, and films it within the time limit. Software then checks five things: the code is right and in time; the serial pattern matches; positions of at least four raised marks fit one camera view of the drawing, which proves the place and gives the scale; light from the display falls on the part as its screen flashes a random sequence, which shows that both are in the same scene; and the measured size is within tolerance. A person makes the judgement; the software only says whether the picture can be trusted. The request list is not known in advance, so nobody can prepare only the good places. If any check fails, the sample grows from the first size to the second, then to the whole part. The film, codes and results are joined in a chain of fingerprints and signed by both people. A code list made beforehand and opened one at a time works where there is no connection.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Time per request | 30 to 180 | s | Long enough to walk, short enough to hinder faking |
| Code length | 6 to 8 | characters | Over a billion choices with 32 symbols |
| Features checked | 20 to 60 | per section | If 5% are bad, finds at least one in 64 to 95% of cases; simple probability |
| Mark size | 2 to 6 wide, 0.4 to 1 high | mm | Printable and visible to a phone |
| Marks in view | 4 to 12 | count | Four fix the view; more reveal errors |
| Flash rate | 1 to 5 | Hz | Visible to a normal phone camera |

**Variations.**

- Projector or laser pointer drawing the code on the part
- Small robot or drone placing the camera
- Inspector asks for a tap test and listens to the sound
- Thickness gauge or scanner reading signed with the same code
- Marks printed inside as well as outside
- Paper cards torn open one at a time
- Two inspectors choosing half the points each
- Used later in service inspections by the owner

**Why it may be better.** Needs a phone, a cheap display and marks that cost nothing to print. It should lower travel for a spread-out swarm of workshops, if authorities accept it.

**How to test it.** Digital: render fake and true pictures and count which pass. Physical: ten people try to cheat on one printed panel with old photos, a second panel or a screen.

**Closest earlier work found.**

- [FAA policy on remote technology, PS-AIR-21-1901](https://arsa.org/wp-content/uploads/2020/03/Policy-Statement_Use-of-Remote-Technology_PS-AIR-21-1901.pdf). Asks for real-time direction and records. Describes no one-time code or random choice of spots
- [US10443787 encoded weld pictures](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10443787). Fixed code beside a weld compared with location; found in search only
- [US20110173127 tag, photo and location record](https://uspto.report/patent/app/20110173127). Fixed tags; found in search only

## INV-A14: Wave post: a buoy that broadcasts landing-ready wave data

**Problem.** P5. Remote bays have no weather station. A forecast covers several kilometres and misses chop, wakes and shallow-water steepening.

**How it works.**

Two or three printed floats are moored along the landing lane, one near each end and one in the middle. Each has an accelerometer and gyroscope, compass, satellite position, wind cup or ultrasonic wind sensor, battery and small solar panel. It records motion at 5 to 20 Hz and every few minutes works out up to three wave systems: height, period and direction, each with an error estimate. It also keeps the largest single wave in the last half hour and counts sudden groups typical of boat wakes. The message is short, open and fits a low-power long-range radio packet: version, station number, time, position, number of waves used, wave systems, largest wave, wind mean and gust, drift from anchor, battery, health flags and a digital signature. It repeats every 20 to 60 seconds, so an aircraft in line of sight could hear it from tens of kilometres without internet (range to be tested). The aircraft or tablet checks the signature, refuses data older than a limit, and compares the floats. If they disagree by more than their errors, it uses the worst and says the lane is uneven. If the drift from anchor grows, the float is loose and its data is marked bad. When no aircraft is expected the float sleeps and wakes on a radio call. The same message can be typed by a person reading a marked stick at the shore, with a flag that says so, which keeps the system useful when a float is lost.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Floats | 2 to 3 | per lane | Finds uneven water and one failure |
| Lane length | 800 to 2,000 | m | Working range, not yet sized |
| Record length | 5 to 20 | min | At least about 100 waves for short periods |
| Message size | 40 to 100 | bytes | Fits common low-power radio packets |
| Data accepted for | 5 to 30 | min | Shorter when wind is rising |
| Float diameter | 150 to 400 | mm | Small enough to follow 2 s waves; to be tested |

**Variations.**

- Pressure sensor on the seabed in place of a float
- Camera on shore watching a marked pole
- Floats dropped from the aircraft and dissolving or collected later
- Aircraft at its mooring acts as a wave post for the next arrival
- Radio options: 868/915 MHz, marine VHF data or satellite
- Coloured light on the float visible to pilots without a receiver
- Added water level, temperature and depth for ramp use
- Post shared with fishers and rescue teams

**Why it may be better.** Local, repeatable and open, using parts available worldwide. It feeds INV-A02 and still helps without it.

**How to test it.** Digital: feed public buoy motion records to the message maker and measure error from shorter records. Physical: two printed floats beside a ruler pole in a pond for a week.

**Closest earlier work found.**

- [OpenMetBuoy, open wave buoy](https://arxiv.org/abs/2201.08384). Open buoy that sends wave data by satellite for science. No short local message for landing crews
- [Obstacle detection for water runways, 2024](https://www.vicomtech.org/en/rdi-tangible/publications/publication/efficient-classagnostic-obstacle-detection-for-uavassisted-waterway-inspection-systems). Drone camera for debris; no waves
- [NOAA wave buoys](https://www.ndbc.noaa.gov/obsdes.shtml). Large sea buoys reporting about hourly

## INV-A15: Cleared water lane that expires as floating debris could drift in

**Problem.** A floating log can wreck a hull. A lane checked by drone is only clear for a short time, but nobody is told how long.

**How it works.**

A drone or boat photographs the landing lane plus a surrounding belt. Software and a person mark objects. Each part of the picture also gets a sight score: glare, foam and wave height decide how small an object could have been seen there. The computer then asks two questions. First, where can each known object be after time t? Second, where could an object just outside the searched area have come from? Both use current and wind measured at the site, with their errors: speed = current + wind share x wind, where the share covers low logs up to high containers. The unseen area's edge moves inward at the largest likely speed. The lane is cleared until the earliest moment when any known object or the edge could reach it. The message to the crew is short: 'Lane B clear for objects over 0.3 m until 14:22, 11 minutes left'. The expiry moves nearer at once if wind rises. If a parallel or turned lane stays clear longer, the system proposes it. A second pass need cover only the upstream strip that could deliver objects, which saves battery. Places with a low sight score are treated as not searched. The drone also looks for sleepers, logs floating level with the surface, by flying the lane twice from opposite sun angles. The lane, belt, scores and expiry are stored as a small open map file (GeoJSON), so another drone, boat or aircraft can use it. The pilot still looks.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Belt width | 50 to 200 | m | Estimate, light hand calculation for this file; not modelled. at 0.2 m/s relative drift this gives 4 to 17 minutes |
| Relative drift speed | 0.05 to 0.8 | m/s | Quiet lake to tidal channel |
| Wind share | 0 to 6 | percent of wind speed | Low logs near zero; high-floating items more. Placeholder until tested |
| Smallest object promised | 0.2 to 0.5 | m | Depends on sight score |
| Drone height | 20 to 60 | m | Trade-off between detail and cover |
| Lane width | 60 to 150 | m | About 3 to 6 wing spans |

**Variations.**

- Shore camera on a mast instead of a drone
- Small robot boat with sonar and camera
- Belt shaped upstream only, not all round
- Floating boom that shields the upstream edge
- Two drones, one always over the upstream edge
- Paper table of belt width against minutes
- Expiry shown by lights on the wave posts
- Same rule for swimmers and boats using their own top speeds
- Used for scooping water in firefighting

**Why it may be better.** Replaces 'it was clear earlier' with a time limit, using free drift software and a cheap drone. We found no such rule for water lanes.

**How to test it.** Digital: scatter objects in OpenDrift around a lane and count how often one enters before expiry. Physical: release oranges and small wood blocks in a river and film them from a drone.

**Closest earlier work found.**

- [Obstacle detection for water runways, 2024](https://www.vicomtech.org/en/rdi-tangible/publications/publication/efficient-classagnostic-obstacle-detection-for-uavassisted-waterway-inspection-systems). Finds objects to about 0.58 m with a drone. Gives no expiry time
- [OpenDrift](https://opendrift.github.io/). General drift model; no landing lane
- [US12298390 drift velocity prediction](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12298390). Predicts drift of objects; found in search only

## INV-A16: Map of the water you can still reach with one engine or none

**Problem.** P9 and engine failure on water. A flying boat drifts and turns into the wind. After an engine stops the crew must judge which shore can be reached before rocks or shallows.

**How it works.**

The display draws the area of water the aircraft can reach, with minutes to each edge, for three cases: both engines, the worse single engine, and no engine. For each heading and control setting a small model balances air force on hull, wing and tail against water force on the hull, plus propeller thrust, drag devices and current. The settings include rudder, ailerons, flaps, doors, water rudder, a sea anchor on either side, and engine power from idle to the limit at which the rudder still holds direction. This gives a table of steady speed and drift direction; with no engine it is a narrow fan downwind that can be widened by the control surfaces, as seaplane pilots do when they 'sail' backwards. The computer spreads outward from the present position in time steps, like ripples, keeping the earliest arrival time at each map square and refusing squares that are too shallow, too rough or occupied. It repeats this with wind and current at both ends of their error ranges; only the area reached in all cases is drawn solid, and the rest is dotted. Selecting a beach shows the settings in order: 'left aileron up, flaps down, sea anchor right, 9 minutes'. While drifting, the actual track is compared with the table and corrects it. Used before start-up, the same picture answers a better question: from this mooring, if an engine fails to start, what is downwind? It then marks when to drop the anchor.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Wind | 2 to 15 | m/s | Taxi and drift conditions |
| Drift with no engine | 3 to 9 | percent of wind speed | Estimate, light hand calculation for this file; not modelled. about 6% for 20 m2 of air area and 6 m2 of water area with equal drag factors |
| Fan half-angle with surfaces | 10 to 45 | degrees | Guess to be tested; pilots report useful steering when sailing |
| Map square | 10 to 50 | m | Harbour detail |
| Time step | 2 to 10 | s | Shorter near rocks |
| Sea anchor diameter | 0.6 to 1.5 | m | Fits by hand through a door |

**Variations.**

- Printed card with fans for four wind speeds
- Electric thruster in one float added as a fourth case
- Life raft or damaged hull drift using the same map
- Automatic anchor call by depth and time to shore
- Controls moved by the autopilot to hold the best drift angle
- Flaps on one side only, if fitted
- Model learned from the aircraft's own drift records
- Shared with a rescue boat so that both plan one meeting place

**Why it may be better.** Turns a skill known to experienced seaplane pilots into a picture, and helps choose moorings. It needs a tablet, wind and a depth chart.

**How to test it.** Digital: write the drift balance for our hull and compare fans with OpenDrift. Physical: a radio-controlled twin with one motor off, tracked by satellite position in a steady breeze.

**Closest earlier work found.**

- [Processes of a freely drifting vessel](https://www.transnav.eu/html,1052.html). Drift of a disabled ship. No reachable area or aircraft surfaces
- [XCSoar glide-reach map](https://github.com/XCSoar/XCSoar). Same idea in the air for gliders
- [US11858624B1 seaplane taxi control](https://patents.google.com/patent/US11858624). Uses wing propellers to lift a wing and turn; found in search only

## Notice

These ideas were drafted by AI systems and no person has checked them yet. This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
