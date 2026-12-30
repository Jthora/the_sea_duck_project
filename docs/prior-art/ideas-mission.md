# Shorter disclosures: missions and safety

| | |
|---|---|
| Disclosure number and version | IDEAS-MISSION, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by AI systems |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Flying boats and amphibious aircraft: missions and safety |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

These 15 ideas are shorter than a full disclosure. Each gives the problem, how the idea works, sizes, variations and a test. Problem numbers such as P3 refer to the [problem list](../problems.md). Some ideas may later get a full disclosure of their own. Every number is an estimate unless a source is given.

## INV-M01: Weighing and balancing the aircraft while it floats

**Problem.** P1, P7 and P3. There are no scales at a beach. A wrong cargo weight, a wrong balance point or a slow leak can go unnoticed until takeoff.

**How it works.**

Four to six pressure ports in the hull bottom and a two-axis tilt sensor measure how the moored aircraft sits. Place ports at about 20%, 43% and 57% of hull length and on both sides, because the sketched hull floats nose-up and its first metres are dry. A table made from the hull shape converts depth and tilt into displaced volume and its centre. A conductivity and temperature probe gives water density. Weight is volume times density, corrected for wing lift from a wind reading. The balance point lies on the vertical line through the centre of the displaced volume.

The software averages for one to five minutes, reports its own uncertainty and refuses to give a number when waves or wind are too large. It then does three checks. First, weight and balance must match the cargo list plus fuel within a set band. Second, each item is checked as it crosses the ramp, by the step change it causes. Third, with loading stopped, a steady rise in weight or a drift in tilt warns of water entering, and the direction of drift suggests which compartment. A known 100 kg weight moved a measured distance recalibrates the system. The pilot still completes the approved loading calculation; this is a second check.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Pressure ports | 3 to 8 | ports | Three find depth, pitch and roll; more give averaging and a spare |
| Draft change per 100 kg | about 5 | mm | Estimate from the concept hull sections with the balance point at the wing quarter chord: 0.967 m at 8,518 kg against 0.972 m at 8,618 kg |
| Pitch change per 0.1 m balance shift | about 0.4 | degrees | Estimate from the concept hull sections with the balance point at the wing quarter chord |
| Averaging time | 60 to 300 | s | Estimate: 0.1 m waves leave roughly 50 to 100 kg of error after two minutes |
| Wind limit | 0 to 5 | m/s | Estimate: 5 m/s gives about 48 kg of lift at a lift coefficient of 0.5 |
| Water density | 995 to 1,030 | kg/m3 | Fresh against sea water changes the answer by about 2.5%, or 215 kg |

**Variations.**

- Ultrasonic or radar gauges looking down from the wing instead of pressure ports
- Clip-on external gauge strips with no hull holes
- Camera reading painted draft marks at bow and stern
- Strain gauges in the mooring or wing-float struts to correct for side load
- Sideways shift of a known weight to estimate the height of the balance point before the wing floats touch
- Machine-learned correction trained on many weighed loadings
- Same sensors used in flight as a hull-pressure and leak record

**Why it may be better.** No scales, no extra crew and one sensor set for weight, balance and leaks. Estimated accuracy in sheltered water is about 100 kg and 30 mm, which must be proved.

**How to test it.** Digital: add noise and waves to the hull table and recover known loadings. Physical: a 1 m printed hull in a tub with kitchen weights, then a small boat with pressure sensors.

**Closest earlier work found.**

