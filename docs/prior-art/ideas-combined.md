# Shorter disclosures: combinations

| | |
|---|---|
| Disclosure number and version | IDEAS-COMBINED, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by AI systems |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Flying boats and amphibious aircraft: combinations |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

These 12 ideas are shorter than a full disclosure. Each gives the problem, how the idea works, sizes, variations and a test. Problem numbers such as P3 refer to the [problem list](../problems.md). Some ideas may later get a full disclosure of their own. Every number is an estimate unless a source is given.

## INV-X01: Boom legs that carry the crane load straight down into a float or the beach

**Problem.** P3 and P7. A crane on the tail booms loads them just when support floats push them up, and three separate sets of loading gear would be heavy. One leg can take both forces.

**How it works.**

Each tail boom has one socket under a strong frame, about 5 to 6 m behind the hull step. A leg is pinned into it. The lower end takes one of three quick-change heads: a float for deep water, a wide foot for a beach, or a rubber foot for a runway. The upper end carries two pulleys for a rope crane.

The leg is a continuous column from pulley to float. The boom only holds it upright. When cargo hangs between the booms, the vertical half of the load runs down the column into the water or sand, so it does not bend the boom. Before lifting, a screw jack pulls each float down by a set preload. The float then pushes up on the boom. Cargo weight cancels part of that push, so boom load falls as lifting begins. The two ropes also pull the leg tops together. A removable strut between the tops takes this force, above the height of cargo and people.

Order of work: stop propellers, fit legs, preload floats, read hull tilt, open ramp, fit strut, lift. A load pin in each leg reads the net force. The hoist stops if a float is more than 85% under, if a foot loses contact, or if the predicted ramp sill clearance falls below its limit. A shear pin at the socket fails before the boom frame does. Legs and strut stow in the hold and a switch at each socket blocks takeoff until it is empty.

Light sums for the concept hull at 7,000 kg: a 500 kg load at 14 m from the nose, hung 2 m below the pulleys, gives 2.5 kN down and 4.4 kN inward at each leg. Without floats the water at the ramp sill rises from 1.44 to 1.60 m above the keel line. With two 0.8 m3 floats it is 1.03 m, but the floats are then completely under. Two 1.2 m3 floats hold it at 0.80 m and carry 10.7 kN each, about 90% of their lift. So 1.2 m3 is close to the minimum for this load, and the limit above would call for slightly more. The sketch hull floats badly stern-down, so these figures need repeating with a corrected hull.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Float volume, each | 1.0 to 1.8 | m3 | Light flotation sum with the concept hull; 0.8 m3 was fully submerged |
| Socket position behind the hull step | 4 to 7 | m | Concept layout, estimate |
| Hoisted load | 100 to 500 | kg | Estimate; higher loads need larger floats |
| Preload per leg | 2 to 8 | kN | Estimate from float lift |
| Strut compression at 500 kg | 3.5 to 6 | kN | Rope geometry with 7.1 m between booms and 1.5 to 2.5 m drop, before movement allowance |
| Movement allowance | 1.3 to 2.5 | times static | From INV-W02, estimate |

**Variations.**

- One leg per boom, or two legs per boom spaced fore and aft
- Float, foot, sled or wheel as the lower head
- Rigid, inflatable or foam-filled float; round, boat-shaped or flat
- Strut above the load, tie rope below the waterline, or raked legs that take the inward pull
- Hand chain hoist, electric winches or a fixed pulley with a shore rope
- Legs folding against the boom, removable, or left at the base for the next aircraft
- Sockets on the wing or nacelle for an aircraft without booms

**Why it may be better.** One set of fittings gives stern support, a crane and beach legs. Boom bending from the crane is mostly removed, so the booms need less added strength than with a crane alone [estimate]. The load pins serve all three jobs.

**How to test it.** Digital: beam model of boom, leg and float with and without the column, plus the flotation sum. Physical: 1:10 hull with snap-in legs, 0.5 kg hung between the booms, measuring boom strain and sill height with float, foot and no leg.

**Closest earlier work found.**

