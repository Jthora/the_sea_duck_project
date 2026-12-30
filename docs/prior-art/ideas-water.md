# Shorter disclosures: water operations

| | |
|---|---|
| Disclosure number and version | IDEAS-WATER, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by AI systems |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Flying boats and amphibious aircraft: water operations |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

These 16 ideas are shorter than a full disclosure. Each gives the problem, how the idea works, sizes, variations and a test. Problem numbers such as P3 refer to the [problem list](../problems.md). Some ideas may later get a full disclosure of their own. Every number is an estimate unless a source is given.

## INV-W01: Stowable floats hung from the twin booms while loading at rest

**Problem.** P3 and P7. A swept-up stern gives little lift in the water, so cargo on the rear ramp pushes the stern down and brings the ramp sill close to the water.

**How it works.**

A twin-boom flying boat has two strong beams above the water behind the hull. Each boom carries one or two fittings on its underside, on a frame that already takes tail loads. At a mooring, a telescopic or folding leg is pinned to each fitting and lowered until a float meets the water. The two floats sit behind the hull and to each side of the ramp, leaving a clear lane between them. A strap or screw jack then pulls each leg down by a set preload, so the floats lift the stern before any cargo moves.

The floats do three jobs. They hold the stern up as cargo crosses the ramp, resist rolling when cargo is off centre, and shelter the ramp if a curtain is stretched between them. A pin or link sized below the boom's strength fails first if a wave or a boat overloads a float. A load cell in each leg shows how much support remains; loading stops when either float is nearly under.

For departure the preload is released and the legs fold against the booms, or the floats deflate and go into the hold. The ramp and engine controls are locked out until both legs report stowed. The floats never touch the water while the aircraft is planing. The same fittings can carry the rope crane (INV-W02) and beach legs (INV-W16).

Our sum for the concept hull at 7,000 kg with 1,000 kg on the ramp sill gives about 12 degrees stern-down with no floats. Two 0.4 m3 floats reduce this to about 8 degrees and two 0.8 m3 floats to about 5 degrees. The water at the sill falls by about 0.3 m and 0.6 m. The concept hull is only a sketch and sits too far stern-down even when empty, so its own lines also need correcting.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Volume of each float | 0.2 to 1.2 | m3 | Estimate from our concept hull tables, weight-balance sums only |
| Distance of floats behind the balance point | 4 to 9 | m | Between the hull end and the tailplane on the concept shape |
| Distance of each float from centre | 2.5 to 4.5 | m | Booms are 3.55 m from centre on the concept |
| Preload in each leg | 0.5 to 6 | kN | Below the lift of the float; to be checked against boom strength |
| Leg length | 2.2 to 3.6 | m | Boom is about 3.3 m above the keel; draft about 0.6 to 0.9 m |
| Overload link setting | 1.3 to 2 | times normal float load | Engineering judgement; must stay below the boom limit |

**Variations.**

- Inflatable tubes, rigid printed shells or foam blocks
- One wide float spanning both booms, with a gap or hinged section for boats
- Four floats, two on each boom, to control pitch and roll separately
- Permanent legs that fold into boom fairings, or loose legs carried in the hold
- Water-ballasted floats that also resist rising when cargo leaves
- Floats used as seats for a removable walkway to the ramp
- A mesh or solid curtain between the floats to calm waves at the ramp
- Active leg length controlled from hull tilt
- Fittings on nacelles or the wing instead of the booms
- Same arrangement on a crewless or smaller twin-boom seaplane

**Why it may be better.** Uses structure the aircraft already has and adds no drag in flight. It should be lighter than enlarging the hull stern (estimate). It lets the ramp sill stay lower.

**How to test it.** Digital: repeat the flotation sum with final hull lines, waves and an off-centre pallet, then add float loads to the boom model. Physical: float a 1:10 hull, slide weights to the ramp, and record tilt with and without two bottles hung from the booms.

**Closest earlier work found.**

