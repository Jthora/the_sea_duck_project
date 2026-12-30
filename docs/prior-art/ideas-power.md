# Shorter disclosures: power and energy

| | |
|---|---|
| Disclosure number and version | IDEAS-POWER, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by AI systems |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Flying boats and amphibious aircraft: power and energy |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

These 15 ideas are shorter than a full disclosure. Each gives the problem, how the idea works, sizes, variations and a test. Problem numbers such as P3 refer to the [problem list](../problems.md). Some ideas may later get a full disclosure of their own. Every number is an estimate unless a source is given.

## INV-E01: Folding electric helper propellers at the ends of the tail booms

**Problem.** P6, P9, P10. Adding a motor to a certified turboprop's gearbox means re-approving the engine. An aircraft that loses both engines also needs some push from a source that shares nothing with them.

**How it works.**

Two turboprops on the wing stay exactly as certified. Each tail boom ends in a small electric pusher propeller on its own motor, inverter and battery feed, with no shaft, bleed or wiring link to the engines. The blades fold back flat against a tapered tail cone, held by springs and opened by spin. They stay folded during the water run, when spray is heaviest. They open for five jobs: (1) push for the last one to two minutes of a landing without engines; (2) quiet push and steering by unequal speed when docking, with the turboprops off; (3) a small brake and charger in descent; (4) wind charging on a mooring, where a flying boat turns to face the wind by itself and holds the propellers square to it; (5) slow travel on the water after a forced landing. Each motor sits in a printed cone that bolts to the last boom frame with four to eight bolts, so it can be changed at a dock. Because mass at the boom end lowers the boom's natural frequency, the cone also carries the tail balance weight, and the motor and battery replace some of it. The battery stays near the wing to protect the balance point. A guard ring or tail bumper keeps blades clear of people, and a lock holds them folded when anyone is near.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Power of each motor | 20 to 120 | kW | Estimate. 2 x 100 kW gives about 2.4 kN at 61 m/s with 75% efficient propellers |
| Propeller diameter | 1.0 to 1.9 | m | Estimate, limited by tailplane and water clearance |
| Added mass of the pair, without battery | 45 to 110 | kg | Estimate from motors of 3 to 6 kW/kg plus propeller and mount |
| Balance shift | 1.5 to 4 | % of mean wing chord | Estimate: 70 kg at 9 m behind the balance point moves it about 0.07 m |
| Moored output of the pair at 7 m/s wind | 120 to 210 | W | Calculated at 20% overall efficiency, 1.4 to 1.8 m propellers |

**Variations.**

- Motors on the fin tips or at the tailplane middle instead of the boom ends
- Puller propellers on the front of the booms or on the float struts
- One helper only, on the centre line of the tailplane
- Shrouded fans or fixed-pitch blades that feather instead of folding
- Water propeller on the same motor through a clutch, or a separate lower leg
- Two or more motors in line on each boom for redundancy
- Boom end pods clamped on for one mission and removed afterwards

**Why it may be better.** The certified engines are left alone, which should shorten approval. One light unit earns its weight in five situations, and it is independent of engine, gearbox and fuel. All benefits are estimates.

**How to test it.** Digital: beam model of the boom with 20 to 60 kg at its end, looking for the lowest flutter speed. Physical: fold and open a printed one-third-scale cone on a car-top stand at 60 to 100 km/h.

**Closest earlier work found.**