- [US 2,425,498, Budd, 1947, ramp and brace that steady an aircraft during loading](https://patentimages.storage.googleapis.com/fb/db/6d/0b3500c22febd3/US2425498.pdf). A ramp and brace that steady a parked aircraft during loading. No float, no crane and no use on water
- [NIST RoboCrane, platform hung on six winched cables](https://www.nist.gov/node/442966). A platform hung on six winched cables. It is not carried by legs standing in floats under an aircraft
- [US 4,297,961, floating crane steadied by outrigger barges](https://patents.google.com/patent/US4297961). The crane stands on a barge and the side barges limit tilt. Ours has no crane mast on the hull: the ropes hang from the tops of two float legs pinned to aircraft booms

## INV-X02: Ramp bay whose own flood water is pumped to the bow to raise the stern

**Problem.** P3 and P7. A bay flooded to float people in puts up to a tonne or more of water at the stern, where it does most harm. A bow bag needs water from somewhere. One pump can solve both.

**How it works.**

A sealed bay lies between the outer ramp and a watertight inner door. A two-way pump and hose join its lowest point to a baffled fabric bag near the bow. The controller has two modes that cannot run together.

FLOAT-IN: the inner door is locked and proved tight. The bow bag is empty. The ramp lowers under water and the bay floods. A swimmer, stretcher raft or small boat floats in over the sill and is tied to a padded cradle. The ramp closes to a strainer gap.

LIFT: the pump sends bay water to the bow. Each kilogram moved helps twice: weight leaves the stern and arrives at the bow. As the stern rises, more of the bay drains by itself through flap valves. Pumping stops when the bay is dry, the bag is full or the hull reaches its set tilt. Any remainder goes overboard.

ROADWAY: once two sensors show a dry bay and the sill is above the waves by the set margin, the inner door unlocks and folds down across the bay as a dry floor. The passenger is carried in. The controller keeps or trims the bow water while heavy items cross the sill, then lets it out as they move forward. Before takeoff the door is sealed, the bag is emptied where it was filled, and both spaces must read dry. The step drain (INV-W03) can remove the last litres on the takeoff run.

Light sum for the concept hull at 7,000 kg with 1,000 kg of water in the bay: water stands 1.64 m above the keel line at the sill. Throwing 500 kg overboard lowers it to 1.54 m. Moving the same 500 kg to the bow lowers it to 1.44 m, twice the change. At 200 litres a minute this takes 2.5 minutes. Moving 800 kg gives about 1.33 m.

If the pump fails, a hand pump and gravity drains remain and the inner door stays locked. The flooding study always counts the bay full. The bag has cells or baffles, and its floor fittings carry the wet weight with waves. A strainer and rinse point keep weed and dirt out of the hose.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Water taken into the bay | 0.4 to 1.5 | m3 | INV-M05 range, limited here by bag size |
| Bow bag volume | 0.3 to 0.8 | m3 | INV-M13, estimate |
| Distance from bay to bag | 7 to 10 | m | Concept hull stations |
| Pump flow | 100 to 300 | litres per minute | Estimate |
| Fall in sill water per 500 kg moved | about 0.20 | m | Light flotation sum with the concept hull |
| Fall if 500 kg goes overboard | about 0.10 | m | Same sum |

**Variations.**

- Fabric bag, fixed bow tank, or several cells along the hull sides for roll trim as well
- Electric pump, hand pump, or air pressure pushing water forward
- Water sent to a bow bag, or to a towed bag on a bow line
- Inner door that folds, slides, rolls or lifts
- Bay flooded through the ramp, or through a floor valve before the ramp opens
- Mode lock by mechanical slider, electrical logic or both
- Same method for landing craft, rescue boats and flying boats of other sizes

**Why it may be better.** For each litre moved, the stern rises about twice as far as with a pump that discharges overboard [calculated on a sketch hull]. One pump and one set of level sensors serve rescue, cargo loading and drainage.

**How to test it.** Digital: flotation sum with free water surface in the bay and bag. Physical: 1:10 hull with a clear stern bay, a small pump and a balloon at the bow. Compare sill height for overboard and bow discharge.

**Closest earlier work found.**

- [US RE30,040, vessel with a flooded hold](https://patentimages.storage.googleapis.com/7b/49/5a/c28a9bc4fc1853/USRE30040.pdf). A hold that is always flooded. Ours floods for minutes and its water is reused to trim the craft
- [US 11,340,633, adjustable ballast](https://patentimages.storage.googleapis.com/19/6b/fb/564618fa8b0f99/US11340633.pdf). Movable solid ballast. Ours moves the flood water itself
- [US 4,314,519, ballast pumping system for ships](https://patents.google.com/patent/US4314519). Moves water between ship ballast tanks and the sea. From a search summary; it does not describe a flooded aircraft ramp bay as the source
- [US 4,498,648, Lockheed cargo door with folding pressure bulkhead, filed 1983](https://patentimages.storage.googleapis.com/53/e7/49/081ce0e0d75bb0/US4498648.pdf). A folding inner bulkhead for a dry land aircraft. It has no flooded mode

## INV-X03: Step box drained by docking jets at rest and by step suction at speed

**Problem.** P3 and P6. Suction behind a hull step can drain compartments only when the aircraft is moving fast. Docking jets work only at low speed. Joined in one box, each covers the speeds the other cannot.

**How it works.**

A watertight box runs across the hull behind the step face. Drain pipes from the ramp bay, wheel wells and bilges enter it through one-way flaps and small selector valves. Two docking-jet pipes, one each side of the keel, cross the box and leave through the step face.

Inside the box each jet pipe is cut by a short gap. The upstream part ends in a nozzle. The downstream part begins with a wider bell mouth and continues as a mixing tube of about 6 to 10 bores. Fast water crossing the gap drags box water with it, like a garden-hose siphon pump. The box is therefore under suction whenever a docking pump runs.

Mode 1, at rest or docking: air trunks to the box are shut, one drain valve opens at a time, and the pump runs. Each drain pipe loops above the resting waterline before entering the box, so an open valve cannot flood the hull. The jet must lift water over this loop, about 1 to 1.5 m, which takes 10 to 15 kPa of suction. The leak finder (INV-A07) chooses the compartment. A level switch stops the pump when air arrives. With both nozzles turned to cancel each other, the aircraft drains without moving.
Mode 2, takeoff run: pumps are off and hull inlets shut. The step comes clear of water. Air trunks open. Step suction is too weak to lift water over the high loop, so a second, low outlet with a flap opens from each compartment. A latch holds it shut until a sensor shows that the step is dry.
Mode 3, flight: the low outlets stay open as drains and latch shut before landing.

If the pump fails, Mode 2 and a hand pump remain. At rest the box fills with sea water, and the loops and flaps stop it running back.

Light sums: 10 kW of electric power per side, 55% efficiency and a 120 mm outlet give 9.8 m/s, 111 litres per second and about 49 kPa of jet pressure. Drawing in 10% of the jet flow would remove 11 litres per second, more than one 50 mm drain pipe is likely to pass. Two such outlets take 0.023 m2. With the drain slots they fill about 9% of the concept step face, 0.61 m2. Some thrust is lost in the gap and must be measured. The jet battery stays outside the hull bottom and is separate from any main propulsion battery.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Electric power per side | 3 to 15 | kW | INV-W05 range, estimate |
| Outlet bore | 80 to 150 | mm | Estimate |
| Gap and bell-mouth area | 1.3 to 3 | times jet area | General jet-pump practice, estimate |
| Drain flow drawn in | 5 to 25 | % of jet flow | Estimate; test needed |
| Drain pipe bore | 30 to 75 | mm | INV-W03 |
| Total openings in step face | 4 to 12 | % of face area | Calculated from the concept step |

**Variations.**

- One central jet or two side jets
- Ring-shaped gap, side inlet or several small nozzles as the suction part
- Air-driven, water-driven or propeller-driven suction at rest
- Selector valves by hand, spring, float or motor
- Box at the main step, the stern or both
- Suction used to dry a ramp bay, wheel well or seal gallery
- Dock hose or fire pump feeding the nozzle when aircraft power is off

**Why it may be better.** The jet pumps can replace most separate bilge pumps for use afloat, and no extra holes are made in the hull bottom. The system drains at rest, when docking and on takeoff [none tested].

**How to test it.** Digital: one-dimensional jet-pump sum and pipe losses. Physical: printed 20 mm jet pipe with gap in a tub, measuring thrust with a spring scale and drain flow with a bucket. Then tow a stepped model with the same box.

**Closest earlier work found.**

- [US 4,787,328 and US 4,850,908, bilge water drawn out by a water-jet drive](https://patents.justia.com/patent/4787328). A jet boat uses its main drive to draw bilge water. Ours is a small docking jet in an aircraft step, with a second passive mode at speed. By their numbers both date from the late 1980s
- [US 4,667,616, automatic boat drain with suction tube, 1987](https://patentimages.storage.googleapis.com/e4/41/15/fd8ce80ba227a8/US4667616.pdf). Automatic boat drain working from motion. It has no powered jet for use at rest
- [US 2,231,296, high-speed boat with jet outlets near a step](https://patents.google.com/patent/US2231296A/en). Jet outlets near a boat step, for propulsion
- [US 2,023,586, bilge water eductor, 1935](https://patents.google.com/patent/US2023586A/en). A simple water-driven bilge pump. It is free ground to build on

## INV-X04: Two weighings that tell cargo, fuel and leaked water apart

**Problem.** P3 and P7. A floating aircraft that sits lower may have more cargo, more fuel or a leak. Wind lifting the wing also spoils the reading. Two different scales can separate these.

**How it works.**

The hull is joined to the wing, engines, booms and tail by six fixed-length links with a load pin in each. Pressure ports and a tilt sensor show how the hull sits in the water. A table made from the hull shape gives its buoyancy B and the centre of that force.

While afloat, two forces press the hull down: its own contents H (hull, cargo and any water inside) and N, the load that the wing and engines put through the links. So H = B - N. Wind lift on the wing and support from wing floats change N and B by the same amount, so they cancel in H. The same sum with moments gives the balance point of H.

The changes have clear signatures:
- H rises and N is steady: cargo came in, or water leaked in.
- N rises and H is steady: fuel was added, rain or ice lies on the wing, or a boom has water in it.
- N falls and H is steady: fuel was used or is leaking.
- The ports disagree with one another, or H falls while nobody unloads: a blocked port, or the hull touches the bottom.
When an item crosses the sill, the change in H must match its label. When nobody is loading, a steady rise in H is treated as a leak. Its position comes from the moment sum.

After takeoff the links measure H directly, because they now hold the hull up. Known acceleration and hull air load are removed in steady flight. Comparing H just before and just after takeoff shows whether water drained away or is still trapped. It also checks the flotation table on every flight without a weighbridge.

Light sums: at the sketch hull's resting tilt, 100 kg changes draught by about 4.5 mm, so a 2 to 5 mm error is 44 to 110 kg. A flying frame of 3,500 to 4,500 kg with 0.3 to 1% pin error adds 11 to 45 kg. Averages over 5 to 15 minutes and changes since the last quiet reading should do better than either absolute figure. The result is a cross-check. The approved loading sheet still governs.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Load links | 6 (4 to 8) | count | INV-S10 |
| Pin error | 0.3 to 1 | % of load | Estimate |
| Pressure ports | 4 to 8 | count | INV-A03 and INV-M01 |
| Draught error | 2 to 5 | mm | INV-A03, estimate |
| Smallest slow leak found | 40 to 120 | kg | Combined estimate; test needed |
| Averaging time | 5 to 15 | minutes | INV-A03 |

**Variations.**

- Six pin links, four bolts with strain gauges, or gauges on the wing frames of a rigid joint
- Draught from pressure ports, distance sensors at the sides or cameras reading marks
- Compare before and after takeoff, before and after landing, or overnight
- Fuel gauges used as a third reading
- Same method for a pod under a wing, a float under a strut or a boat under a crane
- Alarm by phone at a mooring, light at the ramp, or printed log
- Wing-float load pins added to find a flooded float

**Why it may be better.** It works in wind that would upset a single flotation reading, separates fuel from flood water and gives a trapped-water check after every takeoff. It needs no added weighing platform.

**How to test it.** Digital: simulate 10,000 loadings with sensor errors, wind and a leak, and count wrong answers. Physical: 1:10 hull hung from its wing frame by six small load cells. Add water, sand and wing weights in blind order while a fan blows.

**Closest earlier work found.**

- [US 8,336,811, aircraft with its fuselage suspended under the wing](https://patentimages.storage.googleapis.com/pdfs/US8336811.pdf). The fuselage hangs under the wing on arms that move. It is not used with flotation to detect a leak
- [US 2,409,310, weight and balance indicator for seaplanes (1940s)](https://patents.google.com/patent/US2409310). Weighs a floating seaplane from how it sits. One scale cannot tell fuel from water
- [US4872118A trim and stability monitoring (expired)](https://patents.google.com/patent/US4872118A/en). Ship trim and stability monitoring from one kind of measurement
- [US 7,325,328, vessel draft and cargo loaded](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7325328). Finds cargo from draft only

## INV-X05: Buoyancy cells that use a day's warmth to prove they are dry and sealed

**Problem.** P3. Sealed wing and boom cells can keep a flooded or capsized aircraft afloat only if they are tight and dry. Pumping up dozens of cells for each check is slow.

**How it works.**

The wing, booms and nacelles are divided into sealed air cells for flotation. Each has a small vent for altitude changes, with a float valve. For a test the vents close. The skin then warms, from sunrise, a lamp, warm air, or current pushed through solar cells bonded to the skin. Trapped air warms and its pressure rises.

Each cell has a cheap absolute pressure sensor, two air temperature sensors and a humidity sensor. The controller plots pressure against air temperature. In a tight, dry cell the pressure rises by about 0.35 kPa for each degree. This straight line is known in advance, and there are three outcomes:
- On the line: tight and dry.
- Below the line, or falling when temperature is steady: leaking.
- Above the line with high humidity: tight but wet, because evaporating water adds vapour pressure.
From 20 to 25 C, dry air adds about 1.7 kPa. Water can add up to 0.8 kPa more. A wet cell also warms late: 5 kg of water needs about 21 kJ per degree, while 0.5 m3 of air needs about 0.6 kJ. A thermal camera or skin sensor then shows a cool patch over the water. A cell that both leaks and holds water can look normal at one moment, so the test also holds temperature steady and watches for a fall, and reads humidity.

The matching cell on the other wing is the comparison, which removes most effects of cloud and wind. A shared sensor outside removes weather pressure. For a 0.5 m3 cell a 1 mm hole lets the pressure fade in about 4 minutes and a 0.5 mm hole in about 17 minutes [calculated], so a 20 to 30 minute hold can find both. A relief valve limits pressure to the skin's allowed value. Vents reopen before flight and a switch confirms it.

The result feeds the load plan (INV-M06). Only cells that passed recently count as buoyancy. A failed cell is treated as flooded, and the plan either still passes, asks for foam blocks in the hold, or reduces the load.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Cell volume | 0.1 to 1.5 | m3 | INV-M15 volumes divided into 4 to 12 cells per half wing, estimate |
| Air temperature rise | 2 to 10 | C | Estimate; test needed |
| Pressure rise, dry and tight | 0.35 | kPa per degree C | Gas law at 20 C and sea level |
| Extra from water, 20 to 25 C | 0 to 0.8 | kPa | Vapour pressure of water |
| Hold time | 10 to 40 | minutes | Leak sum for 0.5 to 1 mm holes |
| Relief setting | 2 to 5 | kPa | Estimate; set by skin strength |
| Pass valid for | 1 to 30 | days | Estimate; set from service data |

**Variations.**

- Heat from sun, solar cells run backward, warm-air hose, electric mat or a warm hangar
- Cooling at dusk used instead, looking for a pressure fall
- Absolute sensor in each cell, or one sensor switched between cells
- Comparison with the mirror cell, a sealed bottle or a stored record
- Cells in wing, boom, float, pontoon, ship void space or offshore structure
- Hand-held version: plug in a gauge and a thermometer at one port per cell
- Pump added only for a cell that gives an unclear result

**Why it may be better.** No pump, hose or gas is needed. Every sunny day can test every cell while the aircraft is parked. The test separates a leak from trapped water, which a simple pressure test does not.

**How to test it.** Digital: a small heat and leak model with cloudy-day weather. Physical: three sealed 20 litre boxes under a lamp: tight, with a 0.5 mm hole and with a cup of water. Name them blind from the graph.

**Closest earlier work found.**

- [EP 2639161 A1, finding leaks in an aircraft wing](https://data.epo.org/publication-server/rest/v1.2/patents/EP2639161NWA1/document.html). Claim 1 forms a seal inboard of the root rib and introduces gas. We introduce no gas and use warmth
- [US 4,947,352, temperature compensation in leak detection](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4947352). Treats temperature as an error to remove. We use it as the pressure source
- [TNO paper on finding defects in thin-film modules](https://publications.tno.nl/publication/34631325/GZo086/m11027.pdf). Heats solar modules to find defects in them. It does not test a cell behind them
- [Transportation Safety Board of Canada study SA9401](https://bst-tsb.gc.ca/eng/rapports-reports/aviation/etudes-studies/sa9401/sa9401.html). Study of people trapped in capsized seaplanes. It shows the need

## INV-X06: Air leak readings turned into a forecast of how long the aircraft stays afloat

**Problem.** P3 and P8. A seal test gives an air-flow number that means little to a crew. They need to know how fast water would enter and how long they have.

**How it works.**

Every watertight boundary has two seals with an open groove between: ramp, inner door, hull section joints, wheel-well flanges and service connectors. One small air unit with a valve block tests them in turn. It uses gentle suction in the hull joints and gentle pressure in the ramp gallery. Flow at the two ends of a joint chain names the leaking joint.

The controller converts air flow Qa into likely water flow Qw at the depth of that seal. Two formulas set the range:
- Hole-like leak: Qw = Qa x square root(air density / water density) x square root(dPw / dPa). At equal pressure this is Qa / 29.
- Long, narrow leak: Qw = Qa x (air viscosity / water viscosity) x (dPw / dPa). At equal pressure this is Qa / 58.
dPa is the test pressure and dPw is the water pressure at the seal for the present load and tilt. The larger answer is used. For example, 10 litres a minute of air at 1 kPa means 11 to 21 kg of water an hour at a depth of 10 cm. At 1 m depth the hole formula gives about 67 and the narrow formula about 106 kg an hour, so the order changes and both must be calculated. Very fine gaps may hold water back by surface tension. No credit is taken for this.

Each flow goes to the compartment behind that seal. The flotation program steps forward in time, fills compartments, updates tilt and depth, and repeats, because a deeper seal leaks faster. It reports: 'Left wheel well: 14 kg an hour. Ramp sill reaches its limit in 9 hours with pumps off.' The load planner uses the same model before cargo is accepted. The crew sees green, amber or red based on hours in hand, not on an unexplained air number.

When moored, the leak finder (INV-A07) measures the real rise in water. The ratio of real to forecast flow is stored for that seal type. After enough cases it narrows the range, but a person must approve any less cautious value. A calibrated pinhole checks the air unit before each session.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Test pressure or suction | 1 to 10 | kPa | INV-W06 and INV-S02 overlap, estimate |
| Air-to-water volume ratio at equal pressure | 29 to 58 | ratio | Calculated from density and viscosity near 20 C |
| Smallest air flow of interest | 0.5 to 10 | litres per minute | Estimate |
| Depth of seals below water | 0 to 1.7 | m | Concept hull, estimate |
| Time step | 1 to 10 | minutes | Estimate |
| Hours in hand for green | 12 to 72 | hours | Estimate; an operator and regulator would set it |

**Variations.**

- Suction, pressure or pressure-fade test
- Air, nitrogen or a tracer gas
- One central air unit, a hand-held unit or the suction of the hull step as the source
- Correction by seal type, temperature and direction of pressure
- Result as hours, litres a day, number of pumps needed or maximum load
- Used on ferries, workboats, floating docks, submarine hatches or flooded tunnels
- Paper chart version: air flow on one axis, depth on the other, water per hour as lines

**Why it may be better.** One number that a crew can act on covers every seal. Small leaks behind harmless compartments need not stop a flight, and a similar leak behind a critical one does. Maintenance can be ordered by real effect.

**How to test it.** Digital: run the forecast on the concept hull and compare the two formulas. Physical: ten plates with holes, slits and damaged rubber seals. Measure air flow, then water flow at 0.1, 0.5 and 1 m depth, and count how often the larger answer covers the real one.

**Closest earlier work found.**

- [US 2,792,599, Martin double-acting hull door seal, 1957](https://patentimages.storage.googleapis.com/1d/b8/23/8756a0b25ce638/US2792599.pdf). A hull door seal. It gives no flow number and no flooding forecast
- [EP 0027720 A2, locating leaks in oil-filled power cables](https://data.epo.org/publication-server/rest/v1.2/patents/EP0027720NWA2/document.pdf). Finds a cable leak from both ends. It does not predict flooding
- [CargoMax ship loading software](https://herbert-abs.com/cargomax-for-naval-combatants). Works out ship flooding from chosen damage cases, not from measured seal condition
- [US 7,904,259, waterproof testing device](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7904259). A search summary shows a pass range for air flow in electronics. It does not calculate water flow into compartments of a floating craft

## INV-X07: Joint face that carries mixed-batch keys and tests strength and seal together

**Problem.** P3 and P8. Printed joints need proof of strength, sealing, alignment and ageing. Done separately, each check needs its own fittings. One joint face can give all the evidence.

**How it works.**

Two printed ring frames meet. From outside to inside the face has: an outer rubber bead, a narrow air groove, an inner bead, a band of short load keys with three alignment discs between them, and a flat pressure ring. Every key crosses this one joint only and sits in an open pocket.

Five functions share the face.
1. Mixed keys. Keys come from at least three printer-and-powder combinations. Neighbours never match and no combination supplies more than 40% of the joint. One bad batch therefore cannot weaken the whole ring.
2. Proof. A hand pump fills the pressure ring. The bend in the pressure-volume curve gives total clamping force, and pumping on to proof load tests every key at once.
3. Seal under load. During that test an air pump holds slight suction in the groove. The flow is plotted against joint opening. It shows how far the joint can open before the seal leaks, which an ordinary leak test cannot show.
4. Ageing. At set times one key is pulled for a break test. The rule picks keys so that each batch and each wet or highly loaded place is sampled in turn. A key from another batch goes in, still obeying the neighbour rule. The ring is pumped again to confirm that clamping has returned.
5. Alignment and removal. Discs from a stock range set the angle. To change a disc or a section, the keys are released and the ring gently pushes the frames apart, breaking any hardened filler without wedges or hammers.

Water-glycol from the ring must not reach the fine air passages, so the inner bead and an open drain lie between them. The ring is vented in flight.

Light sums: at 0.24 to 0.30 m radius with a 20 mm ring, 360 kN of total clamping (24 keys at 15 kN) needs 11.9 to 9.5 MPa. Two 8 mm beads, a 5 mm groove, a 35 mm key band, the 20 mm ring and edges need a face about 90 to 110 mm deep. That is the main cost. It adds weight at every joint, so the first study must compare it with a plain bolted joint. The proof test covers tension only.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Face depth | 80 to 120 | mm | Sum of the listed parts, estimate |
| Key combinations per joint | 3 to 6 | count | INV-S04 trial; three batches may leave no valid plan for small joints |
| Largest share from one combination | 25 to 40 | % | Estimate |
| Ring pressure | 5 to 15 | MPa | Calculated for 0.24 to 0.30 m radius |
| Opening at which the seal is checked | 0.05 to 0.5 | mm | Estimate |
| Keys pulled per visit | 1 to 6 | per aircraft | INV-S03 |

**Variations.**

- Round boom joint, hull frame, wing box or straight flange
- One ring, several sectors or small separate pads
- Keys drawn by wedge, cam, bolt or tapered sleeve
- Rubber beads, printed plastic seals or sealant with a release film
- Mixed batches by printer, powder, heat treatment, material or maker
- Air suction, air pressure or tracer gas in the groove
- Plain bolts used as the removable test pieces
- Reduced version with only mixed keys, ring and groove

**Why it may be better.** One pump session gives clamping force, proof strength and seal behaviour, and it restores confidence after a test key is taken. The mixed-batch rule lets one pulled key speak for many joints.

**How to test it.** Digital: strength of a ring with every key from one batch weakened by 30%, for mixed and unmixed joints. Physical: printed 150 mm plastic joint with 12 keys, a bicycle inner-tube ring and an aquarium pump. Hide one loose key and one weak batch.

**Closest earlier work found.**

- [EP 2105609 B1, sensorised joint for wind turbine blade sections](https://data.epo.org/publication-server/rest/v1.2/patents/EP2105609NWB1/document.html). Sensors on joint bolts. Ours needs none
- [US 5,816,530, structural life monitoring system](https://patentimages.storage.googleapis.com/pdfs/US5816530.pdf). A pre-cracked piece carried on a structure. Our test pieces carry the joint load and come from chosen batches
- [EP 2132092 B1, fitting part assemblies](https://data.epo.org/publication-server/rest/v1.2/patents/EP2132092NWB1/document.html). Fits parts with made-to-measure spacers. We use stock discs
- [US 12,152,709, sealing and monitoring a bolted flange joint with vacuum](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12152709). Vacuum watch on a sealed flange. It does not read the seal while the joint is forced open

## INV-X08: Boom-end motors that help land, dock and shake-test their own booms

**Problem.** P4 and P10. Electric helper propellers and their battery add weight at the worst place for boom vibration. They should also check that vibration and pay for some of their weight.

**How it works.**

Each tail boom ends in an electric motor with a folding propeller. A shared battery, charged by solar skin or shore power, supplies them. In use they give a short push before touchdown and steer when docking. On the ground the same motors test the booms.

For a full test the engines are stopped, the aircraft is tied down or moored, and a lock holds the blades folded. A 50 to 200 g test weight clips to each hub at a known radius. The motors turn slowly from 3 to 20 turns a second. Their controller keeps the two weights in step, then opposite, then drifting slowly past each other. In-step forces mainly excite motions where both booms move together. Opposite forces mainly excite motions where they move against each other and twist the tailplane. The boom end moves most in these shapes, so a small force is enough. With 100 g at 0.15 m the force is 5 N at 3 turns a second, 59 N at 10 and 237 N at 20 [calculated]. Accelerometers at the tail, boom middles, wing and hull give frequency and damping. The program stops if movement passes a limit.

The battery is tested in the same session. It must deliver a short high-power pulse with propellers open and people clear, so one record covers cells, inverter, motor, blade opening and booms. A shorter weekly test uses only the small natural imbalance. It compares left with right and with the baseline for the same fuel, load and support.

The result also chooses the slide-in boom stiffeners (INV-S12). Adding motors lowers boom frequency. The test shows the change before flight and the lightest safe-looking stiffener set is then studied in the full flutter model. A frequency change of 3 to 5% on one side asks for an inspection. The test never clears an aircraft for flight and is locked out in the air.

Balance needs care. The pair adds 45 to 110 kg about 11.6 m behind the balance point, moving it back by 0.06 to 0.15 m. That also makes the stern float lower. Tail balance weights must be removed or the battery moved forward to compensate.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Motor power, each | 20 to 120 | kW | INV-E01 |
| Pack energy | 3 to 8 | kWh | INV-E04 |
| Test speed | 3 to 20 | turns per second | Expected boom range, estimate |
| Test weight times radius | 0.005 to 0.03 | kg m | Estimate; 0.015 gives the forces above |
| Balance shift from the pair | 0.06 to 0.15 | m aft | Calculated at 8,618 kg |
| Change that asks for inspection | 2 to 10 | % of frequency | INV-S13 |

**Variations.**

- Clip-on weight, a weight that slides out by motor speed, or natural imbalance
- Motors at boom ends, fin tips, wing tips or outer floats
- In step, opposite, drifting or one side only
- Folded blades, removed blades or feathered blades
- Torque pulses to excite twist, instead of rotating weights
- Aircraft on wheels, on soft tyres, moored or hung on cords
- Used on a drone, a wind turbine or a multi-rotor frame

**Why it may be better.** A repeatable boom test takes minutes and uses equipment already aboard. Electric motors keep an exact speed and angle, which turboprops do less easily. The motors also earn weight by docking and landing work.

**How to test it.** Digital: beam model of twin booms with 0 to 55 kg at each end and two rotating forces. Physical: a 1 m twin-boom frame with two hobby motors, coins as weights and phone sensors. Loosen one hidden joint and find it.

**Closest earlier work found.**

- [Modal parameter extraction via propeller-driven vibration testing, 2026](https://arxiv.org/abs/2601.08123). One motor and propeller on one wing spar. The abstract describes no pair of motors, added weights or twin booms
- [NASA XV-15 ground vibration test](https://ntrs.nasa.gov/citations/19940031465). Ground vibration test with normal equipment
- [Compound helicopter with tail booms (EP2690010B1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP2690010NWB1/document.html). Boom-end propulsive devices driven by shafts from the main engines
- [Electrically powered aerial vehicles (US20140097290A1)](https://patents.google.com/patent/US20140097290A1/en). Electric aircraft with several motors. It is not used as a boom test

## INV-X09: One floating base for cargo, stretcher, clinic battery and dock

**Problem.** P3 and P7. Pallets, stretcher bases, battery frames and dock parts would each need locks, crash tests and storage. A common floating base needs one pattern, and it can stay behind as a dock.

**How it works.**

The base is a flat sealed box filled with closed cells. It comes as one tile, or two tiles pinned end to end. Four to eight vertical holes match drop pins in the aircraft floor. The same pattern on top accepts any module. All edges have matching hinge loops, so any base can join another.

Tops: a freight deck with tie-downs, a stretcher tray with foam sides, a sealed battery box, spare foam blocks, or a plain dock deck. Heavy parts sit low, but a battery stays above the float in its own vented box and never inside the buoyant part. Pins hold the base down against crash loads and against its own lift if the hold floods. One handle releases all pins, but only with the ramp or exit open.

At the destination, freight bases float ashore on a line. The battery base floats or rolls to a clinic, or is pinned into the dock and feeds lights, a rinse pump and the next aircraft. A stretcher base floats a patient out to the open ramp bay and locks into the same holes without a change of bed. Empty bases become the dock. Later flights bring only tops and return empty batteries.

The load planner holds one record for each base: weight, balance, sealed volume, lock strength and where it may sit. It counts buoyancy only if locks can hold the full upward force. It also keeps enough bases aboard for the flooding case, so the crew cannot leave behind buoyancy needed for the flight home. A coloured seal shows a base has been used as a dock and must be inspected before flying again.

Light sums: a 1.0 x 1.2 x 0.25 m tile displaces 308 kg of sea water. At 35 kg it can carry about 120 kg while half submerged. A 1.2 x 2.0 x 0.25 m pair displaces 615 kg. With a 250 kg battery and 60 kg base it floats about 126 mm deep, half its thickness. Tipping must be checked separately, because a tall battery or a patient on one side raises the risk. Outriggers or two joined bases give more roll strength.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Tile size | 0.8 to 1.2 by 1.0 to 1.25 | m | INV-M02, estimate |
| Thickness | 0.15 to 0.30 | m | Estimate |
| Base weight per tile | 20 to 35 | kg | INV-M02, estimate |
| Load per tile at half depth | 80 to 160 | kg | Calculated for 0.25 m thickness |
| Drop pins | 4 to 8 | count | INV-M14 |
| Lock strength upward | 1.5 to 4 | times full buoyancy | INV-W09 |
| Battery top | 10 to 40 | kWh | INV-E11, limited here by weight |

**Variations.**

- Foam-filled, honeycomb, rotomoulded or printed shell
- Rectangular, hexagonal or half-width tiles
- Pins from below, from above, quarter-turn studs or bayonet locks
- Tops for water tanks, a cold box, a workshop, seats or a toilet
- Outriggers, side foam or paired bases for tipping
- Ropes, hinges or rubber links for the dock
- Used from boats, trucks, helicopters or hovercraft

**Why it may be better.** One floor lock and one float test support many uses, and packaging becomes a dock and power point. The flooding rule stops useful buoyancy being given away by mistake.

**How to test it.** Digital: tipping and flooding sums for each top. Physical: one 1:4 base with weights as freight, a doll and a dummy battery. Test in waves, then lock into a sunken box and measure the pull on the pins.

**Closest earlier work found.**

- [US 8,418,631, buoyant pallet with inflatable bladders](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8418631). A pallet that floats on inflated bladders. Ours has fixed buoyancy and accepts several tops
- [US 6,923,606, medical evacuation patient pallet](https://patents.google.com/patent/US6923606B2/en). A patient pallet. It does not float or join into a dock
- [US 4,604,962, modular floating dock](https://patents.google.com/patent/US4604962). A modular dock. It is not an aircraft pallet
- [US 8,438,981, pallet with buoyant characteristics](https://patents.google.com/patent/US8438981B2). A buoyant pallet. The summary shows no aircraft lock, medical top or battery top

## INV-X10: Water-lane ticket that ends when waves, debris or escape routes run out

**Problem.** P5 and P9. Wave data, debris checks and engine-failure plans each go out of date at different times. A crew needs one direction and one time after which the lane is no longer known to be good.

**How it works.**

Two or three small buoys mark a lane. They send waves, wind and their health. Each also releases a cheap floating marker on a thin line for a few minutes. The marker's speed, compared with wind, gives the local current and the wind share. These two numbers are used twice: to work out how soon unseen debris could drift in, and where an aircraft with stopped engines would drift.

A drone or boat checks the lane and a belt around it. The program then calculates four end times for every lane and direction:
1. Waves: when buoy data becomes too old, or the trend reaches the hull limit.
2. Debris: belt width divided by the largest likely drift speed.
3. Escape: the last moment at which an aircraft stopped anywhere on the lane could still reach safe water, or drop an anchor, before a hazard.
4. Local limits: quiet hours, daylight, tide depth or expected boats.
The ticket shows the earliest time and its cause, for example: 'Lane 2, land toward 070, good until 14:22, debris limit.' It includes object size searched for, wave data, signature and a map. Any buoy can cancel it if wind jumps or it comes loose. The drone rechecks only the upstream strip when debris is the limit.

A 100 m belt at 0.3 m/s lasts about 6 minutes. A 200 m belt at 0.1 m/s lasts about 33 minutes [calculated]. So the final check is timed for about ten minutes before arrival, and a ticket can be renewed while the aircraft descends.

In cruise, a planner may suggest resting one engine only where a ticketed lane or suitable airport is within gliding distance and the ticket lasts longer than the glide plus margin. The resting engine is fully shut down with no fuel flow and uses its maker's normal start. Far from shore there is usually no ticket, so both engines run.

The ticket advises people. It does not steer the aircraft or move its control surfaces. It uses buoys, not an airborne radar. A pilot still inspects the water.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Buoys per lane | 2 to 3 | count | INV-A14 |
| Checked belt | 50 to 200 | m | INV-A15 |
| Largest likely drift | 0.1 to 0.6 | m/s | Estimate |
| Debris time | 1.4 to 33 | minutes | Calculated from the two rows above |
| Marker drift test | 3 to 10 | minutes | Estimate |
| Wave data age limit | 5 to 30 | minutes | INV-A14 |
| Margin beyond glide time | 5 to 15 | minutes | Estimate |

**Variations.**

- Buoys, shore poles, boats or a person with a marked stick
- Drift from a line marker, a free marker with a tracker, a drone view or a current meter
- Drone, boat, shore camera or helper for debris
- Radio message, printed card, coloured lamp or phone page
- Fixed lane, turning circle, helicopter pad or boat channel
- Margin set by time, distance or chance
- Used without the engine-resting part

**Why it may be better.** One field check supplies three calculations, and the crew sees one time with one reason. Limits that end first get rechecked first, which saves drone battery and boat time.

**How to test it.** Digital: simulate 1,000 lanes with random drift and count objects that enter before expiry. Physical: on a lake, mark a 100 m lane with two bottles and release oranges and wood outside it. Compare the first arrival with the ticket.

**Closest earlier work found.**

- [OpenDrift](https://opendrift.github.io/). Open tool for drift of objects at sea. It does not issue a landing-lane time
- [OpenMetBuoy, open wave buoy](https://arxiv.org/abs/2201.08384). An open wave buoy. It reports waves only
- [Obstacle detection for water runways, 2024](https://www.vicomtech.org/en/rdi-tangible/publications/publication/efficient-classagnostic-obstacle-detection-for-uavassisted-waterway-inspection-systems). Finds obstacles on water runways from a drone. The summary gives no expiry time
- [Operating engines in an asymmetric regime (EP3693583B1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP3693583NWB1/document.html). Controls a standby engine. It does not depend on a proven water lane

## INV-X11: Swappable hull-step unit that carries its own load, repair and wear record

**Problem.** P5 and P8. The bottom near the step takes hard water impacts, wear and design changes. A fixed hull must be measured in place and repaired in place. A swappable unit can do both on a bench.

**How it works.**

The last 0.5 to 2 m of the front hull bottom, the step face and the first part of the rear bottom form a bolted unit below a permanent watertight floor. The unit has 6 to 16 strain gauges on its inner ribs, a memory chip, numbered repair cells marked on its skin and one multi-pin plug.

Bench calibration: before fitting, the unit is bolted to a stiff test frame with the same bolt pattern as the aircraft. An air or water bag presses each cell at known pressure. The gauge readings make a table that turns later strains into cell pressures. After fitting, only two or three cells are pressed again. If readings differ by more than about 10%, a bolt, shim or frame is wrong. The full table does not need repeating on the aircraft.

At each landing the program finds the highest pressure in every cell as a share of its limit. One landing above the inspection level marks that cell. The mechanic goes to the printed cell number, taps or scans it, and uses the prepared repair for that cell if needed. Damage and repairs are saved on the chip and in a shared record. The table is measured again on the bench after repair.

The load record moves with the unit, not with the aircraft. A tough beach unit, low-drag unit or test shape can be swapped in and its history continues where it left off. A shared fleet can exchange units and charge fairly for wear. Designers can compare shapes at equal landing loads, because every unit is measured in the same way.

The front lip overlaps like a roof tile. Drains stop water collecting between unit and floor. The watertight floor, not the unit, protects the hull. Gauge wires and the plug stay on the dry side. If electronics fail, a crushable layer and a fixed inspection interval remain.

The space is contested. Hull cooling panels, docking inlets and a wheel recess cannot use the same area. Each unit is therefore made in a stated version: plain, step-drain and jet, or cooling. The hull forward and aft still needs its own evidence.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Unit length | 0.5 to 2.0 | m | INV-W04 |
| Gauges | 6 to 16 | count | One for every two or three cells, INV-A06 |
| Bench bag pressure | 5 to 30 | kPa | INV-A06 |
| Allowed bench-to-aircraft difference | 5 to 15 | % | Estimate |
| Repair cell | 150 to 500 | mm | INV-S08, limited here to small panels |
| Inspection level | 60 to 90 | % of cell limit | INV-A06 |

**Variations.**

- Full-width unit, left and right halves or small tiles
- Strain gauges, optical fibre, pressure sensors or crush markers
- Memory on the unit, a printed tag or a paper logbook
- Air bag, water bag, sand or a hydraulic pad for calibration
- Bolts, keys or quarter-turn locks
- Applied to floats, boat bottoms, landing skids or hydrofoils
- Shape, material or drainage changed one at a time for research

**Why it may be better.** Calibration can be done indoors on one small part. Repairs, records and testing use the same numbered cells. A bad landing need not keep the whole aircraft out of service while the unit is examined.

**How to test it.** Digital: compare the strain table on a stiff frame and on a flexible hull. Physical: a 0.4 m printed unit with four gauges. Calibrate with a water bag, move it to a model hull and drop it in a pool beside pressure sensors.

**Closest earlier work found.**

- [US 6,042,052, folding step fairing, filed 1998](https://patentimages.storage.googleapis.com/b6/b1/7f/e7de6790a5b9d1/US6042052.pdf). A folding step fairing. It is not an instrumented structural module
- [US12246851B2 impact monitoring](https://patentsgazette.uspto.gov/week10/OG/html/1532-2/US12246851-20250311.html). Impact alert from strain changes. It uses a fixed structure and several landings
- [Aalto University ice-load work with strain-to-pressure matrices](https://aaltodoc.aalto.fi/items/9540aff3-f096-4c24-a93d-18a7d42a3b92). Turns strain into ice pressure on a ship. It has no swappable panel or record that moves with it
- [EP 3321189 B1, reconditioning a damaged component with an insert](https://data.epo.org/publication-server/rest/v1.2/patents/EP3321189NWB1/document.html). Scans damage and makes a custom insert. We use repair cells prepared beforehand

## INV-X12: Fresh-water store sorted by salt, with landing leftovers used for rinsing

**Problem.** P6 and P10. Salt rinsing needs 60 to 300 litres, and a hydrogen version may need 40 to 120 kg of cooling water. Carrying separate supplies wastes payload.

**How it works.**

Rain from the wing, dock water, desalinated water and fuel-cell water enter one valve block. A meter reads how well the water conducts electricity, which shows its salt content. The block then sends it to one of three soft tanks.
- A, very pure: engine rinse and cooling boiler. Fuel-cell water or rain passes a resin filter first.
- B, fresh: final rinse of seals, wheel wells, hinges and propellers.
- C, used but only slightly salty: first wetting of the dirtiest places.
Water above the C limit goes overboard. Drinking water has a separate, protected supply.

Rinsing runs from dirty to clean. Each zone gets a pulse from C, a wait, then B. Its runoff is caught in an open cup and tested with a hand or swing-in probe. Clean runoff returns to C. Salty runoff leaves. The same water can therefore work twice.

The fuel-cell version has a second saving. Its boiler tank must be full for takeoff and a possible second climb. A lock keeps this reserve until landing. Most normal flights will not use all of it. After landing the lock opens and the remaining water, already warm, becomes the first engine or seal rinse. Warm water dissolves dried salt faster. The tank then refills from rain, a dock or fuel-cell water before the next flight. A sensor checks for coolant before any reuse, and contaminated water is kept out.

A planner shows litres of each class, the next flight's reserve and what can be rinsed now. If water is short it treats seals, wheel wells and engines first. If the boiler reserve is below its limit, rinsing stops and the aircraft cannot use fuel-cell takeoff power.

Light sums: 5 mm of rain on the concept wing gives 148 to 196 litres after the first 1 mm is thrown away. If 60 kg of an 80 kg boiler reserve remains, it could cover most of a small rinse. In a turboprop aircraft tank A is only 20 to 40 litres and there is no boiler. Tanks sit near the balance point and are emptied before a dry-weather cargo flight unless water is needed.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Tank A | 20 to 120 | litres | INV-E10 and INV-E07; high end only with a boiler |
| Tank B | 30 to 100 | litres | INV-W13 and INV-M08 |
| Tank C | 20 to 80 | litres | Estimate |
| Limit for A after resin | 0.001 to 0.02 | mS/cm | INV-E10 |
| Limit for B | 0.2 to 1 | mS/cm | Estimate |
| Limit for C | 1 to 5 | mS/cm | Estimate; sea water is about 50 |
| Rain collected at 5 mm | 148 to 196 | litres | Calculated from INV-E10 after 1 mm first flush |

**Variations.**

- Two, three or four water classes
- Soft bags, hull tanks, dock tanks or a trailer
- Sorting by conductivity, density, colour strip or manual test
- Boiler reserve, fire-water reserve or landing ballast as the reused supply
- Fixed nozzles, hand lance or edge-rail nozzles
- Automatic valves or a colour-coded hand valve
- Used on boats, coast-guard vehicles, drones or offshore machines

**Why it may be better.** Safety water becomes maintenance water after its flight job is finished. Reusing the last clean runoff could cut fresh-water use by about 20 to 50% [estimate]. One valve block and meter replace several.

**How to test it.** Digital: a month of flights with random rain and water use, comparing sorted and unsorted tanks. Physical: salt-spray two printed wheel wells, rinse one normally and one by class, then compare litres and remaining salt.

**Closest earlier work found.**

- [Turbine engine cleaning systems (CA2959763A1)](https://patents.google.com/patent/CA2959763A1/en). Cleans turbines with water already aboard. It does not sort water by salt or use a landing reserve
- [US 7,849,878 family, wash completion from conductivity](https://patents.justia.com/patent/20100147330). Stops an engine wash by reading the runoff. It is one step, not a water store
- [Fuel cell water used to cool radiators (US11909078B2)](https://patents.google.com/patent/US11909078B2/en). Uses fuel-cell water for cooling. It does not reuse the reserve for salt rinsing
- [US 4,068,162, rinse tank control by conductivity, 1970s](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4068162). Factory rinsing controlled by conductivity. It is old ground to build on

## Notice

These ideas were drafted by AI systems and no person has checked them yet. This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