- [US 2,409,310, weight and balance indicator for seaplanes (1940s)](https://patents.google.com/patent/US2409310). It already uses pressure gauges along the waterline to show weight and balance. We add water density, wind, wave averaging, a cargo-list check and leak detection.
- [US 11,001,392, weight and balance hardware and software](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11001392). Seen in search text only: a level sensor blocks readings when the vehicle is not level. Ours uses the tilt as the main balance measurement.

## INV-M02: Cargo pallet that floats ashore and becomes the dock

**Problem.** P3. Beaches have no forklift or dock, and flying empty pallets home wastes payload.

**How it works.**

The pallet is a sealed hollow or foam-filled tile, light enough for two people. Its underside has two or three low-friction runners that slide on the hold floor and act as keels in the water. Its top has recessed tie-down points on a fixed grid. All four edges carry the same loop-and-pin hinge, so any edge joins any other.

In the aircraft, tiles are pinned to each other and to two floor rails, forming a rigid cargo floor. At the ramp the crew pulls the edge pins and slides one tile at a time into the water. Each tile floats its own load with its deck clear of the water, and one person wades it ashore or pulls it on a line. The runners then act as a sled on sand.

Unloaded tiles stay behind. Pinned edge to edge, with the same hinge pins, they form a walkway or work platform that bends with the waves. A few tiles have a moulded pocket for an anchor post. After a planned number of flights the base has a dock that was delivered as packaging. A dock tile with damaged sockets is retired from flight use by cutting off a coloured corner tab, so it cannot return as an aircraft pallet.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Tile length and width | 0.8 to 1.2 by 0.8 to 1.25 | m | Must pass a ramp 1.3 m clear in the show drawing, or about 2.1 m in the widened version |
| Tile thickness | 0.15 to 0.35 | m | 1.2 by 1.0 by 0.3 m displaces 360 kg in fresh water, enough for a 30 kg tile and 250 kg load with some freeboard (estimate) |
| Empty tile weight | 15 to 35 | kg | Two-person lift; target, not a design result |
| Hinge pin spacing | 150 to 400 | mm | Estimate to share load and still align by hand |
| Tiles for a useful dock | 8 to 30 | tiles | About 10 to 36 m2 of deck with 1.2 by 1.0 m tiles |

**Variations.**

- Rotationally moulded, welded sheet, foam-core laminate or large-format printed shell
- Hexagonal, triangular or half-width tiles
- Rope, webbing or living hinges in place of pins
- Folding sides that turn the tile into a small punt
- Tile filled with drinking water or sand on arrival to act as an anchor or ballast
- Tile used as building floor, stretcher base, water tank or solar panel mount
- Beach wheels that plug into the tie-down sockets

**Why it may be better.** It replaces the pallet, forklift, tender and dock kit with one part. Crews carry fewer items home. Cost and weight are unproven.

**How to test it.** Digital: flotation and tipping of one loaded tile, and hinge loads in 0.3 m waves. Physical: two half-size foam tiles in a pool with sandbags, then a drag test on sand.

**Closest earlier work found.**

- [US 8,418,631, buoyant pallet with inflatable bladders](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8418631). A floating pallet that can be dropped from an aircraft is already described. Ours has no bladders or gas bottle, and links into a permanent dock.
- [US 5,213,447, interconnecting water platform](https://patents.google.com/patent/US5213447). Modular floats that join. It is not an aircraft floor pallet with cargo restraint.
- [US 6,179,525, floating dock section](https://patents.google.com/patent/US6179525B1/en). Dock sections only; they do not arrive as freight.

## INV-M03: String of floating parcels paid out from the ramp

**Problem.** P3. Shallow reefs, surf or mangroves can stop the aircraft reaching shore, and beaching puts the hull at risk.

**How it works.**

Relief goods are packed so that every parcel floats by itself, then clipped at equal spacing to one floating line. The packing rule is simple: total mass divided by outside volume must stay below a set limit. Drinking water almost carries itself, because fresh water is about 2.5% lighter than sea water and a small air space in each can adds the rest.

Parcels sit in the hold in zigzag order on a low-friction floor. The moored or slowly drifting aircraft sends a light messenger line ashore by swimmer, small boat, throw line or drone. People ashore haul the main line and each parcel pulls the next down the ramp. A friction brake on the ramp controls speed. A weak link at the ramp breaks if the line snags, and every parcel clip opens under a lower load than the main line, so a caught parcel is left behind instead of stopping the string. The last parcel carries a small drogue (water parachute) to keep the string straight and a tag line for recovery.

Engines are stopped, or the ramp-side propeller is locked, while the line is in the water. Parcels leave in an order worked out beforehand so that the balance point and ramp height stay in range.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Parcel mass | 10 to 30 | kg | One or two people can lift it from the water |
| Parcel average density | 600 to 950 | kg/m3 | Below fresh water at 1,000 kg/m3, with margin for a wet carton |
| Spacing on the line | 0.5 to 2.0 | m | Estimate: close enough to shelter each other, far enough to clear the ramp |
| Hauling force, 40 parcels at 0.5 m/s | 100 to 400 | N | Estimate from about 10 N of drag on a leading 0.4 by 0.25 m face, less for those behind |
| Weak link strength | 0.8 to 2.0 | kN | Estimate: above hauling force, below ramp and clip strength |

**Variations.**

- Water cans with moulded clip ears instead of cartons
- Sealed tube or net sock holding loose parcels
- Two parallel strings released from each side of the ramp
- Endless loop line that returns empties
- Aircraft taxis slowly along the shore while paying out
- Shore end pulled by a hand winch, animal, vehicle or small boat
- Parcels that link rigidly to form a raft on arrival

**Why it may be better.** The aircraft stays in deep water and needs no lighter, dock or crane. One tonne in about 40 parcels could be ashore quickly, though no time has been measured.

**How to test it.** Digital: line tension and balance-point change parcel by parcel. Physical: 20 filled water cans on a rope in a lake, hauled with a luggage scale.

**Closest earlier work found.**

- [US 11,891,041, air-cushion vehicle with dual-rail cargo system](https://patents.google.com/patent/US11891041B2/en). It slides pallets from a moving air-cushion vehicle onto land. Ours lets linked parcels float off a flying boat.
- [US 3,494,318, container train for transport by water](https://patents.google.com/patent/US3494318A/da). A large ocean train pushed by engine boats, not hand-hauled relief parcels.
- [US RE30,040, vessel with a flooded hold for floating cargo](https://patentimages.storage.googleapis.com/7b/49/5a/c28a9bc4fc1853/USRE30040.pdf). Barges float out of a ship's flooded hold; they are not linked for hand hauling.

## INV-M04: Stern beaching held by a bow anchor and a load-sensing ramp

**Problem.** P3. The 1950s R3Y-2 flying boat opened its nose onto beaches, but pilots found it almost impossible to hold steady while loading.

**How it works.**

On approach the aircraft drops a small anchor from the bow well offshore, turns, and backs toward the beach with reverse propeller thrust or a hand line while the bow line pays out. It stops with the hull still afloat and lowers only the ramp tip to the sand. The ramp hinge floats up and down in a slotted or compliant mount, and a replaceable foot spreads the load.

Load pins at the ramp hinge measure how hard the ramp presses. A bow winch and two crossed stern lines then keep that load inside a band. Too low means the ramp is about to lift and the aircraft can swing; the winch eases. Too high means the hull is settling onto the beach as the tide falls or cargo comes aboard; the winch pulls the aircraft off a few centimetres. A light shows people when to step on the ramp. If load leaves the band for a few seconds, or side load grows, an alarm clears the ramp, the stern lines release and the bow winch hauls the aircraft into deeper water without engines.

The bow anchor also points the aircraft at the waves, the direction in which it copes best.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Ramp tip load | 0.5 to 5 | kN | Estimate: enough grip, but under about 6% of aircraft weight |
| Bow line length | 30 to 100 | m | Estimate for 2 to 8 m of water and a line-to-depth ratio of 7 or more |
| Winch pull | 2 to 10 | kN | Estimate: 10 m/s wind on about 40 m2 side area gives roughly 2.5 kN |
| Hull bottom clearance | 0.2 to 0.6 | m | Must exceed local wave movement; stop when it does not |
| Time out of band before release | 2 to 10 | s | About one to three wave periods; to be tested |

**Variations.**

- Fixed-length elastic line instead of a winch
- Hand-cranked winch with a simple load gauge
- Beach anchors on land with no bow anchor
- Bow-on version with a nose door
- Ramp foot as skid, roller, mesh mat or inflatable bag
- Tilt and depth sensors in place of load pins
- Automatic release triggered by wave height from a buoy

**Why it may be better.** The hull need not touch sand, propellers can be stopped, and departure does not depend on starting an engine. All forces are estimates.

**How to test it.** Digital: moored-boat model with tide, waves and changing cargo. Physical: 1:8 model with a spring scale on the ramp in a wave tray, then a pontoon boat.

**Closest earlier work found.**

- [Convair R3Y-2 Tradewind](https://en.wikipedia.org/wiki/Convair_R3Y_Tradewind). It was held nose-on by engine power. Ours lies stern-on, held by an anchor line and the ramp.
- [US 2,476,319, anti-broaching gear for landing craft (1949)](https://patents.google.com/patent/US2476319). Spades on a bow ramp dig into sand. Ours also controls how hard the ramp presses as tide and load change.
- [US 9,796,453, constant-tension mooring winches](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9796453). Boat mooring with automatic tension. It does not use ramp load.

## INV-M05: Ramp bay that floods on purpose to take in people and small boats

**Problem.** P3. The project already plans a watertight inner door ahead of the ramp. The wet space behind it could do useful work.

**How it works.**

The space between the ramp and the watertight inner door is built as a wet bay. Its floor slopes aft, its walls are sealed to above the highest flooded waterline, and nothing in it is harmed by salt water. The flotation calculation treats it as always flooded.

With the inner door shut and an interlock proving it, the crew lowers the ramp below the surface. The sill dips and the bay fills to a chosen depth, held by filling or emptying a small ballast bag at the bow. A swimmer, a floating stretcher or an inflatable boat floats straight in over the sill with no lifting. A net or soft roller on the ramp cradles a person lying flat. A light winch line through the bay helps in waves.

The ramp then closes to a drain position, not fully sealed. Water runs out through large flap valves in the lowest corners. As the aircraft begins to taxi, low pressure behind the hull step helps suck the rest out. When a sensor shows the bay is dry, the inner door may open and the person is carried in on a dry floor. Takeoff is blocked until the bay is empty and the ramp is locked.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Flooded depth | 0.15 to 0.40 | m | Floats a stretcher or a light inflatable; more adds weight and slosh |
| Bay length | 1.8 to 3.0 | m | Room for a 1.9 m stretcher |
| Bay width | 1.3 to 2.1 | m | Drawn ramp width and widened ramp |
| Water held | 0.4 to 2.5 | m3 | Product of the ranges above |
| Extra water height at the sill per tonne aft | about 0.22 | m | Estimate from the concept hull sections with the balance point at the wing quarter chord; load at 12.5 m from the nose |
| Drain opening | 0.02 to 0.06 | m2 | Estimate: 1.2 m3 in roughly 30 s from 0.3 m depth needs about 0.03 m2 |

**Variations.**

- Side door bay instead of a rear bay
- Inflatable dam or folding coaming in place of a rigid inner door
- Mesh ramp that lets water through
- Powered pump drain
- Bay used to launch survey floats, divers or drones
- Bay used as a wet locker for oily or contaminated cargo
- Fixed flooding depth set by an overflow slot, needing no control

**Why it may be better.** People come aboard horizontally and without a hoist, and a leaking ramp becomes a normal condition instead of an emergency. Wave limits are unknown.

**How to test it.** Digital: flotation and tilt with the bay full, with slosh. Physical: 1:10 printed stern in a tub, floating a scaled stretcher in, then timed draining.

**Closest earlier work found.**

- [US RE30,040, vessel with a flooded hold](https://patentimages.storage.googleapis.com/7b/49/5a/c28a9bc4fc1853/USRE30040.pdf). A ship with a permanently flooded hold. Ours floods and drains a small bay on an aircraft.
- [US 9,783,270, stern recovery of a daughter boat](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9783270). Mother ship equipment, not an aircraft that must keep the rest of its hull dry.
- [US 2,411,382, docking flying boats (1940s)](https://patents.google.com/patent/US2411382). Moves the whole aircraft to a dock.

## INV-M06: Load plan that proves the aircraft still floats when flooded

**Problem.** P3, P5 and P7. Cargo changes how much water a damaged hold can take in, yet ordinary aircraft load plans check only weight and balance.

**How it works.**

Each cargo item on the load list carries one extra number: its floodable share, the part of its outside volume that water can fill. A sealed water can is near zero and an open crate is high. The planner places items in the hold as usual, then runs a set of damage cases: hold flooded, each hull compartment flooded, ramp bay plus one other, and a lost wing float. For each it finds the resting draft, tilt and roll stability, and the height of each exit above water.

If a case fails, the planner adds blocks of sealed foam or hollow plastic in the empty spaces and says where. These blocks are also the packing that stops cargo sliding, so they do two jobs. They are tied down, because loose foam would float away or block an exit. Blocks have a colour and simple size code so a loader can follow a drawing. The planner tries positions low and outboard first, since these add roll stability, and rejects any layout that blocks an escape path.

The result is a one-page picture: where cargo goes, where blocks go, and the waterline expected in the worst case. The same data gives the crew a list of what to throw out first.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Hold volume | 14.7 to 17.6 | m3 | Project dimension study, 520 to 620 cubic feet |
| Buoyancy per cubic metre of foam | 950 to 1,000 | kg | Sea water less foam weighing 25 to 60 kg/m3 |
| Block size | 20 to 120 | litres | One-person handling; estimate |
| Floodable share | 0.02 to 0.95 | fraction | From sealed cans to open frames; measure by dunking |
| Spare buoyancy target | at least 80 | % | US rule 23.2310, cited in the project certification study |

**Variations.**

- Inflatable bags in place of foam
- Empty sealed water cans used as blocks
- Blocks printed as thin-walled lattices at the base
- Rule-of-thumb card instead of software
- Optimiser that chooses cargo order for the best flooded result
- Live version that uses flood sensors to update the picture after damage
- Blocks that unfold into flotation aids for people

**Why it may be better.** It makes safety after damage visible for each flight at almost no weight: about 25 to 60 kg per tonne of buoyancy. It is a planning aid until approved.

**How to test it.** Digital: compare the calculator with hand results for a flooded box, then the concept hull. Physical: a model hull with holes, loaded with blocks and sealed or open boxes.

**Closest earlier work found.**

- [CargoMax ship loading software](https://herbert-abs.com/cargomax-for-naval-combatants). Ships already calculate damaged stability for each loading. We found no aircraft load planner that does it.
- [US 4,549,267, stability system for large vessels (1985)](https://uspto.report/patent/grant/4549267). Tracks ship stability as compartments flood. It does not place buoyant packing in an aircraft hold.
- [US 1,776,865, airplane flotation system (1930)](https://patents.google.com/patent/US1776865). Air bags stored inside a fuselage. Ours uses the packing blocks that already restrain the cargo.

## INV-M07: Printed test tongues you ring, then snap

**Problem.** P8. A remote base can print a spare but has no test laboratory to show that the material came out right.

**How it works.**

Every spare is printed with a small comb of flat tongues on the same build plate, or joined to the part by a thin tab. Tongues point along each main build direction and include one deliberately weak notch. The part file states the expected results.

The user clamps the comb in a simple printed or steel holder, plucks each tongue and records the note on a phone. For a tongue fixed at one end, frequency depends on thickness, length, and the square root of stiffness divided by density. The user measures thickness with a caliper, because a 1% thickness error shifts the note by 1%. The app corrects for this and compares absolute notes and the ratio between directions. A wrong ratio points to poor bonding between layers.

The same tongues are then pulled with a hanging luggage scale until they snap at the notch. That gives a strength figure for each direction, on the same piece whose stiffness was just measured. The snapped surface is photographed beside a printed colour and texture card. The broken comb, which carries the part number, is bagged and sent to a laboratory on the next flight.

The decision uses only the comb. It catches wrong material, wrong settings, damp plastic and weak layers. It cannot find a crack or void inside the part, so important parts still need other inspection.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Tongue thickness | 3 to 8 | mm | Thicker tongues reduce the effect of measuring error |
| Tongue length | 40 to 90 | mm | Gives notes a phone can record |
| Expected first note, aluminium | 900 to 1,600 | Hz | Beam formula with 70 GPa and 2,670 kg/m3; 6 by 60 mm gives about 1,380 Hz |
| Expected first note, fibre-filled nylon | 400 to 700 | Hz | Same formula with an assumed 6 GPa and 1,150 kg/m3 |
| Snap force at the tip | 50 to 300 | N | Estimate: 4 mm aluminium notch, 10 mm wide, 60 mm arm, 300 MPa gives about 130 N |
| Accept band on frequency | 2 to 6 | % | To be set from trials; a guess today |

**Variations.**

- Bars hung on threads at the nodes instead of clamped tongues
- Tuning-fork pairs that do not depend on the clamp
- Twisting tongues that measure shear stiffness
- Notches of several depths to estimate crack resistance
- Vibration read by a phone accelerometer, laser or piezo disc
- Tongues soaked in sea water and rung monthly to follow ageing
- Fork left attached to a fitted part as a long-term material sample
- Metal, plastic, ceramic or fibre-reinforced versions

**Why it may be better.** A stiffness and a strength result from one small piece, with a phone, caliper and luggage scale. Most remote printing today has no material check at all [estimate].

**How to test it.** Digital: beam model with thickness and clamp errors. Physical: print 30 combs with three deliberate faults and see whether a blind tester sorts them.

**Closest earlier work found.**

- [US 11,143,630, resonance inspection with witness coupon testing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11143630). The closest work. It rings the part itself and compares it with a standard based on a coupon. We never ring the part.
- [Vibrant announcement of the related European patent](https://www.vibrantndt.com/?p=2177). Confirms the method and that it is patented in the US and Europe.
- [Printed test structures measured by natural frequency (2014 conference paper)](https://utw10945.utweb.utexas.edu/sites/default/files/2014-064-Katz.pdf). It taps a printed test part to find stiffness and track printer consistency. It has no snap test and no accept-or-reject step for a spare.

## INV-M08: Salt rinse that stops itself, using water made on board

**Problem.** P6. Salt corrodes hulls, engines and seals, but island fresh water is scarce and crews guess how long to rinse.

**How it works.**

The removable drinking-water module, which makes fresh water from the sea, fills a small tank while the aircraft is moored. Low-flow spray lines are built into the places that trap salt: the ramp seal, wheel wells, hull step, flap tracks and propeller-side skin. Each zone drains to one low point with a cheap conductivity sensor, which measures how salty the water is.

The controller rinses one zone at a time in pulses: wet, wait, wet. The wait dissolves dried salt and saves water. It stops a zone when the runoff is nearly as fresh as the supply for a set time. If a zone never comes clean, it reports a blocked nozzle, a leaking seal or a new salt trap. The tank order puts seals and wheel wells first, in case water runs short. The last litres pass through a finer filter so that they dry without spots.

The module runs from shore power, solar panels or the aircraft battery at the dock, and only when the crew does not need the water for drinking. The log of litres and time per zone shows which design details hold salt, which helps improve the next aircraft. Engine internal washing follows the engine maker's instructions and is not part of this system.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Water per rinse | 60 to 300 | litres | Estimate for selected zones, not the whole aircraft |
| Energy to make it | 0.4 to 2.0 | kWh | 6 Wh per litre from the project water study |
| Sea water conductivity | about 50 | mS/cm | Common reference value |
| Stop level | 0.5 to 3 | mS/cm | Set at 1.5 to 3 times the supply; to be tested |
| Pulse and wait | 10 to 40 and 30 to 180 | s | Estimate; tune on salted panels |
| Water maker output | 30 to 150 | litres per hour | Unit sizes in the project water study |

**Variations.**

- Hand-held spray with a clip-on runoff sensor
- Rainwater or dock water in place of made water
- Reusing the last clean rinse as the first rinse of the next zone
- Warm water or air knife finish
- Corrosion sensors that request a rinse
- Printed spray manifolds built into the structure
- Rinse done while taxiing in fresh water

**Why it may be better.** Uses less water than a timed hose rinse and leaves a record. Savings have not been measured.

**How to test it.** Digital: salt-dilution model of pulsed rinsing. Physical: a salted door-seal mock-up rinsed by timer and by sensor, comparing litres and swab readings.

**Closest earlier work found.**

- [EP 2,052,792 A2, compressor wash with sensing of rinse completion](https://data.epo.org/publication-server/rest/v1.2/patents/EP2052792NWA2/document.html). Uses drain-water sensing to end an industrial turbine wash. Ours rinses an airframe zone by zone.
- [US 11,371,385, engine foam cleaning with integrated sensing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11371385). Search text says it ends foam flow by measured salinity at a turbine engine exit. We leave engine foam washing out.
- [US 7,459,092, aircraft rinse system](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7459092). A fixed ground system. Search text shows no salt reading as the stop signal.

## INV-M09: Warm-and-dry cycle that stops seaplanes carrying species between islands

**Problem.** Moving between lakes or islands can carry seeds, larvae and eggs in bilges and wheel wells. Drying takes days, which grounds the aircraft.

**How it works.**

After the last water contact, each hull compartment, wheel well and the ramp bay is drained and closed. A small amount of warm fresh water is misted in first, because heat kills more quickly when surfaces are wet. A heater then circulates warm air through a removable hose or built-in duct until the coldest spot reaches the target temperature and holds it. Heat can come from an engine-exhaust exchanger after landing, a ground heater, or solar panels. A dry phase follows, with a fan, until humidity in the space stays low.

Wireless sensors sit where each space warms last: under stringers, behind seals and in the lowest drain. The controller adds up heat dose at the coldest sensor, so an overcast day simply takes longer. It never exceeds the limit for the paint, sealant, adhesive or plastic in that zone. Outside spots that stay wet, such as the step, water rudder and anchor rope, get hot water from a hand lance and a photo.

The result is a signed record for each zone: start, coldest temperature, time, final humidity and photos. The next base can read it before the aircraft arrives and ask for a repeat. The dose table must be agreed with the biosecurity authority, since the published figures are for immersion in hot water, not warm damp air.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Target at the coldest sensor | 45 to 55 | C | 45 C for 15 minutes is reported for the 2015 hot-water study; air treatment is untested |
| Hold time | 15 to 120 | minutes | Lower end from immersion tests, longer for air |
| Mist water per zone | 0.2 to 2 | litres | Estimate |
| End humidity | below 40 to 50 | % | Estimate for a dry surface |
| Heat per aircraft | 5 to 30 | kWh | Estimate: about 1.3 kWh to warm 200 kg of aluminium by 25 C, plus large losses |

**Variations.**

- Hot-water flush of the bilge instead of warm air
- Saturated steam at low pressure
- Ozone, ultraviolet or fresh-to-salt water change combined with heat
- Heating blankets on the outside skin
- Permanent drain heaters only at trap points
- Risk-based cycle chosen from the last landing site
- Same cycle used to dry the hull for corrosion control

**Why it may be better.** Hours instead of days, with a record another island can check. The biological result is unproven and is the main thing to test.

**How to test it.** Digital: thermal model of one compartment to find the coldest point. Physical: a boxed hull bay with sensors, then trials by a biosecurity laboratory with local species.

**Closest earlier work found.**

- [Anderson and others 2015, hot water against invasive species](https://eprints.whiterose.ac.uk/id/eprint/85906/). Hot water caused 99% mortality across the tested species. It treated equipment by hand, not aircraft compartments.
- [US 12,110,090, heat treatment of ballast fluid](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12110090). Heats ballast liquid in boats and makes a history report. Ours has no ballast liquid; it treats drained spaces.
- [Idaho seaplane guidance](https://invasivespecies.idaho.gov/sea-planes). Clean, drain and dry by hand, with no measured proof.

## INV-M10: Fuelling in a line downwind: buoy, aircraft, then fuel raft

**Problem.** P10. Hydrogen or fuel leaks are most dangerous near people, engines and electrical parts, and a small island has no safe fuelling apron.

**How it works.**

A moored flying boat turns to face the wind by itself. We use that to keep leaks away without machinery. The bow is tied to a buoy. The fuel raft is tied to the stern by a line and streams behind it. Buoy, aircraft, hose and raft therefore lie in one line, in order of rising hazard, and the wind carries any leak from the hose, connector or raft away from the aircraft, its engines and its people. Everyone leaves before fuelling starts and waits upwind at the buoy.

The fuel connector and tank vent are at the downwind end of the aircraft: a boom tip or the wing trailing edge. The tow line is shorter than the hose, so the line takes the pull. A breakaway coupling closes both ends if the raft drifts off.

Two cheap readings guard the arrangement. A wind vane and the aircraft heading must agree within a set angle, because a current can hold the aircraft across the wind. Wind speed must be above a minimum, since a calm lets gas gather. If either fails for a set time, filling stops, the hose is purged and the operator is told to wait. A gas sensor at the stern and one at the nearest engine confirm that the wind is doing its job. The same layout suits kerosene, methanol and battery charging from a raft.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Raft distance behind the aircraft | 15 to 50 | m | Estimate. The real distance must come from a hazard study and local rules |
| Wind window | 2 to 12 | m/s | Estimate: below this gas lingers, above it mooring loads rise |
| Allowed heading error | 15 to 35 | degrees | Keeps the gas path off the hull at the distances above; to be simulated |
| Hose longer than line by | 10 to 30 | % | So that the hose never carries tow load |
| Time out of limits before stopping | 5 to 30 | s | Longer than a gust, shorter than a hose purge |

**Variations.**

- Aircraft on land on wheels with a nose tether and turntable
- Raft held off by a pole or floating boom
- Small thruster on the raft to correct for current
- Floating hose from shore that ends at a downwind buoy
- Tank vents on both boom tips with the downwind one selected
- Raft that makes hydrogen from solar power
- Upwind fan or water curtain for calm days

**Why it may be better.** Nature does the separation, so a small base needs fewer fixed structures. This does not replace a hazard study.

**How to test it.** Digital: free gas-dispersion model with a simple aircraft shape and shifting wind. Physical: moored model with a smoke source on the raft, then a dinghy and raft in a harbour.

**Closest earlier work found.**

- [US 2,771,617, mooring and refuelling buoy for boats and seaplanes (1950s)](https://patents.google.com/patent/US2771617A/en). Fuel comes up through the buoy, upwind of the aircraft. We put the fuel downwind.
- [US 11,859,595, wind turbine with several gas outlets](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11859595). Chooses an outlet on the sheltered side. We let the wind place the whole arrangement.
- [US 12,637,228, vent system for hydrogen aircraft](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12637228). Search text describes a vent above the aircraft's highest point, with no wind alignment.

## INV-M11: Leave-behind wave buoy that suggests a landing direction

**Problem.** P5. Waves at a remote landing site are unknown until the crew arrives, and swell from two directions is hard to judge from the air.

**How it works.**

Each aircraft carries two or three small printed buoys. At the end of a visit the crew leaves one moored beside the landing area and brings the oldest one home for service. The network of measured sites therefore grows as the aircraft works.

The buoy holds a motion sensor, position receiver, small solar panel and low-power radio. It works out wave height, period and direction for each wave system, not just one average, and repeats a short message. An approaching aircraft hears it from tens of kilometres away and can turn back before using fuel to descend.

The cockpit tablet combines this with wind and with a table of what the hull can accept: slope, height and closing speed for a given weight. For every direction in 10-degree steps, it estimates how fast the hull meets the water surface and shows the best two directions and the margin. Where swells cross, the best answer can be neither parallel to the main swell nor straight into wind. Old data is marked and then hidden. After landing, the measured bumps are compared with the forecast, and the hull table is updated only by an engineer. The pilot still inspects the water and decides.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Buoy size | 0.2 to 0.6 | m | One person can carry it; must follow waves of interest |
| Buoy mass | 2 to 10 | kg | Estimate |
| Sampling rate | 2 to 20 | Hz | Catches chop with a period of 1 s or more |
| Averaging time | 10 to 20 | minutes | Normal range for wave statistics |
| Radio range to an aircraft at 300 to 1,500 m | 20 to 100 | km | Estimate from line of sight; needs a radio test and licence check |
| Hide data older than | 20 to 60 | minutes | Estimate; choose per site |

**Variations.**

- Drop from the air before a first landing
- Two buoys that also measure current and local shelter
- Camera on shore or on the dock instead of a buoy
- Village boat or fish trap carrying the sensor
- Buoy that also relays voice, text or emergency messages
- Satellite link in place of radio
- Wave forecast corrected by the last buoy readings

**Why it may be better.** Cheaper than airborne radar and available before descent. The basic concept of sending wave height to a seaplane is already known.

**How to test it.** Digital: simulate crossing swells and compare the suggested direction with a full search. Physical: two home-built buoys beside a trusted wave gauge, then a radio range flight.

**Closest earlier work found.**

- [US 11,668,813, wave height from an airborne radar](https://patents.google.com/patent/US11668813B2/en). The aircraft measures waves with its own radar. Its text says surface instruments already send wave height to seaplanes.
- [OLB / ORB open LoRa buoy](https://arxiv.org/abs/2601.05615). An open drifting buoy with long-range radio. It has no aircraft or landing calculation.
- [US 3,110,178, disposable accelerometer wave buoy](https://patents.google.com/patent/US3110178). An early dropped wave buoy.

## INV-M12: Shared ownership where each landing pays for the wear it causes

**Problem.** P1 and P5. If owners share costs by flight hours, the careful user pays for the hard landings of others and nobody reports a heavy one.

**How it works.**

A village group, a clinic and a freight cooperative own one aircraft. The recorder logs vertical bumps, hull pressure at a few points, weight, speed, time afloat in salt water and time since rinsing. For each water contact, software turns pressure and acceleration into stress at a few critical places and adds the fatigue damage: cycles at each stress level divided by the cycles that level allows.

The repair fund has three parts. A fixed share covers time-based work. An hours share covers engines. A wear share is divided by each user's added damage and unrinsed salt hours. One bad landing is capped and insured across the group, so one mistake cannot ruin a pilot, and there is less reason to hide it. Reporting a hard landing before the software flags it removes its extra charge. Safety limits and inspections are the same for everyone and never depend on who paid.

All formulas and the monthly ledger are open to the owners. Any owner can run the program on the same data and get the same bill. When an aircraft or a removable part moves to another group, its damage record moves with it, which gives used parts a fair price. Damage numbers used for billing are kept apart from approved maintenance limits until the authority accepts the method.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Wear share of the repair fund | 15 to 50 | % | Policy choice; test on past logs |
| Critical places tracked | 3 to 20 | points | From the stress analysis |
| Logging rate during water contact | 200 to 2,000 | Hz | Water impacts are short; estimate |
| Cap for one event | 1 to 5 | % of yearly fund | Policy choice |
| Salt charge | per hour afloat until rinsed | hours | Links to the rinse log |

**Variations.**

- Points or work days in place of money
- Charge by sea state chosen, not by measured load
- Accelerometer only, with no hull pressure
- Rewards for gentle use instead of charges
- Smart contract or paper ledger
- Applied to a printer, dock, water maker or battery shared by the same group
- Battery ageing or hydrogen tank cycles used as the wear measure

**Why it may be better.** It rewards gentle handling and honest reports, and it creates the wear record that engineers need. Whether people accept it needs a trial.

**How to test it.** Digital: replay a year of invented flights and check that totals balance and gaming does not pay. Physical: log a shared boat for a season and show owners both bills.

**Closest earlier work found.**

- [US 7,212,982, shared fractional aircraft ownership](https://patentimages.storage.googleapis.com/cf/1f/e4/e0a5286c4ff90c/US7212982.pdf). Shares aircraft use by recorded allocation, not by measured hull wear.
- [US 8,152,246, brake condition monitoring](https://patents.google.com/patent/US8152246). Search text says it charges for use based on brake wear events. Ours covers hull water loads and salt, with brakes left out.
- [US 12,654,874, high-load landing detection](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12654874). Finds hard landings for maintenance guidance. It does not divide cost between owners.

## INV-M13: Sea-water bag at the bow that keeps the ramp dry during loading

**Problem.** P3 and P7. A heavy item on the ramp tips the stern down just when the ramp is open.

**How it works.**

An empty fabric bag, like a small fire-pond tank, lies in the forward end of the hold or in a bow locker. It weighs a few kilograms and folds away in flight. Before opening the ramp afloat, a bilge-type pump fills it with sea water through a hose over the side or a valve in the hull.

A water-level sensor on each side of the ramp sill measures the real gap to the water. The controller adds water when the gap shrinks and lets it out when the stern rises. It can act early: the loader selects the next item, the program works out how far the stern will sink when that item is on the ramp, and pumps first. A light turns green when the gap is large enough for that item.

As cargo moves forward it takes over from the water, and the bag drains by gravity into the sea or through a pump. Baffles or several small cells stop sloshing. The bag has a clear strip that shows its level, and a dry-contact sensor. The ramp cannot be locked for takeoff until the sensor shows that it is empty. If the pump fails, the crew stops loading and moves cargo by hand. Water taken at one island is emptied there, which avoids carrying species.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Bag capacity | 200 to 800 | litres | Matches 300 to 1,000 kg items; next rows |
| Water rise at the sill, 500 kg on the ramp | about 0.11 | m | Estimate from the concept hull sections with the balance point at the wing quarter chord |
| Same with 500 kg of water at the bow | about 0.03 | m | Estimate from the concept hull sections with the balance point at the wing quarter chord |
| Pump flow | 50 to 200 | litres per minute | Fills 500 litres in 2.5 to 10 minutes |
| Smallest gap at the sill | 0.15 to 0.40 | m | Estimate; must exceed local waves |
| Empty bag weight | 3 to 12 | kg | Estimate for coated fabric |

**Variations.**

- Permanent bow tank instead of a bag
- Bag hung outside at the bow, half lifted from the water
- Drinking-water cargo pumped forward and back
- People or movable cargo as ballast, guided by the same screen
- Winch on the bow mooring that pulls the nose down
- Side bags that also correct roll
- Manual version with a painted mark and a hand pump

**Why it may be better.** A few kilograms of fabric could avoid a deeper hull or higher sill. It adds a takeoff hazard if not emptied, so the interlock is essential.

**How to test it.** Digital: repeat the tilt calculation for every load position. Physical: floating model with a syringe-filled bag and weights rolled up the ramp.

**Closest earlier work found.**

- [US 11,340,633, adjustable ballast](https://patentimages.storage.googleapis.com/19/6b/fb/564618fa8b0f99/US11340633.pdf). Moves solid ballast between docks to correct balance in a rotorcraft. Ours uses sea water, only while floating, and controls ramp height.
- [US RE30,040, vessel with ballast compartments](https://patentimages.storage.googleapis.com/7b/49/5a/c28a9bc4fc1853/USRE30040.pdf). Ships adjust draft and tilt with ballast. We found no removable version for an aircraft being loaded.

## INV-M14: Stretcher module that leaves the aircraft as a covered raft

**Problem.** P3. A patient strapped to a stretcher cannot climb into a life raft after a water accident.

**How it works.**

The medical fit is a rigid floating tray, about as long as a stretcher and wide enough for one or two patients and an attendant. It rolls in through the ramp. Vertical pins drop through its frame into floor fittings, so nothing has to slide sideways to lock. Oxygen, monitor and suction hang on the tray itself, with one power plug that pulls apart freely.

The floor of the tray is sealed foam. Side walls contain more foam above the patient's level, so it floats upright and tends to right itself. A folded canopy covers it in use as a privacy and splash screen. Heavy items such as batteries and bottles sit lowest.

In a water accident the attendant pulls one handle. It lifts all floor pins together, but only after the ramp or exit is open and the pull is made twice. The tray slides out down the ramp on rollers and floats free, with patients still strapped in by harnesses that open with one hand. If the hold is flooding, buoyancy helps to lift it off its pins. A line keeps it near the aircraft and breaks if the aircraft sinks. In normal work the same tray floats a patient from a beach or small boat into the aircraft without a transfer from one bed to another.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Tray length | 2.0 to 2.4 | m | A stretcher is close to 2 m long |
| Tray width | 0.7 to 1.25 | m | One patient, or two side by side; passes a 1.3 m ramp |
| Foam volume | 0.35 to 1.0 | m3 | Floats 250 to 600 kg with about 40 to 60% spare; estimate |
| Pins | 4 to 8 | pins | Set by crash loads, which are not yet calculated |
| Release pull | 100 to 250 | N | Estimate: one-hand use, but not accidental |
| Empty mass | 35 to 90 | kg | Estimate |

**Variations.**

- Inflatable side tubes with foam as backup
- One-patient trays that clip together
- Tray for wheelchair users or incubators
- Release through a side door
- Tray that also serves as a clinic bed or boat stretcher
- Seat pallet with the same float for passengers
- Rollers, skids or an inflatable slide for launching

**Why it may be better.** The people least able to swim need the fewest actions. Crash strength, escape paths and approval are all still open.

**How to test it.** Digital: stability when level, tilted and swamped. Physical: a foam and plywood tray in a pool with a weighted dummy, never a person at first.

**Closest earlier work found.**

- [US 6,923,606, medical evacuation patient pallet](https://patents.google.com/patent/US6923606B2/en). A pallet for stretchers and seats, now expired. It does not float.
- [US 2,519,376, stretcher float](https://patents.google.com/patent/US2519376). Clip-on floats for one stretcher in the water.
- [US 4,183,110, casualty transfer system](https://patents.google.com/patent/US4183110). A rigid buoyant shell for one patient on land, sea or air. Ours carries a team and is the aircraft fitting.

## INV-M15: High wing and booms sized to hold the cabin dry when upside down

**Problem.** P3 and P4. In a Canadian study, 118 of 168 people killed in seaplane accidents that ended in water (70%) were found inside the aircraft.

**How it works.**

A low hull with a high wing and twin booms has a useful property if the wing and booms are watertight. Upside down, the wing and booms lie in the water like three hulls, and the cabin sits above them. The design rule is to divide the wing, booms and nacelles into sealed cells so that, inverted and with several cells flooded, the hold ceiling (now the floor) stays above the water.

Cells follow the spars and ribs. Those above the roof line matter most. Fuel tanks count only for the space not filled with fuel. Openings for controls and wires pass through sealed glands on the lower wing skin, which is the higher side after a capsize. The engine weight pulls the nose down, so boom and outer-wing cells are shared out until the inverted aircraft floats nearly level or slightly nose-low, leaving the rear exit clear.

The escape plan matches. The ramp and one hull hatch can be opened from inside by a person standing on the ceiling. Handles, lights and signs are placed for both positions. Cargo restraint is checked for hanging loads, and seats are arranged so people can lower themselves. Vents have float valves so the cells do not fill when inverted. A small bleed opening prevents pressure build-up with height.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Total volume in the wing | about 17 | m3 | Estimate from 15% thickness and a 0.68 shape factor |
| Total volume in both booms | about 7 | m3 | Estimate from the concept boom radii |
| Volume needed at 8,618 kg | 8.4 | m3 | Weight divided by 1,025 kg/m3 |
| Share of the wing that must be sealed | 25 to 100 | % | With 40% plus booms, the sketch gives 14 m3 |
| Hold ceiling above water when inverted | 0.35 to 0.45 | m | Estimate with the aircraft level, no waves, 40 to 100% of the wing sealed, and the ceiling taken as the lower wing skin |
| Cells per wing half | 4 to 12 | cells | So that two or more can flood; to be calculated |

**Variations.**

- Foam in selected cells instead of sealing
- Lightweight closed bags inside unsealed bays
- Buoyancy biased to one side so the aircraft rests on its side with doors above water
- Same rule for single-boom, parasol-wing or pusher layouts
- Inflatable backup in the nacelles
- Hull-bottom hatch in place of ramp exit
- Automatic lights and exit release when inverted

**Why it may be better.** It uses volume the aircraft already has, with nothing to inflate. Impact damage, waves and real sealing could spoil it, and none of that has been checked.

**How to test it.** Digital: inverted flotation with balance and flooded cells. Physical: a 1 m span weighted model capsized in a pool with chosen cells opened.

**Closest earlier work found.**

- [Transportation Safety Board of Canada study SA9401](https://bst-tsb.gc.ca/eng/rapports-reports/aviation/etudes-studies/sa9401/sa9401.html). Describes the problem. It does not propose this layout.
- [EASA research on high-mounted helicopter floats](https://www.easa.europa.eu/en/research-projects/helicopter-shore-operations-new-flotation-systems). Adds inflatable floats near a helicopter roof to keep an air pocket. We use sealed structure that an aircraft with a high wing already has.
- [EP 3,287,366 B1, capsizing avoidance system](https://patentimages.storage.googleapis.com/31/a1/fb/ab5c673e173ba9/EP3287366B1.pdf). Inflates extra floats when sensors expect a capsize. Ours has no inflation or sensing.

## Notice

These ideas were drafted by AI systems and no person has checked them yet. This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