- [NACA RM L9B04, hull whose rear body is two tapered booms](https://ntrs.nasa.gov/citations/19930085938). There the booms themselves touch the water and are part of the hull in motion. Ours stay high and dry; separate floats are lowered only at rest.
- [US 1,871,476, Sperry, floats stowed in the wing and inflated when a tip dips](https://patents.google.com/patent/US1871476). Wingtip roll protection. It does not carry cargo loads behind the hull or use tail booms.
- [US 2,425,498, Budd, 1947, ramp and brace that steady an aircraft during loading](https://patentimages.storage.googleapis.com/fb/db/6d/0b3500c22febd3/US2425498.pdf). Works by pushing on the ground. Ours pushes on water and acts on the booms.

## INV-W02: Four-rope cargo crane slung between twin tail booms

**Problem.** P3 and P7. Cargo, boats, drones or an engine may have to come from water or soft ground where no crane or dock exists.

**How it works.**

Two winches or pulley blocks are pinned to each tail boom, one near the hull and one farther back. Their four ropes meet at a small lifting frame. Paying ropes in and out moves the load up, down, sideways and fore-and-aft inside the open bay between the booms. Cargo can be lifted from a boat or the water, carried forward above the ramp, and set on the hold rollers. No beam or rail crosses the bay.

The ropes pull the booms inward. A light removable strut, or the tailplane if its strength allows, takes that squeeze. The motors can sit inside the hull, with ropes led along the booms, so only pulleys stand in salt spray. One person can use hand winches with marked ropes for light loads. For powered use, a controller takes the wanted position and works out all four rope lengths from the pulley positions. It limits every rope's force, inward boom force, sideways offset and the height below the booms, because rope force rises quickly as the load nears boom height.

While afloat, the controller also reads hull tilt and the support floats of INV-W01. It refuses a move that would put the ramp sill or either float beyond its limit. It can add slow heave correction so the load follows a small boat, then switch to the hull's own frame once the load is clear. Ropes go slack-safe through self-locking winch brakes. All parts unpin and stow in the hold.

Example: 500 kg hanging 2 m below boom level gives about 5 kN in each of two loaded ropes and 4.4 kN inward on each boom, before movement allowance.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Working load | 100 to 1,000 | kg | From small stores up to the cargo target; boom strength not yet checked |
| Lowest working drop below boom level | 1.0 to 1.5 | m | At 1.2 m a 500 kg load gives 7.7 kN per rope, our arithmetic |
| Rope spacing along each boom | 2 to 6 | m | Space between hull end and tailplane |
| Movement allowance on rope load | 1.3 to 2.5 | times static | Estimate; depends on waves |
| Hoisting speed | 0.02 to 0.3 | m/s | Hand to small electric winches |
| Removable strut mass | 10 to 30 | kg | Rough column sum for a 7.1 m aluminium tube |

**Variations.**

- Two ropes for lifting only, six or eight to stop swinging
- Winches in the hull, on the booms or on the lifting frame
- Steel, polyester or high-strength polyethylene rope
- Strut fixed to the booms, or squeeze carried by the tailplane
- Hand, drill-driven or computer-controlled winches
- Net, pallet frame, engine sling, stretcher or drone cradle as the load holder
- Use on land from a truck, with beach legs below the booms
- Boat-following heave control or a simple spring in the hook
- Rope anchor points built into printed boom frames

**Why it may be better.** A straight beam strong enough for the same load across 7 m would weigh about 50 kg or more (estimate). Ropes and a strut should weigh less and pack small.

**How to test it.** Digital: map rope and boom forces for every load position. Physical: hang 1:5 booms from a frame and move a 4 kg load with four hand winches, logging tension.

**Closest earlier work found.**

- [US 3,051,419, overhead cargo track for swing-tail airplanes](https://patents.google.com/patent/US3051419). A rail, carriage and single hoist on a fuselage that swings open. Ours has no rail; ropes from two separate booms move the load.
- [NIST RoboCrane, platform hung on six winched cables](https://www.nist.gov/node/442966). A fixed or gantry-mounted machine. It is not hung from an aircraft's own tail booms or linked to floating trim.
- [US 10,604,229, monorail crane under a rear cargo door](https://patents.google.com/patent/US10604229). Uses rails in the hold and under the door.

## INV-W03: One step duct that drains wells and ramp bay and feeds air to the step

**Problem.** P3 and P6. Water trapped in wheel wells, the ramp bay and bilges adds weight and salt. Separate pumps, scuppers and step air ducts add parts.

**How it works.**

When a stepped hull starts to plane, water leaves the step and pressure behind it can fall below air pressure. The design uses that low pressure as a pump. A watertight frame at the step forms a hollow box across the hull. Openings in the upper part of the step face connect the box to the space behind the step. Two or more air trunks run from the box to inlets high on the hull or wing root, above any normal waterline.

Drain pipes from each wheel well, the ramp bay and selected bilges enter the box through one-way flaps. Each pipe ends at a narrow throat in the air trunk, so passing air helps draw water in. At rest the step is under water: the trunks fill only to the outside water level, and the flaps stop water returning to the compartments. On the takeoff run, suction, height and air flow empty the compartments while air also reaches the step. The outlets stay open in flight as drains, or close with a spring flap.

Each compartment has its own pipe up to the box, so one failed flap cannot join two compartments. A wire or float sensor in each pipe tells the crew whether draining has started and stopped. If water still runs at a chosen speed, the takeoff is stopped. An electric pump can connect to the same box for use at rest.

A useful check is flow: a 50 mm pipe with 5 kPa of driving pressure passes about 3.7 litres per second, so 60 litres would leave in about 16 seconds. Real suction must be measured. If a model shows little suction, the system still drains by height, and air supply must not be counted as a performance gain.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Open area in the step face | 0.5 to 5 | % of step face area | Engineering range to test; face is about 0.7 m2 |
| Drain pipe bore | 30 to 75 | mm | Gives 0.8 to 11.7 litres per second at 2 to 10 kPa, our arithmetic |
| Driving pressure | 1 to 10 | kPa | Estimate of height plus suction; must be measured |
| Air trunk area | 50 to 400 | cm2 total | Sized for low air speed; to be tested |
| Inlet height above the keel | 1.8 to 3.3 | m | Above the 0.6 to 0.9 m draft and expected waves |
| Speed for the water-remaining check | 30 to 60 | % of lift-off speed | Judgement; leaves room to stop |

**Variations.**

- Several small outlets, one slot, or outlets only near the keel or outer edges
- Straight, V-shaped or notched step
- Flap, ball or duckbill one-way valves
- Fuel-cell exhaust, battery cooling air or engine bleed added to the trunk
- Air trunks in the landing-gear well walls
- Fresh-water rinse piped backwards through the same system after landing
- A second box at the stern end of the rear body
- Closing flap moved by water pressure, spring or motor
- Same duct in wing floats or a fast boat
- Drain flow recorded to show slow leaks over weeks

**Why it may be better.** One printed frame replaces separate drains, scuppers and step ducts. It empties water without electric power during takeoff (needs testing).

**How to test it.** Digital: simple pipe-flow sum, then a splash simulation of pressure behind the step. Physical: tow a clear 1:8 hull with dyed water in one compartment and time the emptying.

**Closest earlier work found.**

- [US 4,667,616, automatic boat drain with suction tube, 1987](https://patentimages.storage.googleapis.com/e4/41/15/fd8ce80ba227a8/US4667616.pdf). Uses a tube outside the transom. It does not use a planing step, or combine draining with step air.
- [NACA TN 594, ventilating a flying-boat step, 1937](https://ntrs.nasa.gov/citations/19930081416). Air only. It found no important drag change on a normal hull, and a smoother drag curve on another.
- [US 4,031,841, air duct through a hull to the step](https://patentimages.storage.googleapis.com/8f/d8/27/50dd7c03b9c1a5/US4031841.pdf). Air only, for a boat with a flat rear bottom and side guides.
- [US 6,983,713, engine exhaust released at a hull step](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6983713). Exhaust venting on a powered boat, not compartment draining.

## INV-W04: Bolt-in step cassette for testing, repair and seasonal changes

**Problem.** P2 and P5. The best step depth and shape are unknown, and the step is the part most likely to be damaged on beaches.

**How it works.**

The hull has a permanent watertight floor and two strong cross-frames at the step. Below that floor is a dry-fitted cassette: the last part of the front planing bottom, the step face, and the first part of the rear bottom. It bolts to the cross-frames and side rails with a standard bolt pattern. If the cassette is torn off or holed, the floor above still keeps water out.

Cassettes with different depths, V-angles and step outlines share the same bolts and outer edge lines. A test aircraft can change one feature at a time without rebuilding its hull. In service the operator can fit a tough beach version, a low-drag version or a repaired part. Each cassette is split into pieces small enough for a workshop printer and joined by keys that carry shear, so bolts mainly hold parts together.

The front edge overlaps the hull like a roof tile to prevent water lifting it. A compressible gasket fills the gap, and drain holes keep the space behind it from holding water. Shims and three datum pins set height and angle. A coded tag records the cassette, its hours and its hard landings. The flight manual and takeoff software accept only listed cassette and balance combinations.

The cassette can carry pressure sensors, sacrificial keel strips, drains and air outlets from INV-W03. A deliberately weak outer layer shows impact by changing colour or losing a printed marker before the frames are harmed. For scale tests, the same drawing makes snap-in model parts.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Step depth | 4 to 14 | % of hull width at the step | Brackets the concept's 7.5% and common flying-boat practice; to be tested |
| Cassette length | 0.5 to 2.0 | m | Space around the step on the concept hull |
| V-angle at the step | 15 to 30 | degrees | Concept is about 19 to 20; range follows older NACA tests |
| Outline sweep | 0 to 45 | degrees each side | Straight to pointed step |
| Bolt spacing | 60 to 200 | mm | Starting range for panel stiffness and sealing |
| Fit and height adjustment | 0 to 6 | mm | Shims for printed-part tolerance |

**Variations.**

- Whole-width cassette or left and right halves
- Printed aluminium, thermoplastic, glass fibre or a mix
- Straight, V, W, notched or curved outline
- Bonded, bolted, wedge-locked or keyed attachment
- A two-position flap or fairing built into the cassette
- An air-filled bag that fills the step in flight and vents to flat by itself
- Rubber-backed bottom to soften impacts
- Cassettes for wing floats and fast boats
- Replaceable keel and outer edge strips only
- Sensor cassette moved between aircraft for hull surveys

**Why it may be better.** Turns the least certain hull feature into a replaceable part. Damage repair becomes a bolt-on job instead of a hull repair (estimate).

**How to test it.** Digital: compare drag and balance for six cassette shapes. Physical: print one 1:10 hull with six snap-in steps and tow all six in one day.

**Closest earlier work found.**

- [US 6,042,052, folding step fairing, filed 1998](https://patentimages.storage.googleapis.com/b6/b1/7f/e7de6790a5b9d1/US6042052.pdf). Hides one fixed step in flight. It is not an exchangeable structural insert.
- [US 8,201,513, boat step with a sliding shoe](https://patentimages.storage.googleapis.com/0d/89/e9/00e9f3fb8b223f/US8201513.pdf). A shoe slides in a channel along the hull. Ours is a fixed cross-hull insert changed on shore.
- [NACA RB 4B08, retractable planing flap, 1944](https://ntrs.nasa.gov/citations/19930093021). Moves in service; no exchangeable cassette.

## INV-W05: Docking water jets that exit through the step face

**Problem.** P6 and P9. Taxiing by propeller is fast, noisy and dangerous near people, and it is weak for steering with one engine stopped.

**How it works.**

The step is a ready-made rear-facing wall under the middle of a flying boat. Two electric pumps draw water through flush screened inlets in the front hull bottom and push it out through nozzles in the step face, one each side of the keel. At rest and during docking the outlets are under water and push the aircraft forward. When the hull planes, the step face is surrounded by air, so stopped nozzles add little water drag and drain by themselves.

More thrust on one side turns the aircraft. A cup or sliding plate in each nozzle can turn the jet forward for braking. A branch pipe can send water to small side outlets near the bow for sideways control. Commands come from one stick, with limits on speed and turn rate. The propellers can stay stopped and locked while people are nearby.

The inlets have shutters or fill plugs flush with the hull for takeoff. A closed valve inside each pipe keeps a broken pump from flooding the hull. The pump bay is a small compartment with its own water alarm. One pump can be connected to remove water from another compartment, giving the equipment a second use.

With 10 kW of electric power and a 120 mm nozzle, our simple sum gives about 1.1 kN of still-water push from each jet at 55% overall efficiency. A headwind of 10 m/s on about 4 m2 of drag area makes about 0.25 kN. Crosswind force is much larger and needs its own test. The jets do not replace takeoff power.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Electric power per side | 3 to 20 | kW | Gives several hundred newtons to about 2 kN, our arithmetic |
| Nozzle bore | 80 to 180 | mm | Must fit the 0.23 m deep concept step |
| Nozzle distance from centre | 0.3 to 1.4 | m | Within the 3.1 m wide concept step |
| Jet angle below the hull | 0 to 15 | degrees down | Keeps flow away from the rear bottom |
| Docking speed limit | 0.2 to 2 | m/s | Judgement |
| Pump-bay air gap or valve height | 0.1 to 0.5 | m above waterline | Flood protection starting point |

**Variations.**

- One pump with a splitter valve, or two separate pumps
- Outlets in the step, the end of the rear body, or both
- Ring-drive propeller, screw pump or centrifugal pump
- Reverse cup, reversible pump or forward-facing side nozzles
- Fixed nozzles or nozzles that swing sideways
- Jets used to clear sand from wheels or push off a beach
- Pump also used for bilge, rinsing, fire water or cooling
- Jets mounted in the removable step cassette
- Automatic position holding from satellite and compass data
- Same layout in stepped wing floats or boats

**Why it may be better.** No parts hang below the hull and no opening faces forward at speed. It allows docking with the main propellers stopped.

**How to test it.** Digital: force balance for wind from every side. Physical: fit two bilge pumps to a 1:6 stepped hull, then measure pull, turning and planing drag with outlets open and taped.

**Closest earlier work found.**

- [US 2010/0032522, seaplane thrusters driven by a central motor](https://patents.google.com/patent/US20100032522A1/en). Jets or tunnel propellers in floats. No outlet in the step face was described in the excerpt.
- [US 2,231,296, high-speed boat with jet outlets near a step](https://patents.google.com/patent/US2231296A/en). Outlets at the front of a trough ahead of a step, for main boat propulsion.
- [US 2024/0109655, thruster on a seaplane rudder](https://ipiq.io/patents/3934395). An outside thruster on a rudder bracket.

## INV-W06: Ramp seal pair with dry air pushed outward and a leak number

**Problem.** P3. A single ramp seal can fail unseen, and salt water in the gap damages hinges and locks.

**How it works.**

The ramp closes on two separate rubber seals with a narrow gallery between them. A small blower sends filtered, dried air into the gallery at slightly more than the outside water pressure at the lowest point. If the outer seal has a small leak, bubbles leave instead of water entering. If the inner seal leaks, only dry air enters the hull. Water reaches the hold only if the air supply and both seals fail together.

A flow meter and pressure sensor turn this into a health test. After the ramp locks, the blower fills the gallery and the controller waits for steady pressure. It then divides the air flow by seal length and corrects it for pressure. The result is one leak number for that closing. The crew sees green, amber or red, and the record shows slow wear, sand or poor locking long before water appears. A second test shuts the supply and times the pressure drop. Splitting the gallery into four sides tells maintenance which edge leaks.

The pressure target follows tilt, waves and load through a water-pressure sensor beside the sill. It is limited so that air cannot lift the ramp off its locks. A relief valve and a check valve prevent backflow. The gallery drains at its lowest corners through a tiny outward flap. Warm air may be used against ice.

The aircraft still has a separate watertight inner door, because this device improves the outer closure and does not replace flood compartments. A ramp that fails the test may be used only on land or under a written repair limit.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Gallery width between seals | 30 to 150 | mm | Room for hinges, wear and tubes |
| Air pressure above local water pressure | 0.5 to 5 | kPa | Water at 0.66 m draft is about 6.6 kPa |
| Absolute limit above cabin or hold pressure | 8 to 20 | kPa | Starting range; lock load must be checked |
| Alarm flow for each metre of seal | 0.3 to 3 | litres per second | A 0.02 mm even gap passes about 0.8 at 3 kPa, our arithmetic |
| Test time | 10 to 60 | s | Fast enough for a pre-takeoff check |
| Number of separate gallery zones | 1 to 8 | zones | Cost against fault location |

**Variations.**

- Blower, bottled air, engine bleed or hand pump
- Bulb, lip, flat or inflatable seals
- Air, nitrogen or fuel-cell exhaust that has been dried and checked for hydrogen
- Constant pressure, constant flow or pressure-drop test
- Tracer gas, sound sensor or soap film to find the leak
- Fresh water flushed through the gallery after landing
- Used on wheel-well doors, hatches, windows or battery bays
- Three seals with two galleries for larger ramps
- Test made only before takeoff, or continuous while afloat

**Why it may be better.** Turns 'the ramp looks shut' into a measured pass or fail before every takeoff. Salt stays out of the hinges.

**How to test it.** Digital: leak sum for several gap sizes. Physical: build a 0.6 m square door in a water tank, cut known nicks in each seal and see if the leak number finds them.

**Closest earlier work found.**

- [US 2,792,599, Martin double-acting hull door seal, 1957](https://patentimages.storage.googleapis.com/1d/b8/23/8756a0b25ce638/US2792599.pdf). Uses inflated tubes to move seal fingers. It has no flow of air outward between two seals or leak score.
- [US 6,299,216, pipe joint with two seals and a test port](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6299216). Tests a static pipe joint. Ours runs while afloat and also keeps water out.
- [US 1,827,242, Edo float with a trapped-air wheel chamber](https://patents.google.com/patent/US1827242). Air trapped in an open-bottomed chamber, not flowing between two seals.

## INV-W07: Watertight inner door that unfolds to become the ramp roadway

**Problem.** P3. A separate inner door, sill bridge and ramp floor take space and weight, and wheels can damage a raised sill seal.

**How it works.**

The rear hull has a wet bay between the outer ramp and a strong watertight frame. The inner door is hinged along the bottom of that frame. Closed, it stands upright and seals the dry hold. After the outer ramp has opened and conditions are safe, the inner door swings backward. It passes over the raised sill, seals and wet bay, and rests on the outer ramp. Its dry inner face, now on top, is the cargo floor. One part is therefore the watertight door, the sill bridge and the first part of the roadway.

The seal faces the wet side and is hidden below the roadway when open, so wheels never cross it. Side blocks carry cargo load directly to the ramp and frame; the hinge pins do not carry wheel loads. A folding toe covers the change in angle. If the ramp stops at a different height for a dock, boat or beach, the inner door follows it on rollers.

The order is physical as well as electrical. The inner door cannot unlock until the ramp is down, the wet bay is drained, and the sill is clear of the water by a set margin. The outer ramp cannot close until the inner door has sealed. A manual release works from inside, but a person must first see through a window and open a small test drain.

Water pressure in the wet bay pushes the closed inner door against its stops. The bay floor slopes to drains above or through the step system. Removable foam blocks fill unused space, which reduces the weight of water after an outer-ramp failure. Cargo cannot be tied to the door.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Door height | 1.6 to 2.4 | m | Suitable for the hold; sets bridge length |
| Wet bay length | 0.3 to 1.8 | m | Must be shorter than the door when unfolded |
| Design water height on closed door | 0.5 to 2.5 | m | Covers flooded and tilted cases; final value from flooding study |
| Sill clearance needed before opening | 0.15 to 0.6 | m | Depends on waves and time open |
| Roadway angle | 0 to 17 | degrees | From flat docks to common vehicle ramps |
| Foam fill of unused bay space | 20 to 80 | % of empty volume | Limits trapped water; checked against moving parts |

**Variations.**

- One-piece door, two folding panels or a rolling panel
- Door opens inward for a pressure cabin
- Water pressure pushes the seal closed or open, with locks sized to match
- Hydraulic, electric, hand winch or gas-spring movement
- Inner door lies on the ramp, on a boat deck or on its own legs
- Seal on the frame or on the door
- Honeycomb, printed ribs, aluminium or fibre sandwich
- Transparent panel or camera for the wet bay check
- Lower half opens as roadway and upper half swings up
- Linked mechanical locks or independent sensors

**Why it may be better.** Cuts at least one large part and protects the seal from wheels (estimate of parts, not weight). The safe opening order is built into the shape.

**How to test it.** Digital: move the parts in a 2D linkage sketch and find clashes at five ramp angles. Physical: build a 1:4 wet bay, flood it, load the roadway and repeat 500 cycles.

**Closest earlier work found.**

- [US 4,498,648, Lockheed cargo door with folding pressure bulkhead, filed 1983](https://patentimages.storage.googleapis.com/53/e7/49/081ce0e0d75bb0/US4498648.pdf). The closest work. A folding bulkhead lifts a cargo door, and a plate acts as roadway or air seal. It has no floodable ramp bay, water-side rules or boat hull.
- [Ship stern ramp whose inner section is a weathertight door, Wartsila encyclopedia](https://wartsila.com/encyclopedia/term/tts-folding-frame). Ship equipment; not an aircraft hull with a self-draining wet bay.
- [US 4,665,653, ship door with pneumatic seal](https://patents.google.com/patent/US4665653A/en). A ship door and seal only.

## INV-W08: Ramp opening guard that predicts sill height through the whole loading job

**Problem.** P3 and P7. A ramp can look safe when opened but dip under water when a pallet reaches it or a boat wake arrives.

**How it works.**

Software checks the full loading job before the ramp opens. Small pressure sensors at three or more hull corners give draft, tilt and roll. The operator enters or scans each item's weight and planned stop. The program moves every item through the aircraft in small steps, including the moment it rests on the ramp sill. For each step it finds the floating position from a prepared table of hull volumes and any support floats.

Predicted sill clearance is the present clearance, minus the change caused by the item, minus a wave allowance, sensor error and a fixed reserve. The wave allowance comes from the last few minutes of measured sill movement and grows if boats or changing wind are expected. The ramp opens only if the lowest clearance in the whole plan stays positive. If not, the program tries another order: move forward cargo first, shift fuel, lower support floats, use a smaller item, turn the aircraft, or load by crane.

During loading, the program compares predicted and measured tilt after each item. A difference suggests a wrong weight, flooding or a grounded hull, so loading pauses. A lower limit sounds an alarm; a final limit closes the inner door if the doorway is clear. People can stop the job at any time, but cannot hide a sensor fault. With failed sensors, a printed card and painted draft marks give a slower manual method.

The method records inputs, prediction, measurements and reason for each refusal. Tests must include flooded compartments and people walking aft. It never replaces watertight doors.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Hull water-pressure sensors | 3 to 8 | sensors | Three find draft, pitch and roll; more allow fault checks |
| Movement step in calculation | 0.05 to 0.5 | m | Fine enough to catch the sill peak |
| Fixed clearance reserve | 0.10 to 0.50 | m | Starting range; needs wave and flood tests |
| Wave allowance | 1.5 to 4 | times measured movement deviation | Covers different chances of an unusually high wave |
| Measurement time before opening | 60 to 600 | s | Several wave periods to a useful sample |
| Mismatch that pauses loading | 0.3 to 1.5 | degrees or equivalent draft | Above sensor noise, below dangerous tilt |

**Variations.**

- Pressure tubes, sonar, cameras or painted marks
- Table lookup, full flotation sum or a learned correction to either
- Pilot advice only, or a powered door lock
- Cargo weight from a scale, pallet tag, winch load or crane rope
- Joint control of cargo order and support-float height
- Use for people boarding or fuel transfer
- Different limits for calm harbour, open sea and beach
- Tide and wake forecasts added
- Open-source table format shared by ships and aircraft

**Why it may be better.** It catches the worst moment before it happens. It needs mainly cheap sensors and existing hull data.

**How to test it.** Digital: run 1,000 random loading orders, including false weights and a flooded bay. Physical: use four sensors and a small computer on a floating 1:10 model.

**Closest earlier work found.**

- [US 12,098,916, temperature strip that measures freeboard](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12098916). Measures height above water. It does not predict cargo moves or control a ramp.
- [US 8,944,865, water-sensing safety switch for hybrid boats](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8944865). Cuts electrical power after water is sensed.
- [Marine Systems Simulator](https://www.github.com/cybergalactic/MSS). General vessel models; no ramp decision method was found there.

## INV-W09: Cargo floor tiles that float and join into a walkway or work raft

**Problem.** P3. Remote places may have no dock, and a flooded hold needs spare lift. Carrying a separate raft costs payload.

**How it works.**

The hold floor is made of closed, foam-filled or cellular tiles. In flight they sit between fixed floor beams, and quarter-turn locks stop them lifting or sliding. Cargo restraint straps go to the aircraft beams, never to a tile alone. The tile tops form the normal cargo surface.

At a remote landing place the crew lifts out the tiles that the cargo no longer needs. Matching edge hooks, a rope through corner holes, or short pins join them side by side. One row makes a walkway from the lowered ramp. Several rows make a small work raft for goods or people. Rubber blocks between tiles let the walkway bend with waves without pinching fingers. The first tile clips to a cross-bar on the ramp but releases if a wave overloads it.

Each tile contains many separate cells, so a hole does not sink it. The bottom has shallow grooves that stop suction against mud and allow water to drain. The top has a grippy pattern, a painted load mark and a label showing which way up it goes. Tiles are light enough for two people to lift. A colour or electronic tag checks that every tile has returned and locked before flight.

While stowed, the closed cells also occupy space that floodwater would otherwise fill. They help the hull only if their locks are strong enough to hold the upward force under water, so locks must be designed for both cargo and flotation. Ten square metres of tiles 120 mm thick displace 1.2 m3. After about 150 kg of tile weight, this gives roughly 1,080 kg of lift in sea water. This is an estimate, and trapped flotation must not be counted twice in the flooding study.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Tile size | 0.5 x 0.8 to 1.2 x 2.0 | m | From one-person parts to pallet width |
| Thickness | 60 to 200 | mm | Trades hold height against lift |
| Tile mass | 5 to 40 | kg | One or two people lifting; material dependent |
| Net lift of floor | 50 to 175 | kg per m2 | 60 to 200 mm in sea water less about 10 to 30 kg/m2 of tile, our arithmetic |
| Gap between joined tiles | 5 to 60 | mm | Allows movement; finger guard needed |
| Lock upward strength | 1.5 to 4 | times submerged lift of tile | Starting range until floor loads are set |

**Variations.**

- Foam core, sealed printed cells, blown plastic or honeycomb
- Hooks, pins, webbing, rope or sliding rails as joints
- Single walkway, T-shape, square raft or stretcher platform
- Tiles with small motors, anchors, lights or solar panels
- Wall panels or seats used instead of floor
- Inflatable tubes folded inside a hard tile
- Tile shape matched to standard air-cargo pallets
- Ground mat for sand or mud
- Hollow tiles filled with drinking water for the outbound trip
- Same tiles used in trucks, boats and shelters

**Why it may be better.** One item serves as floor, dock, ground mat and flood-space filler. Damaged tiles can be replaced one at a time.

**How to test it.** Digital: check bending, lock lift and raft balance. Physical: print or foam-cut six half-size tiles, load them with sandbags in a pool, then load the same tiles as a floor.

**Closest earlier work found.**

- [US 4,604,962, modular floating dock](https://patents.google.com/patent/US4604962). Dock modules only. They are not aircraft floor parts under flight loads.
- [US 5,213,447, joined water platform](https://patents.google.com/patent/US5213447). Water platform, not an aircraft cargo floor.
- [US 2,914,779, inflatable boarding ramp on a life raft](https://patentimages.storage.googleapis.com/b4/55/41/0e79f2a39e195c/US2914779.pdf). Inflatable and fixed to a raft; not made from the cargo floor.

## INV-W10: Drop-in watertight landing gear well with interchangeable modules

**Problem.** P3, P7 and P8. A leaking wheel well can flood the hull, and a water-only aircraft should not carry unused gear weight.

**How it works.**

Each side of the hull has a permanent recess lined by watertight structure. A complete gear unit fits into it from outside: tub, folding leg, door, drain, rinse nozzles, lock sensors and short pipes. The tub has a flange that seals against the hull. Even if the gear door leaks, water stays in the tub. Even if the tub cracks, a second wall protects the hull.

Main landing loads do not pass through the thin tub or seal. Three or four large pins connect the leg directly to hull frames. The tub slides over those fittings with a flexible collar, so leg movement does not peel the seal. The leg folds straight into its own closed well in the hull side. There is no side float, wheel shoe or water-riding shell.

The same opening accepts other modules. A smooth closed box makes a water-only version and can provide spare lift or storage. Other boxes can hold a pump, survival gear, batteries, a small hydrogen system or test instruments. Each module has a declared weight, balance change, ventilation need and fire rating. A mechanical key and electronic tag prevent fitting a module that the structure or flight manual does not allow.

Pipes and wires use dry-break connections above the normal waterline. Drains lead outside or to the separate step box, never into the hull. The unit can be lifted out on a cart for rinsing, inspection and leak tests while a spare keeps the aircraft working. A vacuum test on the flange follows every exchange.

Printed tubs may use thick local ribs and smooth inside corners. Metal frames carry crash and landing loads until printed structures have enough proof.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Clear tub volume | 0.25 to 1.0 | m3 per side | Allows about 0.7 to 0.9 m tyres and folding room, estimate |
| Structural pins | 3 to 6 | per module | Clear load paths with removable joints |
| Seal flange width | 25 to 80 | mm | Room for one or two seals and bolts |
| Water pressure used for tub test | 10 to 40 | kPa | 1.5 to 6 times static pressure at 0.66 m; water impact needs a separate check |
| Module exchange time goal | 0.5 to 4 | hours | Operational target, not demonstrated |
| Tub drain bore | 25 to 75 | mm | Clears seaweed and small stones |

**Variations.**

- Module fitted from outside, below or inside the hold
- Main gear, nose gear or both
- Tub flange with one seal, two seals or a bonded membrane
- Gear leg fixed to the module frame or directly to the hull
- Closed box, fuel, battery, sensor, pump or storage module
- Hydraulic, electric, spring or hand retraction
- Door attached to the leg or separate
- Aluminium, composite, thermoplastic or printed metal tub
- Left and right mirror parts or one reversible part
- Same recess used across a family of aircraft

**Why it may be better.** Keeps leaks out of the hull and makes repairs quicker. Water-only and amphibian versions can share one hull.

**How to test it.** Digital: weight, balance and frame loads for gear, box and pump modules. Physical: make a quarter-scale tub, flood it, cycle the leg 1,000 times and exchange it with a closed box.

**Closest earlier work found.**

- [US 2,844,339, flying-boat nose wheel well with watertight doors](https://patents.google.com/patent/US2844339A/en). A built-in well. The excerpt did not show an exchangeable watertight unit.
- [US 7,040,573, landplane to flying-boat conversion](https://patents.google.com/patent/US7040573). Adds a boat hull to a landplane. Ours exchanges the contents of one hull bay.
- [US 1,617,816, Loening amphibian, 1927](https://patents.google.com/patent/US1617816A/en). Older wheel and hull layout, not a removable tub.

## INV-W11: Landing gear that yields aft under long water drag, not short runway loads

**Problem.** P5. Landing on water with wheels down can turn an amphibian over. Warnings do not help if the crew misses them.

**How it works.**

The brace that holds each wheel against rearward force contains a hydraulic cylinder. A preloaded valve stays shut during normal rolling and braking. Above a set force the valve opens, but a small hole limits how fast the brace can shorten. A brief runway spin-up or bump moves it only a little, and a gas spring pushes it back. Water drag lasts longer. After the brace has moved past a marked point, its lock passes over centre and frees the leg to swing backward and upward into its open well.

The release needs a large force for enough time, with no electric power or water sensor. Force alone is not a safe trigger. Our rough sums give about 30 kN of maximum braking on each main wheel, 25 to 100 kN of water drag, and short runway spin-up loads that may reach 85 kN. The time delay is the main feature.

The left and right units share a small hydraulic line or shaft. Once either unit reaches the release point, both unlock, which limits a sudden turn. The nose leg has its own unit and is released with the mains. Stops at the end of travel absorb energy so the leg cannot strike the hull. Doors stay open or are pushed aside by the leg.

A hand valve or a runway-selected mechanical block may prevent release, but its use brings back the wheels-down risk and must show clearly. A telltale records partial movement after hard landings. The setting is changed only by fitting a sealed cartridge.

The idea is unproven. A false release on a runway could be serious, so drop tests, rough-ground tests and failure studies decide whether it is worth using. Pilot warnings and correct procedures remain necessary.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Main-wheel rearward release force | 35 to 90 | kN | Above about 30 kN braking at 8,618 kg and overlapping estimated water drag |
| Time above force before release | 60 to 300 | ms | Longer than a short tyre spin-up; needs test data |
| Brace movement before unlock | 0.08 to 0.40 | m | Room for delay and visible partial movement |
| Time to swing clear after unlock | 0.2 to 0.8 | s | Target from expected wheel immersion time |
| Delay between left and right release | 0 to 50 | ms | Limits sudden turning; to be simulated |
| Automatic return after a short pulse | 80 to 100 | % of movement | Keeps normal wheel position |

**Variations.**

- Hydraulic cylinder, crushable part, friction clutch or damped spring
- Rearward folding wheel, rearward and inward folding wheel, or releasing axle
- Separate or linked left and right sides
- Force and time only, or a mechanical water paddle that adjusts the threshold
- Gear returns to its well, trails freely or is fully released
- Different settings for snow, soft ground and paved runways
- Load recorded with a mechanical marker or electronic sensor
- Nose wheel only, main wheels only or all wheels
- Same yielding brace for obstacles on land

**Why it may be better.** A final physical protection that keeps working without a warning, computer or power supply (needs proof).

**How to test it.** Digital: simulate 2,000 runway and water contacts and find settings with no false release. Physical: use a 1:5 leg on a pendulum, then tow it into water at several speeds.

**Closest earlier work found.**

- [US 7,350,751, gear retracted after an electrical water sensor signal](https://patentimages.storage.googleapis.com/c2/43/2d/04aac6b83b18e2/US7350751.pdf). Uses a conductivity sensor and computer. Ours reacts mechanically to force and time.
- [US 11,866,158, narrow deflector ahead of an amphibian wheel](https://ipiq.io/patents/2972280). Lifts or deflects water ahead of a wheel. We have no deflector.
- [US 4,516,124, wheel-position warning system](https://patentimages.storage.googleapis.com/a0/cf/15/5e72524c9f7297/US4516124.pdf). Warns the pilot; it does not release the gear.

## INV-W12: Replaceable hull edge rail for spray, rinsing, docking and tie-down

**Problem.** P5 and P6. Spray strips, rinse pipes, fenders, drains and tie-down points are usually separate parts at the same damaged hull edge.

**How it works.**

A continuous rail made from short sections bolts along the outer edge of the hull bottom. Its lower lip throws spray outward and down. A tough outer strip protects the hull from docks, ropes and beaches. Inside are two sealed passages: one supplies fresh water to small nozzles aimed at the hull side, wheel well and landing-gear door; the other carries wires or drains trapped water.

Bolts pass through sealed sleeves outside the hull skin or into blind hard points, so a torn rail does not make a hole. Each section overlaps the next in the water-flow direction. Slots allow heat movement and repair. A breakaway bolt pattern protects the hull if a rail catches on a dock. Lift, towing and tie-down rings sit only at marked frame positions and have a direct load path; the thin spray lip carries none of those loads.

Section shapes change along the hull. The front has the widest lip to protect the propeller, the step area allows air to enter, and the rear is smooth. Different lip inserts can be tested or changed after a damage inspection without moving the pipe passage. Before takeoff the nozzles are shut and drained to avoid ice or loose water. After landing, zones rinse in order from top to bottom using a small pump and stored, dockside or fuel-cell water.

The rail may carry a soft fender that is removed before flight. Quick-release sockets can hold rope guides or position lights. A coloured layer appears when the wear strip has reached its limit. Every section is checked for lift caused by air and water flow, not only for spray.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Lip width beyond the hull edge | 15 to 120 | mm | Range for tow tests on a hull about 3 m wide |
| Lip angle downward | 0 to 90 | degrees | Covers flat to vertical strips |
| Section length | 0.3 to 1.5 | m | Fits common printers and limits repair area |
| Rinse nozzle spacing | 0.1 to 0.5 | m | To be set by surface wetting tests |
| Rinse pressure | 100 to 500 | kPa | Low enough for simple pipes; estimate |
| Wear strip thickness | 2 to 10 | mm | Local impact and beaching allowance |

**Variations.**

- Printed thermoplastic, aluminium, rubber or fibre composite
- Continuous, broken, stepped or saw-tooth spray lip
- Water passage printed inside or a separate pipe clipped in
- Nozzles aimed upward, downward or into wheel wells
- Lip that folds in flight or bends under high load
- Front hull only, whole edge or wing floats
- Lights, load sensors or water-level sensors in the second passage
- Bolts, wedges, dovetails or magnetic trial attachments
- Rail filled with foam for extra lift
- Same rail for fast boats and hovercraft

**Why it may be better.** Combines five edge parts and allows low-cost spray tests. Damage stays in a replaceable section.

**How to test it.** Digital: compare splash shapes and air drag for five lips. Physical: fit strips to a powered 1:8 hull, record wet propeller area on paper, then run the rinse nozzles.

**Closest earlier work found.**

- [US 5,706,751, external boat rail with spray channel](https://patents.google.com/patent/US5706751). A bonded boat rail that directs spray. No built-in fresh-water rinse or aircraft load limits were described.
- [NACA TN 482, spray strips on a flying-boat hull](https://ntrs.nasa.gov/citations/19930081381). Shape tests only.
- [US 2,953,143, fixed ship washdown nozzles](https://patents.google.com/patent/US2953143). Ship nozzles using seawater, not a removable aircraft hull edge.

## INV-W13: Zone-by-zone salt rinse that stops from runoff readings

**Problem.** P6. Too little rinse water leaves salt in joints and engines. Too much is hard to carry to remote places.

**How it works.**

The aircraft is divided into rinse zones: hull edge, wheel wells, ramp gallery, flap tracks, tail and engine outside surfaces. Each zone has a small nozzle set and a shaped low point where runoff collects for a moment before draining. A simple probe there reads electrical conductivity and temperature. Salt water conducts well and fresh water poorly, so a falling reading shows salt leaving that zone.

The controller first measures the incoming water. It sends a short pulse, waits for dripping, reads the runoff, and repeats. A zone finishes when the reading stays within a set difference of the incoming water for several pulses. A second test after a wait finds salt creeping out of joints. If the reading rises again, the zone gets another pulse. If it never falls, the controller reports a blocked drain, bad nozzle or trapped seawater.

The program estimates removed salt from water volume and conductivity. It uses that history, waves, spray, landing count and days since the last rinse to choose which zones get limited water first. Wheel wells and joints may be more important than smooth skin. The final clean runoff can be saved for the first rinse of the dirtiest zone next time, but not for engines or drinking.

Water can come from a dock, rain tank, desalinator or later fuel cell. Fuel-cell water is treated and checked before use. Nine kilograms of water form for each kilogram of hydrogen used. The engine core follows only its maker's approved wash steps; this controller does not invent a new engine procedure. Rinsing with propellers turning requires a separate safety study.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Water for each zone pulse | 0.2 to 5 | litres | From small well to hull side |
| Wait between pulses | 10 to 120 | s | Allows runoff and joint drainage |
| Clean limit above incoming water | 0.05 to 1.0 | mS/cm | Fresh water is much lower than seawater at roughly 50 mS/cm |
| Stable pulses needed | 2 to 5 | pulses | Avoids one false clean reading |
| Final recheck delay | 5 to 60 | minutes | Finds trapped salt |
| Total water target | 20 to 200 | litres per aircraft | Design range to test; not yet measured |

**Variations.**

- Fixed probes, one movable probe or test strips
- Conductivity, chloride sensor, weight of salt residue or a combination
- Pulses, mist, steam-free warm water or air blast between pulses
- Hand hose guided by an app instead of fixed nozzles
- Water source from fuel cells, rain, dock or desalination
- Limit based on salt left, runoff trend or joint corrosion sensor
- Clean runoff stored and used in stages
- Robot or drone moves the spray head
- Fleet records learn which joints hold salt
- Use on boats, vehicles and offshore equipment

**Why it may be better.** Uses scarce water where the salt is. It also proves that a rinse worked instead of only recording that it happened.

**How to test it.** Digital: simulate three rinse rules with noisy sensor data. Physical: apply measured salt to four metal joint samples, rinse by time or by reading, and compare water used and salt left.

**Closest earlier work found.**

- [US 7,849,878 family, wash completion from conductivity](https://patents.justia.com/patent/20100147330). Senses rinse completion in a drain line, mainly for gas turbine compressors. Claims were seen only in excerpts.
- [US 7,459,092, aircraft rinse station](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7459092). Ground station for the whole aircraft; no carried zone map was described in the excerpt.
- [Pratt & Whitney Canada advice on daily desalination washes](https://www.rtx.com/prattwhitney/blogs/airtime/2017/03/31/desalination-washes---keep-your-engine-salt-free). Engine washing by procedure, not a whole-aircraft salt balance.

## INV-W14: Hull joints with a vacuum groove for factory tests and leak watching

**Problem.** P3 and P8. A hull made from many printed sections has many joints. Filling the whole hull with water finds leaks late and slowly.

**How it works.**

Neighbouring hull sections meet at wide bolted flanges with two seal lines. Shallow grooves on the two parts face each other between those seals. When the joint closes, they form a ring-shaped passage. Bolts lie outside the passage, or pass through sealed sleeves. A small port sits at a high, reachable point and another at the lowest point.

In the factory a hand or electric pump lowers the pressure in the passage. A flow meter, pressure change or both show whether the joint is tight. The flange has walls that divide the ring into short zones. Each zone has its own code, so the worker knows which metre of joint leaks before the next section covers it. The same test follows shipping, repair and hard landings. A coloured liquid can then be drawn from outside to show the exact leak without filling the hull.

In service the passages connect through small flow limiters to one manifold. A low-power pump runs during checks or continuously. It watches flow, not permanently trapped pressure. A water trap at the low port shows whether seawater or only air entered. Comparing flow with outside water depth helps tell an outer-seal leak from an inner-seal leak. After testing, dry air can flush the groove to prevent corrosion.

If vacuum equipment fails, the double seals remain passive barriers. The groove must not weaken the bolt line or become a crack starter. It stays outside the main metal load path, with smooth corners and an allowance for damage. Cracks away from joints need normal inspection; this method finds leaks at joints and is not a complete structure monitor.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Groove width | 3 to 15 | mm | Large enough to clear printing roughness |
| Groove depth across both parts | 2 to 10 | mm | Air flow and drying |
| Vacuum below outside pressure | 5 to 50 | kPa | Useful test signal without high seal load |
| Zone length | 0.3 to 3 | m | Fault location against number of ports |
| Test time per zone | 5 to 120 | s | Starting shop target |
| Alarm flow | 0.5 to 50 | standard cm3/min per metre | To be set from joints with known small leaks |

**Variations.**

- Two gaskets, two sealant beads, or one of each
- Groove in one part, both parts or a separate spacer
- Pressure instead of vacuum, with a safe low limit
- Air, helium or coloured liquid for location
- Hand gauge in the factory or built-in electronic flow meters
- Short zones or one ring with timed opening of ports
- Plastic, composite or metal flanges
- Joint on hull, float, fuel tank, wheel tub or battery box
- Groove used later to inject repair sealant
- Robot connects to coded ports and stores results

**Why it may be better.** Each joint can be passed before the next is built. No test pool or full hull of water is needed.

**How to test it.** Digital: sum flow through known hole sizes. Physical: print four flanged boxes, make leaks from 0.05 to 0.5 mm, and compare vacuum results with a bubble test.

**Closest earlier work found.**

- [EP 2,994,737, pressure cavity made inside a printed part](https://data.epo.org/publication-server/rest/v1.2/patents/EP2994737NWB1/document.html). Needs a sealed cavity built into the monitored part. Our groove exists only after two parts are joined and is open to a pump.
- [CN 121573201 A, hull section fixture with water test pool](https://patents.google.com/patent/CN121573201A/en). Tests a section in water on one fixture. Ours tests each joint with vacuum and no pool.
- [US 6,299,216, two-seal pipe joint with test port](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6299216). Pipe joint only; no hull location map or in-service water use.

## INV-W15: Waves measured from the aircraft's own motion before takeoff

**Problem.** P5 and P6. A remote bay may have no wave report, and judging small steep waves from a cockpit is difficult.

**How it works.**

A stopped or slowly taxiing flying boat moves differently in short, long, head-on and side waves. The aircraft already has motion sensors. Before takeoff, the crew holds a steady direction for a short time, then makes one or more gentle turns. The program records rise, pitch, roll and acceleration, together with heading, slow speed, weight, balance and wind.

A computer model or water test gives the aircraft's response to known waves. The program searches for the wave height, period and direction that best explain the motions in all recorded headings. Turning removes some uncertainty that a stopped aircraft cannot resolve. A boat wake, gust or grounded hull shows as poor agreement, so the program asks for more time or refuses to estimate.

Next it checks possible takeoff headings. For each, it combines crosswind, wave meeting angle, expected hull impacts, spray, room to stop and engine-failure limits. It marks headings as acceptable, caution or no-go. The display shows the reasons and uncertainty, not one hidden score. The pilot makes the decision and enters local obstacles and boats.

After takeoff, measured vertical loads and spray warnings are compared with the forecast. This improves that aircraft type's response table, but the approved limits do not change by themselves. With consent, a removed-location summary may help other crews.

The method can also run at a mooring to warn that waves are growing. It cannot see a new swell outside the bay, so forecasts, observation and a landing survey remain necessary. For the first tests, a separate wave buoy gives the correct answer.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Recording time at one heading | 45 to 300 | s | Several waves of common harbour periods |
| Number of headings | 2 to 6 | headings | Direction accuracy against taxi time |
| Heading change | 30 to 120 | degrees | Changes the hull response clearly |
| Slow speed | 0 to 4 | m/s | Below planing |
| Sensor rate | 5 to 50 | samples per second | Waves and hull motions; impact sensors need faster rates |
| Wave period searched | 1.5 to 15 | s | Wind chop to long swell; small hull response may limit it |

**Variations.**

- Moored, drifting, taxiing or towed measurement
- Phone-grade sensor, aircraft reference system or several hull sensors
- Physics model, lookup table or learned model with uncertainty
- Camera, sonar or water pressure added to motion
- Advice for takeoff, landing return, loading or anchoring
- One aircraft or several exchanging measurements
- Pilot advice only or limits passed to an autopilot
- Different response tables for each weight and balance
- Small robot boat used as a second wave sensor
- Same method for wing-in-ground craft and fast boats

**Why it may be better.** Uses sensors already on board and gives waves where the aircraft is. It states when the answer is uncertain.

**How to test it.** Digital: use an open wave-motion solver to make fake recordings and recover the known waves. Physical: turn a 1:10 hull in waves beside a cheap wave buoy.

**Closest earlier work found.**

- [Estimating waves from measured ship responses](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10575935/). Ship method. It does not decide a flying-boat takeoff heading or use slow taxi turns.
- [US 10,611,495, sea state estimation](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10611495). The excerpt describes scanning a moving object with sensors and comparing its behaviour with a database.
- [US 11,668,813, wave height from airborne radar](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11668813). Uses airborne radar before landing.

## INV-W16: Stern-first beaching with boom legs and a bow anchor line

**Problem.** P3, P5 and P7. A cargo aircraft at a beach must stay straight and level as cargo moves and the tide changes.

**How it works.**

The aircraft drops a bow anchor offshore, then moves backward toward the beach on that line using low reverse thrust, docking jets or a shore rope. The propellers are stopped before anyone approaches. The bow line keeps the nose into waves, while two stern lines form a triangle and stop sideways swing.

Two folding legs drop from the undersides of the tail booms, outside the ramp and behind the hull. Wide feet rest on the seabed or sand. The legs share the stern load with the water; they are not used to lift the whole aircraft. A screw or hydraulic jack keeps each foot at a chosen force. Swivelling pads and spikes resist slope and sliding. A breakaway link protects the boom if the aircraft surges.

The ramp then reaches the beach. As cargo leaves, the stern rises and the feet would lift; the jacks extend to follow. As cargo arrives, they take a limited share of the added weight. If force rises too fast, one foot slips, or roll exceeds a limit, loading stops and the bow winch pulls the aircraft toward deeper water.

A small program compares tide, slope, draft, item weight and leg travel before arrival. It gives a leave-by time while the hull can still float free. During the stay, foot force and distance from the bottom replace the forecast with real readings. The final sequence is crew aboard, cargo secured, ramp and inner door sealed, legs raised, stern lines cast off, then bow line recovered.

The same legs stop tail tipping on runways and can support a crane load. A soft keel strip protects the hull but is not a substitute for checking stones and surf.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Leg reach below boom fittings | 2.3 to 5.0 | m | Concept boom height plus water depth and slope |
| Force kept on each foot | 0.5 to 12 | kN | Low hold-down force to loading support; boom limit not checked |
| Foot area | 0.05 to 0.5 | m2 | Limits sinking in sand |
| Beach slope | 1 to 10 | degrees | Practical range to study |
| Significant wave height limit | 0 to 0.4 | m | Judgement for early trials |
| Bow line angle spread to stern lines | 30 to 75 | degrees | Resists sideways swing |

**Variations.**

- Legs on booms, nacelles, hull end or ramp
- Screw, hand hydraulic, electric or gas-spring extension
- Wide feet, balloons, wheels, skids or screw anchors
- Two legs, four legs or one central leg
- Bow anchor, moored buoy, boat or shore winch
- Aircraft floats, sits on its keel or stands partly on wheels
- Leg locks at a length or holds a steady force
- Tide timer on paper, phone or aircraft computer
- Legs share fittings with loading floats and crane pulleys
- Bow-first version with a front door

**Why it may be better.** Needs no dock, crane or shore vehicle. The bow line provides a quick way to leave if surf grows.

**How to test it.** Digital: calculate foot force through one tide and loading cycle. Physical: use a 1:10 hull in a sloping tray, add waves, move weights and measure foot forces.

**Closest earlier work found.**

- [US 2,411,382, docking a flying boat with winches and buoys](https://patents.google.com/patent/US2411382). Uses shore winches and a floating dock. Ours needs no shore equipment.
- [US 4,792,130, adjustable boat support](https://patents.google.com/patent/US4792130). Separate ground stand against a boat hull; not attached to tail booms.
- [US 2,425,498, Budd, 1947, ramp and brace that steady an aircraft during loading](https://patentimages.storage.googleapis.com/fb/db/6d/0b3500c22febd3/US2425498.pdf). Land aircraft only. Its ramp is pushed down against the ground.

## Notice

These ideas were drafted by AI systems and no person has checked them yet. This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