- [Compound helicopter with tail booms (EP2690010B1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP2690010NWB1/document.html). Two pushers on tail booms, but its claim 1 needs a main rotor and shafts from the main power plant. Ours are electric, fold for water work and share nothing with the engines
- [Asymmetry-proof multi-engine aircraft (US20170253342A1)](https://patents.google.com/patent/US20170253342A1/en). An auxiliary propulsor on one side is driven from the engine on the other side. Ours is fed only by its own battery
- [Propeller charged by wind while parked (CN104196685A)](https://patents.google.com/patent/CN104196685A/en). Charges from wind with the lifting propeller. Ours does it with boom-end propellers on a moored flying boat

## INV-E02: Restart-gate planner for cruising a twin flying boat on one engine

**Problem.** P9. Resting one engine could save about 11 to 15% of trip fuel (project estimate), but only if losing the working engine is always survivable.

**How it works.**

Software divides the route into points about 1 km apart. At each point it assumes the working engine has just failed and asks three questions. Can the resting engine be started, with two failed tries allowed, before the aircraft sinks to a floor height? If it never starts, can the aircraft glide, with its emergency battery, to water whose forecast wave height is within the hull's proven limit? If only one engine runs from here on, is there fuel to finish or return? The resting engine is allowed to rest only where all three answers are yes. Everywhere else both engines run. The floor height is: water-landing decision height + sink rate x (recognition time + two start attempts) + margin. The planner draws the route as green (rest allowed) and grey (both on), and works out the fuel saved, so a crew can see what a small detour toward sheltered water is worth. It rests the left and right engines on alternate legs and records hours, starts and temperatures, so that wear stays even. Every planned wake-up is timed and stored. There is one start procedure, the maker's normal one. If start time drifts beyond a limit, the floor height rises for the next flight or resting is forbidden. Before the point of no return the resting engine is always started once. Inputs are the aircraft manual's glide and start data, the wave and wind forecast, and measured oil temperature of the resting engine. The planner only advises. The crew keeps the switches.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Floor height above water | 900 to 2,500 | m | Calculated: 5 m/s sink x 100 to 200 s, plus decision height and 50 to 100% margin |
| Start attempts assumed to fail | 1 to 3 | count | Design choice |
| Time for one start to useful power | 30 to 90 | s | Estimate; must come from the engine maker |
| Wave height limit used for the landing test | 0.3 to 1.2 | m significant | Estimate; replace with model-basin results |
| Allowed drift in start time | 10 to 30 | % of baseline | Estimate |

**Variations.**

- Resting one or two engines of three or four
- Engine fully off but turned slowly by an electric motor, with electrically warmed oil and a closed intake door
- Runs on the ground before flight, in the cockpit in real time, or on a tablet
- Forecast replaced by satellite, buoy or on-board radar wave data
- Land strips and lakes used as well as sea areas
- Learned start-time model, simple look-up table or fixed limit
- Used for uncrewed aircraft, where the software also moves the switches

**Why it may be better.** It turns 'is it safe to rest an engine?' into a map with a reason at each point. A flying boat has more places to land than a landplane, and this uses them. Saving of 11 to 15% is a project estimate and may be 5 to 8% with newer engines.

**How to test it.** Digital: run 1,000 wave-history days on one island route and count how often resting is allowed. Physical: replay recorded flights of a twin in a simulator with pilots.

**Closest earlier work found.**

- [Operating engines in an asymmetric regime (EP3693583B1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP3693583NWB1/document.html). A pilot request and availability messages, with the second engine still burning fuel. Ours is a route planner by sea state, with the second engine fully stopped
- [Fuel efficient fixed wing aircraft (US7549604)](https://patents.google.com/patent/US7549604B1/en). Two unlike engines on the centre line, one resting. Ours is a normal twin with equal engines
- [PW220A single-engine cruise, news report](https://avi-go.com/news/articles/0792958cb1dba5d02aa44e0d92eb7534). Helicopter engine feature. No route or water planning

## INV-E03: Sharing the yaw load unequally between two boom rudders in one-engine cruise

**Problem.** P4, P9. Cruising on one engine turns the aircraft. Holding it straight costs drag and eats into the fuel saving.

**How it works.**

On a twin-boom aircraft each fin stands directly behind one engine. In one-engine cruise the fin behind the working propeller sits in fast air and the other in calm air. Moving both rudders by the same angle is then wasteful. Drive them separately. A small controller, or a fixed mechanical mixer, holds zero sideslip and shares the needed side force so that total drag is lowest. For fins with equal shape the drag from lift is lowest when each fin's side force is in proportion to its local air pressure times its area, corrected for the drag of its rudder hinge gap. In practice the blown fin does more, by 1.1 to 1.6 times. The aircraft flies with a small bank toward the working engine, so that weight cancels the side force left over. Fuel is burned first from the resting side, moving the balance point toward the working engine and trimming a further 3 to 6% of the turning moment. The controller learns the best split in smooth air: it moves one rudder by half a degree, lets the other correct, waits 30 to 60 seconds and keeps the change if airspeed rises at fixed power. Settings are stored by speed, weight and engine side. If either drive fails, a centring spring and a mechanical link return both rudders to equal motion. A cheaper version has no controller: each rudder has its own trim tab, and the manual gives two numbers per speed.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Turning moment to cancel in slow cruise | 20 to 30 | kN m | Calculated: 7.9 kN drag x 3.5 m, less helper thrust |
| Side force on the two fins together | 2.2 to 3.4 | kN | Calculated with a 9 m arm |
| Bank angle | 1 to 4 | degrees | Calculated: 3.1 kN on 84.5 kN weight gives about 2.1 degrees |
| Load ratio, blown fin to calm fin | 1.1 to 1.6 | ratio | Estimate from propeller wash 5 to 25% faster than free air |
| Drag saved against equal rudders | 0.2 to 0.8 | % of total drag | Estimate; fin drag from lift is only about 1.5% of the total |

**Variations.**

- Mechanical mixer, trim tabs, electric servos or fly-by-wire
- Whole fin turned a few degrees instead of the rudder
- Fins set at different fixed angles
- Three fins, or an inverted V tail between the booms
- Fuel, cargo or water ballast used for the sideways balance
- Split found by airspeed, fuel flow, sideslip vane or a stored table
- Also used with both engines running but unequal, or with one electric helper

**Why it may be better.** Almost free: separate trim tabs weigh a few kilograms. It protects the one-engine fuel saving and lowers the load on each rudder hinge. The gain is small and is an estimate.

**How to test it.** Digital: panel-method model of wing, booms and fins with one propeller wash, sweeping the split. Physical: a 2 to 3 m radio-controlled twin-boom model with separate rudder servos, measuring battery power in one-motor cruise.

**Closest earlier work found.**

- [Aircraft propulsion system and method (US20030168552A1)](https://patents.google.com/patent/US20030168552A1/en). Notes that twin rudders see different propeller wash. No sharing rule by wash speed found in the excerpt
- [FAA leaflet on flying light twins after engine failure](https://www.faasafety.gov/files/notices/2015/Nov/FAA_P-8740-66.pdf). Bank of 2 to 3 degrees for zero sideslip. Uses one rudder and applies to emergencies
- [Aircraft with active centre of gravity control (US6913228B2)](https://patents.google.com/patent/US6913228B2/en). Moves fuel to cut trim drag. No unequal rudders

## INV-E04: Solar-charged landing battery with energy divided into locked blocks

**Problem.** P10. A flying boat that loses both engines can glide to water, but has one try at a flare and cannot choose its wave.

**How it works.**

A high-power battery of 3 to 8 kWh is charged only by about 8 m² of solar skin and a small shore lead. No engine generator can draw on it, and it cannot start engines or feed normal loads. It drives one electric propeller or two helpers. Its controller divides the energy into blocks that later phases cannot lend to earlier ones: reach (choose a landing place), align (turn parallel to the main swell and into the wind), flare, and go-over (hold level for a few seconds to pass one bad wave). The flare block is released only below a set height above water from a radar or laser altimeter. Until then the pilot flies a normal glide at best speed, because energy spent late, near the water, buys a softer touchdown, while the same energy spent high only buys a little distance. Below about 60 to 120 m the controller ramps power up over 3 to 8 s so that sink rate falls along a set curve. The remaining sink is removed in the flare. If one block is unused it passes forward, never backward. The display shows two numbers only: metres of extra reach and seconds of landing power. A daily self-test draws 50 to 100% of rated power for 2 to 5 s through the motor with the propeller locked or lightly turning, and measures voltage sag. If the pack cannot deliver, a red flag shows before flight. After touchdown the unused energy goes to pumps, radio and lights (see INV-E05).

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Usable energy | 3 to 8 | kWh | Calculated: 200 kW for 90 s is 5 kWh |
| Power | 80 to 300 | kW | Calculated: 200 kW cuts sink by about 1.5 m/s at 8,618 kg with 65% overall efficiency |
| Extra reach if all energy is spent on distance | 0.7 to 1.8 | km | Calculated at lift-to-drag 10 |
| Pack mass | 50 to 120 | kg | Estimate for high-power cells at 60 to 100 Wh/kg installed |
| Solar charge from 8 m² while parked | 1.8 to 5.4 | kWh per day | Project solar report: winter St. Louis to Galapagos |
| Share kept for flare and go-over | 40 to 70 | % | Estimate |

**Variations.**

- Blocks held in physically separate packs, or as software limits in one pack
- Charged by a wind turbine on a mooring, a fuel cell or a hand-cranked shore charger
- Supercapacitors for the flare block and lithium for the rest
- Motor on the turboprop gearbox, on boom ends, on the fin or in a pop-up pylon
- Flare height from radar, laser, camera or pressure altitude
- Used on landplanes, floatplanes, gliders and uncrewed aircraft
- Pack that is single-use and sealed, such as a thermal or water-activated battery

**Why it may be better.** One ordinary sunny day refills it. It answers the owner's question: solar cannot fly the aircraft home, but it can bank enough for a gentler landing. The softer touchdown and choice of wave are estimates and no safety claim is made.

**How to test it.** Digital: simulate 1,000 engine-out water landings with random swell, with and without the block rule. Physical: a 25 kg model seaplane that lands with its main motor off and a timed energy allowance.

**Closest earlier work found.**

- [Battery management for an electric vehicle (WO2025122995A2)](https://patents.google.com/patent/WO2025122995A2/en). Sets an emergency threshold from descent, slowing and flare energy in the main battery. Ours is a separate pack for a fuel aircraft, with blocks for sea waves
- [Electrically powered aerial vehicles (US20140097290A1)](https://patents.google.com/patent/US20140097290A1/en). Uses a one-time reserve inside the propulsion battery
- [Supplementary power supply for vehicles, in particular aircraft (US20130002015A1)](https://patents.google.com/patent/US20130002015A1/en). Solar skin for emergency electrics, not for push in a landing
- [Ditching guidance in the Aeronautical Information Manual](https://www.angleofattack.com/aim/chapter-6/6-3-3/). Says power is very valuable in a water landing. No device

## INV-E05: Stay-afloat mode: pumps first, then a planned drift home

**Problem.** P3, P10. After a forced water landing people may wait for days. An aircraft has power, fins and a hull, but no plan for using them as a boat.

**How it works.**

When the hull is wet and engines are off, one switch changes the electrical system from aircraft to boat. Loads are ranked: bilge pumps, position radio, anchor light, drinking-water maker, phone charging, movement. The controller measures how fast each compartment fills from float switches and pump running time, and forecasts pumping energy for the next 72 hours. Solar income is forecast from the last day's yield. Only the surplus may be used to move. A drift planner then compares four ways of spending a day: hold with a sea anchor; drift with wind and current; sail, using locked fins and rudders, feathered propeller blades turned flat or edge-on, and drop-in keel boards that slide into slots in the hull sides or float struts; or creep with an electric helper. It picks the one that brings the aircraft nearest to a safe shore, ship lane or rescue point, never using the pump and radio reserve. Keel boards are printed or are cabin floor panels with a second use. The crew card gives one heading and one action every three hours, so it works with a paper compass if the screen dies. The planner also says when moving is wrong: if rescuers have a position and arrive sooner than a set time, stay put. Speed matters because drag power rises with the cube of speed: going at 1 m/s instead of 2 m/s covers about four times more distance per kWh in calm water.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Creep speed | 0.6 to 1.5 | m/s | Calculated: about 420 W electric at 1 m/s and 1,420 W at 1.5 m/s in calm water at 35% efficiency |
| Distance per day on 5.4 kWh of solar, calm water | 9 to 20 | nautical miles | Calculated before pump use and wind; expect about half |
| Pump and radio reserve | 24 to 96 | hours | Design choice |
| Keel board area, total | 1.0 to 4.0 | m² | Estimate. The PN-9 used about 20 sq ft (1.9 m²) |
| Course change off the wind when sailing | 5 to 30 | degrees | PN-9 made about 5 degrees without boards and 15 with them |

**Variations.**

- Sail from cargo tarpaulin, parachute or ramp cover
- Boards in the wheel wells, on wing floats or hung over the side
- Helper on a boom end, water thruster on a pole, or paddle drive from the cargo winch
- Planner on a tablet, a printed table or the autopilot
- Fuel cell, small generator or wind on a windmilling propeller as the source
- Shore side control over a satellite message
- Used by floatplanes, wing-in-ground craft and drone seaplanes

**Why it may be better.** It costs mostly software, slots and a card. It reuses floor panels, fins and the landing battery. The 1925 voyage shows that a flying boat can really be sailed.

**How to test it.** Digital: drift simulation from 50 random ocean points with real wind and current history. Physical: tow and sail a 2 m hull model with and without boards on a lake.

**Closest earlier work found.**

- [Hawaii aviation history: the PN-9 flight of 1925](https://aviation.hawaii.gov/?p=952). A Navy crew sailed a flying boat about 450 miles at about two knots with fabric sails and floor-board keels. Improvised, no energy plan
- [Unmanned ocean vehicle (US7789723B2)](https://patents.google.com/patent/US7789723B2/en). Solar and wind drone boat. Not an aircraft with leaks and people aboard
- [Methods for aircraft emergency power management (US8829707B2)](https://patents.google.com/patent/US8829707B2/en). Sheds loads in flight. Does not cover the time afloat

## INV-E06: Solar skin used at night as an inspection lamp and heater

**Problem.** P5, P8. Glued solar panels hide the skin beneath them, where salt water, cracks and loose glue could go unseen.

**How it works.**

Solar cells glow faintly in near infrared and warm up when current is pushed through them forward in the dark. Use this on a parked aircraft to inspect both the panel and the structure under it. A switch box takes each string off its charger and connects it to a current-limited supply from the battery or shore. Step 1, glow: at 10 to 100% of the string's rated current, a camera with its infrared-blocking filter removed photographs the panels at night. Dark cells or lines show cracks and broken contacts. Step 2, heat: at 50 to 200% of rated current for 10 to 180 s the skin becomes an even heater. A thermal camera, or small sensors buried in the glue line, records warming and cooling. Sound structure draws heat away quickly. Loose glue leaves a warm patch, and trapped water, which stores much heat, warms and cools slowly. Step 3, compare: subtract the picture of the matching panel on the other wing taken minutes apart, then the same panel's picture from earlier months. The mirror comparison removes most effects of wind, paint and frames. Step 4, electrical: measure voltage at two currents to find rising resistance from salt in connectors. Results are stored by tile number. A suspect tile is lifted, using a warm-release or soft silicone glue. A temperature limit, set below the glue and resin limit, stops the test. The same circuit can clear dew, frost or light snow before departure.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Heat in the panel | 100 to 600 | W/m² | Snow-melting patents quote 100 to 500 W/m² |
| Pulse time | 10 to 180 | s | Estimate for 1 to 4 mm skins |
| Skin temperature rise | 3 to 18 | °C | Calculated for 2 mm aluminium in 5 minutes at 100 to 500 W/m², ignoring losses |
| Glow wavelength for silicon | 950 to 1,200 | nm | General property of silicon cells |
| Energy to test 8 m² | 0.05 to 0.3 | kWh | Calculated for 300 W/m² and 1 to 5 minutes per tile |
| Smallest loose patch aimed for | 15 to 50 | mm | Target, not shown |

**Variations.**

- Heating by single pulse, repeated on-off cycle with lock-in processing, or slow ramp
- Camera on a tripod, pole, drone, wing-walking robot or dock crane
- Sensors in the glue line: thermistors, optical fibre or printed wires
- Silicon, thin-film, gallium arsenide or tandem cells
- Reverse bias on bypass-protected strings in place of forward current
- Used on boats, trucks, wind blades, roofs or solar drones
- Test run automatically each night from a dock charger
- Grid of dummy resistive tiles where no cells are fitted

**Why it may be better.** The panels stop being a blind spot and become the test equipment. It needs a switch box and a camera costing perhaps a few hundred dollars (estimate), with no lamps or scaffolds.

**How to test it.** Digital: one-dimensional heat model of skin, glue and cell with a gap or water layer. Physical: glue one flexible panel to a 1 m plate with three deliberate gaps and a water pocket, then film it with a low-cost thermal camera.

**Closest earlier work found.**

- [TNO paper on finding defects in thin-film modules](https://publications.tno.nl/publication/34631325/GZo086/m11027.pdf). Feeds current into a panel in the dark and sees the panel's own back foil coming loose. Not used to judge the structure a panel is glued to
- [De-icing device for solar panel (US10826427B2)](https://patents.google.com/patent/US10826427B2/en). Feeds current back to melt snow. No inspection
- [Infrared testing of glued joints on a small aircraft wing](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7865574/). Uses outside lamps on bare structure
- [Photon imaging of defects in solar devices (US8301409)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8301409). Looks at the cell only
- [Airfoil body with solar cells as elements (US11485473)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11485473). A wing with solar cells and sensors. Inspection by glow or heat not seen in the excerpt

## INV-E07: Clip-in hull cooling panel with a boil-off tank and water-contact sensing

**Problem.** P9, P10. A fuel cell or motor drive makes most heat at takeoff, when an air radiator works worst.

**How it works.**

Heat goes in turn to three places. On the water it goes through a flat double-skin panel in the hull bottom just ahead of the step, where the hull stays in firm contact longest. In the climb it boils a small store of fresh water. In cruise it goes to a small air radiator sized for cruise only. The panel is a separate printed or roll-bonded aluminium cartridge, 0.3 to 0.8 m² each, held in a shallow pocket by clamps from inside, with a flush sealed edge. The hull skin behind the pocket is watertight by itself, so a torn panel does not open the hull. Each cartridge has its own closed fresh-water-glycol loop with dry-break fittings, a flow meter and a shut-off, so one leak loses one loop. Channels run fore and aft and are 3 to 8 mm deep. The outer face is 2 to 4 mm thick, for impact and wear. Four or more temperature sensors just under the outer face show whether each cartridge is touching water: the face temperature drops sharply when wet. The controller does not trust speed or a hull switch. It sends flow to wet cartridges, and as they dry it moves the heat to the boiler within 1 to 3 s, using the coolant itself as a buffer. The boiler holds enough for the full takeoff and one more climb with no help from the panel, so the panel saves water but is never required. In cruise, condensed exhaust water refills the tank. On a beach or trailer the sensors see dry panels and limit power. The cartridge comes off for descaling in vinegar or citric acid.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Total panel area | 2 to 8 | m² | Project estimate 3 to 5 m² for 1,050 kW at 200 to 325 kW/m²; doubled for doubt about contact |
| Stored fresh water | 40 to 120 | kg | Project estimate: 40 to 55 kg for one climb |
| Outer skin | 2 to 4 | mm | Estimate for aluminium or cupronickel |
| Channel depth | 3 to 8 | mm | Estimate, for low pressure loss and easy flushing |
| Change-over time | 1 to 3 | s | Estimate from 30 to 80 kg of coolant as a buffer |

**Variations.**

- Panels on the hull sides, in the keel, on wing floats or on a retractable fin
- Copper-nickel, titanium, coated aluminium or metal-lined composite
- Sensing by temperature, conductivity, pressure or sound
- Wax or salt heat store in place of the boiler
- Spray of stored water on the air radiator as well as boiling
- Used for a parked generator that powers a village at a mooring
- Heat pump or low-pressure boiler for cool fuel cells
- Cartridge used by electric boats and hovercraft

**Why it may be better.** The air radiator can be sized for cruise, where a project report estimates cooling cost falling from about 11% to 4% of output. A damaged part is swapped from inside at a dock.

**How to test it.** Digital: heat balance with contact area falling through the takeoff run. Physical: a 0.25 m² heated cartridge under a towed hull or fast boat, logging kW/m² against speed. Drop it if the average is under 100 kW/m².

**Closest earlier work found.**

- [Supermarine S.6B](https://en.wikipedia.org/wiki/Supermarine_S.6B). Used its floats as radiators in 1931. Fixed skin radiators, no boil-off stage or contact sensing
- [Electric water crafts (US20060009092A1)](https://patents.google.com/patent/US20060009092A1/en). Fuel cell heat into a boat's hull and the water. No climb phase out of the water
- [Fuel cell water used to cool radiators (US11909078B2)](https://patents.google.com/patent/US11909078B2/en). Sprays product water on an air radiator. No hull panel
- [Evaporation-cooled fuel cell system (EP2225789B1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP2225789NWB1/document.html). Boils coolant inside the fuel cell under pressure control. Ours boils stored water in a separate vessel and uses a hull panel first
- [Amphibious vehicle (EP3209510A1)](https://patents.google.com/patent/EP3209510A1/en). A road and water vehicle whose radiators are water-cooled afloat and air-cooled on land. No boil-off stage; contact not measured in the excerpt

## INV-E08: Over-wing fuel pods that double as last-resort flotation

**Problem.** P3, P10. Hydrogen pods above a high wing are bulky, and people ask what happens to them in a water crash. A flooded hull also needs its roof exits above water.

**How it works.**

Large, light tanks above a high wing are also floats in the right place. If the hull floods, the aircraft settles until the wing and pods meet the water, with the hull hanging below and the cabin roof near the surface. Because the lift is above the weight, it hangs upright. Design for this on purpose. Place two or more pods side by side over the wing between the booms, with their middle within about 0.5 m of the empty aircraft's balance point, so that it floats level. Size sealed volume (vacuum jacket, fairing foam and wing compartments) to hold up the flooded aircraft with one pod lost. Make the pod mounts carry two load cases: crash loads that push the pod forward and down, and flotation loads that pull it up, up to the full buoyancy of the pod, plus wave loads. Put at least two roof exits beside the wing centre, higher than the computed flooded waterline, with a walkway and grab rail along the pods. The jacket's relief ports face up and have flaps so that water does not enter when a pod is awash. Fuel lines run down one front corner with breakaway self-closing valves, away from the exits. Place the pods clear of the propellers: draw a cone from each propeller disc, 5 to 15 degrees forward and back, and keep pressure vessels out of it. Kerosene versions carry the same volume as empty fairings, cargo pods or dry foam. The method is a script: list all volumes that stay dry, all weights and densities, then solve for the floating position with each compartment and pod flooded in turn.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Sealed buoyant volume in and above the wing | 4 to 12 | m³ | Estimate: 8,618 kg less the buoyancy of its own materials and one dry compartment |
| Uplift on each pod mount | 1.0 to 1.5 | times pod displacement | Estimate; wave factor to be tested |
| Roof exit sill above flooded waterline | 0.15 to 0.6 | m | Design target |
| Pod centre from balance point, fore and aft | 0 to 0.5 | m | Estimate for a pitch under about 10 degrees |
| Blade keep-out angle each side of the disc | 5 to 15 | degrees | Common rotor-burst practice is around 5 degrees; wider is an estimate for bent blades |

**Variations.**

- Two, three or four pods; round, oval or flat
- Foam-filled fairings with no fuel at all
- Inflatable bags inside the fairings, filled only after ditching
- Pods over the booms, or a single pod on the centre line
- Compressed hydrogen, liquid hydrogen, methane, methanol or batteries
- Pods that detach on a line and serve as life rafts
- Low-wing aircraft with the volume in the roof
- Water sensors that seal the relief flaps and light the exits

**Why it may be better.** The bulk that hydrogen brings starts to earn something. Mount loads, exits and flotation are designed together, which avoids rework. Nothing here shows that it is safe. Liquid hydrogen touching water is a serious hazard and needs specialists.

**How to test it.** Digital: floating-position script with every compartment and pod flooded in turn. Physical: a one-tenth-scale printed model with drain holes and foam pods, flooded in a pool and rocked by waves.

**Closest earlier work found.**

- [Auxiliary fuel tanks for aircraft (US4860972A)](https://patents.google.com/patent/US4860972A/en). Says auxiliary tanks add flotation. Tank position and roof exits not shown in the excerpt
- [Airplane (US2010817A), 1930s](https://patents.google.com/patent/US2010817A/en). Floatable material in the wing and drop tanks. Not above-wing pods
- [LH2 fuel cell aircraft with distributed systems (US20250058889A1)](https://patents.google.com/patent/US20250058889A1/en). Tanks along the fuselage sides above the wing. No flotation role in the excerpt
- [Aircraft with suspended hydrogen tank (EP4349716A1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP4349716NWA1/document.html). How a cold tank is hung. No flotation loads or exits in its claims
- [Hydrogen tank for H2 injection (EP2450278B1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP2450278NWB1/document.html). External releasable tank, dropped in flight

## INV-E09: Kerosene pilot flame that proves the reserve fuel on every flight

**Problem.** P10. A hydrogen trip with a kerosene reserve is only safe if the kerosene side works after hours of standing still.

**How it works.**

Each engine burns hydrogen in cruise but keeps a small kerosene pilot flame burning all the time, through the same pumps, filters, valves and nozzles that would carry the reserve fuel. The pilot is 3 to 12% of fuel energy. It does three jobs: it steadies the hydrogen flame, keeps kerosene moving so it does not bake in hot nozzles, and proves the reserve system second by second. Flow meters, pump current and nozzle pressure are compared with a stored curve, so a clogging filter or tired pump shows as a slow drift. Because a small flow does not prove a large one, the controller also runs a step test. In steady cruise, on one engine at a time, it raises kerosene to 60 to 100% for 10 to 40 s while cutting hydrogen to hold the same power, then goes back. The time, pressure and temperature are stored. The test is done after the climb and again before the point of no return. The two engines are never tested within several minutes of each other. If an engine fails its test, the aircraft turns back while hydrogen for the return remains, or that engine changes to kerosene at once and stays there. The dispatch rule is simple: hydrogen counts for the trip only, and kerosene counts for reserve only on engines that have passed. If hydrogen stops suddenly, the pilot flame is already lit and the controller opens the kerosene valve on a set ramp, so there is no relight. The test can also be done with one engine resting: the waking engine starts on kerosene, which proves it.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Pilot share of fuel energy | 3 to 12 | % | Estimate from two-fuel industrial practice |
| Step test level | 60 to 100 | % kerosene | Design choice |
| Step test length | 10 to 40 | s | Estimate, long enough for steady temperature |
| Kerosene used per test | 0.4 to 1.5 | kg per engine | Estimate at 130 to 150 kg/h per engine |
| Time between tests on the two engines | 3 to 15 | min | Design choice |

**Variations.**

- Methanol, methane or ammonia for the trip fuel
- Synthetic or plant kerosene for the pilot, to cut carbon
- Pilot in one of several nozzles, turning round the ring in sequence
- No constant pilot, only regular step tests
- Piston engine or generator in place of the turboprop
- One engine on hydrogen and the other on kerosene, swapped halfway
- Test triggered by position, time, filter pressure or weather ahead
- Learned model of normal flow instead of a fixed curve

**Why it may be better.** The reserve is shown to work before it is needed, on the same flight. No extra hardware is needed beyond sensors that a two-fuel engine has already. It still emits some carbon dioxide: about the pilot share.

**How to test it.** Digital: fault simulation of pump, filter and valve failures with and without the tests. Physical: a small two-fuel burner at a qualified laboratory, switching while flame temperature is logged.

**Closest earlier work found.**

- [Propulsion system (US20230340915A1)](https://patents.google.com/patent/US20230340915A1/en). Hydrogen pilot inside a two-fuel main burner. Ours is the reverse: a kerosene pilot always lit
- [Smart liquid fuel system with self-diagnostics (EP3296825A1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP3296825NWA1/document.html). Predicts whether a ground turbine's liquid fuel will work, from a model of its flow divider. No in-flight proof before a point of no return
- [Hydrogen optimized aircraft (EP4261137A1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP4261137NWA1/document.html). Two-fuel transport with kerosene for at least the reserve. No pilot flame or proof test in its claims

## INV-E10: Rain-to-rinse: the parked aircraft washes salt out of its own engines

**Problem.** P6. Engine makers advise rinsing in salty air, but remote docks often have no clean water.

**How it works.**

The wing of a parked flying boat is a clean raised roof. Low removable lips along the rear of the wing lead rain to two inlets with leaf screens. A first-flush chamber throws away the first 0.3 to 1.5 mm of rain, which carries the salt off the wing. A conductivity sensor then decides: water above the limit goes overboard, water below it goes to a soft tank of 30 to 80 litres in the hull. When the engines have cooled, a small pump run by the solar skin pushes the water through a particle filter and a resin cartridge, checks conductivity again, and stores it in a clean tank. At the end of the day the crew connects each engine's wash ring with a quick coupling and presses one button. The controller asks for the crew's consent before the starter turns the engine, sprays the set amount, waits for draining, rinses the turbine after the compressor, and dries by motoring again. It logs time, litres and conductivity of the drain water, which should fall as salt leaves: the wash can stop when the drain water is clean, not after a fixed volume. The same water rinses propellers, float fittings, hinges and solar panels. In dry weather the tank is filled from fuel cell water, a water maker, dew or a shore tap. The wash follows the engine maker's manual. The system only supplies and records the water. Resin cartridges and lips are cheap, and the lips can be printed in short clip-on lengths.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Rain caught from the wing | 37 to 49 | litres per mm of rain | Calculated from 61 m² of wing at 60 to 80% collection |
| First flush thrown away | 0.3 to 1.5 | mm | Estimate from roof-water practice |
| Conductivity limit after the resin | 1 to 20 | microsiemens/cm | Estimate; the engine manual decides |
| Water per engine per rinse | 4 to 20 | litres | Estimate from 7.6 to 11.3 litres a minute in a manual excerpt |
| Tank | 30 to 80 | litres | Estimate for two to four rinses |

**Variations.**

- Gutter formed by the lowered flap instead of clip-on lips
- Rain caught on the hull roof, dock canopy or engine cover
- Reverse osmosis, distillation by waste heat or simple resin
- Wash stopped by drain conductivity, colour, time or volume
- Fixed wash ring, clip-on ring or a printed inlet plug with nozzles
- Pump run by hand, shore power or compressed air
- Used on floatplanes, coastal helicopters, drones and boats
- Fully automatic wash of an electric motor's cooling passages

**Why it may be better.** Clean water comes free where it is hardest to buy: 5 mm of rain gives about 180 litres. The conductivity check shows that the salt has gone, which a fixed wash does not.

**How to test it.** Digital: 20 years of rain records at three island docks, counting days with water. Physical: a 1 m² tilted metal panel sprayed with sea water, then rain, logging conductivity with a low-cost sensor.

**Closest earlier work found.**

- [Four practices for preventing salt-air corrosion, Pratt & Whitney](https://www.rtx.com/prattwhitney/blogs/airtime/2019/04/24/4-maintenance-best-practices-for-preventing-salt-air-corrosion). The rinse itself, with demineralized or drinking-quality water from the ground
- [Method and washing system for turbines (US8663398B2)](https://patents.google.com/patent/US8663398B2/en). Takes water from air for a ground turbine and purifies it
- [Turbine engine cleaning systems (CA2959763A1)](https://patents.google.com/patent/CA2959763A1/en). Can use an aircraft's on-board drinking water. Rain not mentioned in the excerpt
- [Rainwater collection for a vessel (US12338143)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12338143). Collects rain on a ship's deck. No aircraft or engine rinse

## INV-E11: Roll-off energy pallet that charges in flight and stays at the clinic

**Problem.** P10. A clinic after a storm needs power for days, but the aircraft must leave with enough energy for its own flight.

**How it works.**

Freight on the outbound flight includes a battery pallet that acts as cargo, not as part of the aircraft. It is loaded partly charged, at 20 to 40%, because a less full battery burns less fiercely. In cruise, spare generator capacity tops it up through one tie-down point that joins power, data, coolant air and a vent hose to outside. The pallet needs approval as aircraft equipment, because ordinary battery freight may not be charged on board. Charging is allowed only while cell temperatures, vent pressure and generator load are normal, and it stops first if anything else needs power. The pallet arrives full. The crew rolls it down the ramp, and it becomes the clinic's power station with ordinary sockets, a solar input and a small screen. An older, empty pallet goes back on board. The rule for sharing is a flight lock. Before any energy leaves the aircraft or pallet network, the software subtracts what the next flight needs: engine starts, avionics, landing battery and a weather margin. Only the rest can be exported. The lock is a separate relay that a clinic user cannot override. Loads ashore are ranked in four steps: vaccine fridge and oxygen; lights and radio; water pumping; phones and comfort. Steps drop off one at a time as energy falls, with a warning a set number of hours before each. The pallet tells the aircraft operator, by a short satellite or radio message, how many hours of power remain. That sets when the next pallet must fly. The message format and the lock rule are open so that other makers' pallets can join.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Pallet energy | 10 to 60 | kWh | Estimate at 120 to 160 Wh/kg for a protected pack |
| Pallet mass | 90 to 450 | kg | Estimate; fits within 1,000 kg of cargo |
| In-flight charging power | 5 to 30 | kW | Estimate of spare capacity on two starter-generators |
| Charge at loading | 20 to 40 | % | Estimate; check current cargo rules, which limit charge for shipped batteries |
| Vaccine fridge and lights | 1 to 4 | kWh per day | Estimate for a small clinic |

**Variations.**

- Fuel cell with hydrogen bottles, or a small generator, on the same pallet
- Flow battery or salt battery where weight matters less
- Charging by propellers in descent, solar skin or shore supply
- Pallet dropped by parachute or floated ashore
- Pallet used in place as ballast or emergency aircraft power
- Lock made with relays, software or a physical key held by the pilot
- Two half pallets that a small crew can move by hand
- Used from trucks, boats or trains

**Why it may be better.** The aircraft does not have to wait: it delivers energy like any other freight and flies on. 30 kWh put in over 1.5 hours needs about 20 kW, roughly 2% of the engines' cruise power (estimate).

**How to test it.** Digital: simulate one month of clinic demand and pallet flights. Physical: a 2 kWh pallet with four ranked sockets and a lock relay, run by volunteers for a weekend.

**Closest earlier work found.**

- [Adaptive aircraft electrical power distribution (US11448136B2)](https://patents.google.com/patent/US11448136B2/en). Aircraft powers outside loads such as medical areas while parked. Nothing stays behind
- [UAV cargo pods providing supplemental power (US20220161928A1)](https://patents.google.com/patent/US20220161928A1/en). Small drone pods recharged at docks
- [Electric vehicle as peak power supply (EP1470627B1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP1470627NWB1/document.html). A car stops feeding the grid at a set reserve for its next trip. Filed January 2003, so past 20 years

## INV-E12: Dock kit that turns hydrogen boil-off into power, hot water and drinking water

**Problem.** P10. Liquid hydrogen warms and boils away while an aircraft waits. Usually it is vented and lost.

**How it works.**

A parked aircraft with a liquid hydrogen pod connects to a small box on the dock. Boil-off gas leaves the pod at low pressure, is warmed to air temperature in a finned pipe and passes through a flame trap and a flow limiter into a 0.5 to 3 kW fuel cell. The box uses all three products. Electricity first keeps the aircraft's landing battery, pumps and hydrogen sensors alive, then goes to a clinic or village socket. Heat at 55 to 75 °C warms a 50 to 150 litre insulated tank for washing, or with a longer hold for pasteurizing. Water from the cell passes through carbon, minerals and an ultraviolet lamp before drinking, and is tested. The control target is tank pressure, not electricity demand: the cell runs just hard enough to hold the pod between two pressures, so nothing vents. When demand is low, extra power heats water. When demand is high, a small heater in the pod makes more gas, but only down to a hydrogen level locked for the next flight. A shut-off closes the pod if hydrogen is sensed, the hose is pulled, the boat drifts or the box tips. The hose has a breakaway coupling and is run high, with the box open to the air on all sides. If the box fails, the pod vents upward as it would without it. The box weighs under two people's lift and goes in the hold. Printed parts are limited to ducts, stands and covers.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Boil-off | 0.5 to 5 | % per day | Estimate; small tanks are at the high end |
| Electricity from a 42 kg pod at 1 to 2% per day | 6 to 13 | kWh per day | Calculated at 33.3 kWh/kg and 45% efficiency |
| Heat recovered | 5 to 12 | kWh per day | Estimate: about 40% of fuel energy |
| Water made | 3.7 to 7.5 | litres per day | Calculated at 8.9 kg of water per kg of hydrogen |
| Pod pressure band | 1.5 to 6 | bar absolute | Estimate; set by the tank maker |

**Variations.**

- Box on the dock, on a float, in the hull with an outside vent, or on a pallet
- Catalytic burner for heat only
- High-temperature cell for sterilizing heat
- Boil-off compressed into cylinders for later
- Cold gas used to chill a vaccine box before it reaches the cell
- Several pods or aircraft sharing one box
- Used with trucks, ships or fixed tanks
- Methane boil-off with a small engine

**Why it may be better.** A loss becomes a service: about enough each day for a small clinic's fridge, lights and radio, plus drinking water for one or two people (estimate). It also keeps the landing battery full on cloudy days.

**How to test it.** Digital: one-week pressure and demand simulation. Physical: a 500 W fuel cell fed from a small ordinary cylinder at a qualified laboratory, controlled to follow a simulated boil-off curve. No liquid hydrogen is needed.

**Closest earlier work found.**

- [Air conditioning system for an aircraft (US20120240599A1)](https://patents.google.com/patent/US20120240599A1/en). Tank boil-off feeds an on-board fuel cell on the ground for the aircraft's own use
- [Fuel cell system (US8349506B2)](https://patents.google.com/patent/US8349506B2/en). Boil-off fed to a fuel cell. No parked aircraft, heat or water use
- [Hydrogen management for airships (WO2024015906A1)](https://patents.google.com/patent/WO2024015906A1/en). Depots that manage boil-off. Not a dock unit for a village
- [Fuel cell aircraft heat exchanger (EP4509409A1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP4509409NWA1/document.html). Boeing's hydrogen aircraft layout. Its claims concern a heat exchanger in the nacelle, in flight

## INV-E13: Spray-aware propeller speed for flying boats

**Problem.** P6. Salt spray wears propeller edges. Wear rises very steeply with blade speed, and most spray comes in short bursts.

**How it works.**

Drops hitting a propeller blade cause wear that rises roughly with the fifth to ninth power of blade speed. A constant-speed propeller can give the same low-speed push at fewer turns with more pitch, as long as the gearbox torque limit is not reached. The controller therefore lowers turns when spray is present and power is not limited by torque: taxiing, turning, early takeoff run and the last part of the landing run. It leaves the hardest part of the takeoff run alone, because every bit of push is needed there. Spray is found without a new sensor in the propeller. Drops cause a rough, wide-band shake in shaft torque and nacelle vibration, unlike the clean tones of dry running. A microphone or accelerometer on the gearbox, a torque signal and hull speed are combined to give a spray score 5 to 10 times a second. Below a score limit nothing happens. Above it the target speed falls in steps of 2 to 5%, no faster than 5% a second, down to a floor. Any pilot demand for full power cancels it at once. The score is also added up over time as a wear count, so blades are inspected by exposure and not by calendar. A map of score against speed, load and wind shows the crew the taxi speeds to avoid, often a narrow band where bow spray meets the propeller. The simplest version is only that map and a recommended lever setting, needing no change to a certified engine.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Reduction in turns | 5 to 20 | % | Design choice within normal propeller ranges |
| Wear at the lower speed | 20 to 77 | % of normal | Calculated from speed to the 5th to 7th power at 5 to 20% fewer turns |
| Signal band searched | 0.5 to 20 | kHz | Estimate |
| Score update | 5 to 10 | per second | Estimate |
| Hull speed range where used | 2 to 20 | m/s | Estimate; excludes the drag hump and lift-off |

**Variations.**

- Advice on a display only, or automatic control
- Camera, radar, capacitance strip or blade-edge sensor instead of vibration
- Electric propellers with instant speed control
- Folding or stopping helper propellers while spray lasts
- Unequal use of two engines so that the windward propeller turns slower
- Linked spray strips or an air jet on the bow that deploy on the same score
- Rain in cruise as well as sea spray
- Wear count used for boats, drones or wing-in-ground craft

**Why it may be better.** It costs software and one low-cost sensor per engine. At 10% fewer turns, wear could fall by roughly 40 to 60% while spray lasts (estimate from wind-turbine and general laws, not propeller tests).

**How to test it.** Digital: compare push, torque and wear count over a takeoff run with a blade-element program. Physical: a drone propeller in a water-mist box with a phone microphone, comparing dry and wet sound, then weighing soft test strips on the blade edge.

**Closest earlier work found.**

- [Erosion-safe mode for wind turbines, Bech and others, 2018](https://wes.copernicus.org/articles/3/729/2018/). Slows wind turbines in heavy rain. Not for propellers, thrust or takeoff
- [Wind power plant with a particle sensor (US20030165379A1)](https://patents.google.com/patent/US20030165379A1/en). Slows a wind turbine when a sensor sees rain
- [Retractable sponson (US2448075A)](https://patents.google.com/patent/US2448075A/en). Moves spray strips. Does not change propeller speed

## INV-E14: Quiet water-lane chooser with engine state as part of the choice

**Problem.** Noise near villages, wildlife and clinics. A flying boat can choose where on the water it lands, which a runway aircraft cannot.

**How it works.**

Before arrival the software draws possible landing strips on the bay, for example every 10 degrees of heading and every 100 m of position. It throws out strips that break a hard limit: depth, obstacles, wave height and direction, crosswind, swimmers and boats, protected areas, escape path if an engine fails. For each remaining strip it tries several complete plans, and a plan includes the engine state: normal or slow propeller speed in the descent, both engines or one for taxi, engines off with electric or towed movement for the last few hundred metres, and which way to turn. Noise is summed at every home, school, nest site and clinic bed from descent, landing run, taxi and later takeoff, using a source table by propeller speed, power and direction, and sound travel over water, which carries sound farther downwind. Time of day and number of recent flights add weight, so that the same houses do not hear every flight. The score also includes minutes of taxi, fuel and spray exposure. The crew gets the best three plans with one line of reason for each, such as 'lands 800 m farther out, 9 dB quieter at the clinic, six more minutes of taxi'. The pilot decides. Measured sound from low-cost shore recorders corrects the source table after each visit. The village can set its own quiet hours and places through a plain file on a shared map. A takeoff plan is made together with the landing plan, because it is the louder of the two.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Lane shift considered | 0 to 3,000 | m | Design choice |
| Noise change per doubling of distance | -6 or more | dB | Simple spreading from a point; less over calm water downwind |
| Propeller speed reduction in descent | 5 to 20 | % | Design choice within the propeller's approved range |
| Engine-off movement at the dock | 100 to 800 | m | Estimate |
| Hard wave limit | 0.3 to 1.0 | m significant | Estimate; from hull tests |

**Variations.**

- Fixed printed chart of best lanes by wind and hour
- Rivers, lakes and harbours, with current included
- Uncrewed aircraft choosing for themselves
- Ground source table from AI model, measurement or handbook
- Cost for whales, birds or fish added by season
- Two aircraft sharing out lanes so that noise is spread fairly
- Used for boats, hovercraft and electric air taxis over water

**Why it may be better.** It uses a freedom that only water aircraft have, and needs no new hardware. Moving from 500 m to 1,500 m away gives about 9.5 dB less by simple spreading (calculated).

**How to test it.** Digital: one real bay with 50 houses, comparing the chosen lane with the usual one. Physical: play a recorded propeller sound from a boat at three distances and measure ashore with a phone and a reference meter.

**Closest earlier work found.**

- [Aircraft flight path noise reduction (US20250165007A1)](https://patents.google.com/patent/US20250165007A1/en). Finds a low-noise path through a grid in the air. No water lane, waves or taxi
- [VTOL noise signature mitigation (US10960975B1)](https://patents.google.com/patent/US10960975B1/en). Routes away from noise-sensitive places and changes propeller speed
- [Noise abatement procedure (EP2584422A1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP2584422NWA1/document.html). Changes engine setting inside a mapped noise zone. The path is given, not chosen, and there is no water lane

## INV-E15: Reserve kerosene beside each engine, with a wing free of kerosene

**Problem.** P3, P7, P10. A two-fuel aircraft with kerosene in the wing and hydrogen above it puts both fuels, long pipes and hot parts in one place. A recent patent application also covers that common layout.

**How it works.**

Each engine has its own kerosene tank in the nacelle behind the firewall and rear spar, or in the root of the boom that continues the nacelle. These two tanks hold the whole kerosene load: start-up, takeoff if wanted, reserve and alternate. The wing holds none. Hydrogen, methanol or another trip fuel is carried in pods above the wing centre or in cargo-bay modules. This gives three gains. First, an engine and its reserve are one unit: the last litres reach the engine by gravity through a short pipe, with no pump, no wing pipe and no link to the other side. Second, the wing centre section under the pods has no kerosene pipes, so a leak of one fuel cannot meet a leak of the other, and the bay can be open and blown through by air. Third, tank weight sits near the balance point and on the engine mounts, where structure is already strong. The tank is a crash-resistant flexible cell inside a printed or folded metal box, separated from the engine by a firewall, a drained and vented air gap of 25 to 75 mm and heat shielding. A drip mast drains to the outside behind the exhaust. A small balance pipe with two closed valves can join the sides on the ground only, for filling. Each tank has a low-level sensor and a separate float switch. For salt water the box has a drain at its lowest point and an inspection door. A kerosene-only aircraft uses the same cells as header tanks, so one nacelle design serves both. The tank stays forward in the boom root to limit its effect on boom vibration.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Kerosene in each nacelle | 120 to 260 | kg | Estimate: 45 minutes of reserve plus an alternate for an 8,618 kg aircraft; a King Air nacelle tank holds 57 US gallons, about 173 kg |
| Volume of each cell | 150 to 340 | litres | Calculated at 0.8 kg/l with 3% air space |
| Air gap to the firewall | 25 to 75 | mm | Estimate; check against fire rules |
| Height of tank bottom above engine pump | 0.1 to 0.6 | m | Estimate for gravity feed; test nose-up and nose-down |
| Distance of tank centre behind the wing's balance axis | 0 to 1.5 | m | Estimate, to limit boom vibration and balance shift |

**Variations.**

- Tanks beside the engine, above the wheel well, in the boom root or in a slipper tank under the nacelle
- Tanks in the hull below the floor or in the wing struts instead
- Methanol, methane, batteries or compressed hydrogen as the trip energy
- Bladder, welded, printed or composite tank
- Small pump as the main feed with gravity as the back-up
- One nacelle on kerosene only and the other on two fuels
- Quick-change tank and engine unit that lifts off at a dock
- Three or four engines, each with its own reserve

**Why it may be better.** Short pipes and gravity remove several failures at once, and the wing becomes simpler to print and seal.Fire next to an engine is the main worry and needs early tests.

**How to test it.** Digital: fuel height at every pitch and bank angle, plus boom vibration full and empty. Physical: a clear plastic half-scale tank and pipe on a tilting frame with coloured water, then a fire test of the wall at a qualified laboratory.

**Closest earlier work found.**

- [Hydrogen optimized aircraft (EP4261137A1)](https://data.epo.org/publication-server/rest/v1.0/patents/EP4261137NWA1/document.html). Claim 1 puts the kerosene inside the wings. Ours keeps it out of the wings
- [King Air fuel system](https://www.aopa.org/news-and-media/all-news/2018/october/pilot/turbine-king-air-fuel-system). Tanks in each nacelle fed from kerosene in the wings. Ours are the only kerosene tanks, and the main fuel is different
- [Hydrogen flights of a B-57, 1957](https://www.nasa.gov/?p=551465). One engine changed from jet fuel to hydrogen in flight. No nacelle-only reserve

## Notice

These ideas were drafted by AI systems and no person has checked them yet. This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
