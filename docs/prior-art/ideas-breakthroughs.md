# Shorter disclosures: ideas from the breakthrough think tank

| | |
|---|---|
| Disclosure number and version | IDEAS-BREAKTHROUGHS, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by AI systems |
| Written | 2026-12-30 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Hydrogen aircraft, flying boats, fuel cells, turboprops, thermal management |
| Search words | hydrogen aircraft, liquid hydrogen tank, fuel cell, boil-off, cathode exhaust inerting, flying boat step, radiator exhaust, superconducting motor, turboprop, water ballast |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

These 38 ideas came up while collecting the [breakthrough roster](../../data/breakthroughs/roster.md). We did not find them published, but most were not searched for closely, so some may be older than this page. Card numbers such as HS-001 refer to that roster. Every number is an estimate, and nothing here has been tested.

## BRK-01: Tank, foam and pod skin as one sandwich structure

The cold metal vessel is the inner face, the 80 mm insulating foam is a shear core, and the pod skin is the outer face. The whole pod then works as one thick sandwich beam, with no separate pod frames. This could remove most of the 85 kg pod skin and the 25 kg pylon structure. The foam would have to carry shear while it has a 280 K temperature difference across it, which is the main risk.

Settings (est): foam of 38 to 80 kg/m3, with walls or pins of glass fibre through it at 50 to 150 mm spacing to carry shear, and a soft layer 2 to 5 mm thick at the cold wall. Variations: balsa or polyimide foam core, bonded tiles with shear pins, or shear carried only at the two mounting rings.

## BRK-02: Pod frame as a permanent stretcher for a thin balloon tank

A 0.3 to 0.4 mm stainless balloon tank (HS-001) hangs in the pod frame, which keeps it in light lengthwise tension through its two mounting rings. The tank therefore does not collapse when its pressure is low during maintenance or storage. Atlas used a separate ground stretcher; here the stretcher would be the flight structure itself.

## BRK-03: Fibre-metal laminate tank wall

Thin aluminium-lithium foils alternate with glass-epoxy plies, like GLARE. The fibres bridge cracks in the metal and slow their growth, while the metal layers block hydrogen. A 0.8 to 1.0 mm wall might leak before it bursts and need no liner.

## BRK-04: Lower the tank pressure before landing so the island stop needs no venting

In the last half hour of the outbound cruise, lower the economiser set point (HF-008) from 2 to 1.2 bar. The fuel cells burn the roughly 21 kg of gas this boils off (our sum for 410 kg of liquid), so nothing is lost. The liquid lands near 21 K, which doubles the closed hold on the island compared with arriving at 2 bar: 44 against 22 kJ/kg of heat margin, about 2.5 h against 1.3 h at 1,964 W (est). It could remove the 2-hour island limit in AP-026 without new hardware.

Settings (est): start 20 to 60 minutes before landing, end between 1.05 and 1.4 bar, preferably 1.2. Variations: draw gas with the engines, a compressor or an electric heater instead of fuel cells; spray liquid through the gas space while the pressure falls; stop early if the liquid level swells.

## BRK-05: Pistonless pump that feeds itself with its own hydrogen

For H1, push the pump chambers (HF-026) with warm hydrogen gas taken from the engine's own vaporiser downstream, at delivery pressure, instead of helium. Then send the high-pressure gas left in each chamber to the burners rather than venting it. The pushing gas would be about 3.6 g/s, about 5% of take-off fuel flow (our sum), all of it burned. That gives a hydrogen pump with no helium and no fast-spinning parts.

## BRK-06: Emergency dump of liquid hydrogen before a forced water landing

Dump the remaining liquid through a warmed mast (HF-011) in the minutes before a forced landing. The aim is a lower fire risk on impact, not a lower landing weight, because the hydrogen weighs little (821 kg in all for F2). The warmed gas rises away from the aircraft.

## BRK-07: Warm the cold hydrogen by mixing it into the fuel cell's recirculated anode gas

Inject cold hydrogen into the warm gas that the fuel cell already pumps round its anode loop, using an ejector, so that no heat exchanger wall ever touches 20 K. Weakness: the recirculated anode gas carries water vapour, which would freeze. It would work only with a drying step or with partly warmed hydrogen.

## BRK-08: Tank boil-off keeps a hot-cell stack warm during the island stop

During a stop of up to about two hours, burn or use the 16 kg/h of tank boil-off (AP-026) in the stack at low power, or in a small catalytic heater. That keeps a phosphoric-acid hot-cell stack above about 120 C, so no water condenses and no acid washes out (the problem in FS-020). The boil-off would otherwise be vented or used only for ground power.

Settings (est): hold the stack at 100 to 140 C, preferably 120. Variations: feed the gas to one module in turn, to a catalytic heater in the coolant, or to both.

## BRK-09: Store fuel-cell product water on board to flush salt after each water takeoff

Collect a few kilograms of the pure water the cells make (about 1,190 kg/h at full power, est) and keep it in a small tank. After each water takeoff or landing, or when a salt sensor trips, run a short cathode flush and high-current rinse with it, so sodium is swapped back out of the ionomer before it builds up.

## BRK-10: Sacrificial sodium-trap layer on the air side of the cell

A thin, replaceable acid ion-exchange layer, either in the air filter or as the first layer of the cathode gas diffusion layer, that captures sodium ions before they reach the catalyst ionomer. It would be regenerated with acid or replaced at maintenance.

## BRK-11: Liquid hydrogen pump that drives the ejector

A small pump raises the pressure of the liquid hydrogen before it is warmed. Pumping a liquid takes very little work compared with compressing a gas. The warmed gas then reaches the ejector of FB-014 at several bar, so a low-pressure foam tank like AP-026's could feed a passive ejector with no blower and no gas compressor.

## BRK-12: Use the ground boil-off to keep the hot stacks warm on the island

On the ground AP-026's tank boils off about 16 kg/h, which holds about 530 kW of fuel energy (our sums, at 120 MJ/kg). Running one module at low power on that gas would keep the 160 C stacks above 100 C between flights, so FB-029's warm-up of 14 to 48 minutes is not needed. It would also supply ground power, and less gas would be vented.

## BRK-13: Let the hydrogen absorb the compression heat of a low-temperature stack

At full power, warming F1/F2-size hydrogen flow to room temperature absorbs about 166 kW (our sums), and cooling 2.3 kg/s of compressed air from about 150 C to 80 C needs about 160 kW. A hydrogen-cooled charge-air cooler, with an intermediate loop (TM-021), could replace the ram-air charge-air cooler. It competes with using the same cold for motors and inverters.

## BRK-14: Fill the pod and nacelle gaps with oxygen-poor cathode exhaust

One module run with only 1.2 times the oxygen it uses makes exhaust with about 4% oxygen by volume once dry (our sums). That may be below the oxygen level that hydrogen needs to burn (about 5%; check). The exhaust could sweep the space between the tank and the pod skin and the fuel cell bays, so a hydrogen leak cannot catch fire there.

Settings (est): keep oxygen between 1 and 5% by volume, preferably below 4%, dry the gas to a dew point below the coldest surface it meets, and hold the space 50 to 500 Pa above outside air. Variations: exhaust from all modules, a catalytic burner that uses up the last oxygen, or a mixture with nitrogen from a membrane.

## BRK-15: Liquid oxygen for the takeoff boost

FB-010 could store its 20 to 35 kg of oxygen as a liquid in a small vacuum flask instead of a high-pressure bottle. The vessel would be lighter, but oxygen boils off and the flask must be filled before each flight.

## BRK-16: Electrochemical hydrogen pump in the anode loop

A proton-exchange membrane pump moves only hydrogen and leaves nitrogen behind. Used for recirculation, it would remove the nitrogen that builds up in the loop, so no hydrogen-wasting purges (FB-018) are needed.

## BRK-17: Hydrogen fuel cools the engine oil and gearbox on the hydrogen turboprop (H1)

Each H1 engine's hydrogen flow in cruise is about 0.022 kg/s (our sum). Warming it to 300 K absorbs about 98 kW, two to four times the estimated oil heat of 21 to 42 kW per engine. A helium middle loop (TM-021) keeps the oil from congealing on cold walls. A small air cooler stays for descent. This removes most of the air-oil cooler and its scoop, about 0.5 to 1.5% of drag (est), worth roughly 17 to 60 kg of cargo.

Settings (est): oil held above 40 C at the cold wall by mixing warm oil back in. Variations: helium, nitrogen or fuel-wetted double walls between oil and hydrogen; a wax heat store for descent.

## BRK-18: Wet compression of the fuel cell cathode air with product water

Fine droplets of recovered product water are sprayed into the cathode air compressor. They evaporate as the air heats during compression, so compression runs closer to constant temperature and takes less work. Our sum puts the F2 compressor at about 440 kW at full power (pressure ratio 4 from 5,400 m, 75% efficient, est). A 5 to 15% cut (est) would be worth 1 to 3 points of net efficiency, roughly 25 to 70 kg of cargo. Risks are droplet erosion of the impeller, freezing and water purity.

## BRK-19: Cooling inlets closed during the water run

For the 30 to 60 s of the water run, bow spray is heaviest just when heat peaks. The air inlets close and the heat goes to the hull panel (TM-014), the sea-water scoop (TM-015) or stored water. The inlets reopen once the spray clears, after the hump. This keeps salt out of the radiator cores (TM-034).

## BRK-20: Cargo hold chilled by the hydrogen's cold for perishable cargo

A small helium or glycol loop from the hydrogen warmer holds an insulated part of the hold at 2 to 8 C, for food or vaccines going to the Galapagos. A few kW are needed, against about 94 kW of hydrogen cooling in cruise (our sum).

## BRK-21: Warm radiator or cathode exhaust air sent to ventilate the hull step

Exhaust air from the radiator duct or the fuel cells is piped to the step face, where it breaks the suction behind the step during the takeoff run, as ventilation air does.

Settings (est): 0.1 to 1 kg/s at 50 to 500 Pa above outside air, from takeoff power to about 60% of lift-off speed. Variations: slots along the step face, holes in the rear hull, or side ducts with flaps that close in flight.

## BRK-22: Sea-water evaporative cooling through a water-repelling membrane while taxiing

Hot coolant warms sea water on one side of a water-repelling porous membrane, the way membrane distillation works. Vapour passes through and leaves, and the salt stays behind and is flushed away. Each kg of sea water evaporated takes about 2.3 MJ, so the aircraft could cool without fans or a store of fresh water while it taxis on the sea.

## BRK-23: Radiator exhaust released into the wake of the pod or booms

A radiator duct takes in the slow boundary-layer air near the aft pod or boom and releases its heated, faster air into the wake. This fills the wake and lowers the net drag of body and radiator together, a heat-driven form of boundary-layer ingestion.

## BRK-24: One 160 C coolant loop for fuel cells, motors and inverters

Run the motors and inverters on the breakthrough fuel cells' 160 C loop, so the low-temperature radiator and its pump go away. Motor and inverter losses are about 115 kW (est). Rejecting them at 160 C needs about 0.28 of the radiator conductance a 70 C loop needs on a 35 C day (our sum). This needs windings rated 250 to 300 C (EM-015), magnets good to 200 to 250 C (EM-002) and SiC chips above today's 175 C ratings. It is likely a small net gain, about -10 to +25 kg (est), because copper loss rises 30 to 40%.

Settings (est): coolant between 140 and 170 C, motors last in the loop. Variations: motors only, inverters on a separate cooler branch, or both on the return line.

## BRK-25: Stored cold for a safe landing after a superconducting motor's cooling fails

A block of frozen nitrogen or neon inside the motor's cold box absorbs heat after the cryocooler or the hydrogen cold supply fails. That keeps the rotor superconducting, or keeps its trapped field from decaying, long enough to land. Size it from the cold-zone heat leak and the time to the nearest water or runway.

## BRK-26: Motor holds the propeller still, or turns it at a few rpm, on water

A permanent-magnet motor under field-oriented control gives torque at zero speed. On water it can hold the propeller still against the wind while crew work near it, then turn it slowly at fine pitch for walking-pace manoeuvring, without running a turbine. That could cut salt ingestion and docking risk for F1 to F3.

## BRK-27: Structural laminated busbar

A flat aluminium busbar for the plus and minus poles, insulated and bonded into the wing's front spar or a boom stiffener, so the conductor also carries bending load. This could save part of the cable weight and part of the structure weight at once, and the go and return conductors would lie flat together, which also cuts lightning pickup (EN-032).

## BRK-28: Pressurised cable duct filled with dried fuel cell exhaust

Combine EN-007 and EN-038. The sealed duct that keeps high-voltage cables at about 100 kPa is filled with dried, oxygen-poor fuel cell exhaust (below about 10.5% oxygen) instead of bottled nitrogen. The same gas then keeps partial discharge away and makes the space inert along the route where hydrogen pipes run near cables.

## BRK-29: Para-to-ortho conversion catalyst in the engine's first hydrogen heat exchanger

Coat the cold end of the first hydrogen heat exchanger on a hydrogen turboprop with a para-ortho catalyst, such as the hydrous iron oxide used in liquefiers. While the fuel warms from 20 K, cold para-hydrogen then turns back into its ortho form. That absorbs up to roughly 0.5 MJ/kg more heat (est, from the rotational energy gap of about 170 K per molecule), which is about as much as boiling the liquid. The extra cold would go to oil cooling (TP-015), turbine cooling air (TP-014) or intercooling (TP-013).

## BRK-30: Start and ground idle on the tank's own boil-off gas

Light the H1 engines on gaseous hydrogen taken from the tank's vapour space (ullage), then switch to pumped and exhaust-warmed liquid once the exhaust is hot. AP-026's foam tank boils off about 16 kg/h on the ground. The same gas could also run a ground idle or ground power during the island stop, which would stretch the stop beyond about two hours without wasting hydrogen. The flow is single-phase from the first second, so no electric vaporiser is needed for starting.

## BRK-31: Liquid hydrogen as the cold side of a closed bottoming cycle on turboprop exhaust

A closed cycle, such as supercritical CO2 or a helium Brayton loop, takes heat from the turboprop exhaust after the power turbine and rejects it into the incoming cryogenic hydrogen instead of into ram air. A very cold sink raises the bottoming cycle's efficiency and removes the drag of an air cooler. The rejected heat then also warms the fuel, which returns it to the main cycle.

## BRK-32: Fuel-cell radiator exhaust blown out of the pod tail to fill its wake

Duct part of F2's roughly 1,900 kW of radiator air out through the tail of the hydrogen pod. The warm jet would fill the pod's wake, which lowers its pressure drag, and would recover some radiator thrust (the Meredith effect) in the same place.

## BRK-33: Boundary-layer-ingesting electric fan on the tail of the hydrogen pod

A small electric fan at the pod's tail cone (F2 and F3) would swallow the pod's slow boundary layer, using the published tail-cone fan principle (NASA STARC-ABL, the CENTRELINE project) on a fuel pod above the wing instead of on a fuselage.

## BRK-34: Sea-water ballast taken on at the island for the empty return leg

A flying boat that has unloaded its cargo pumps a few hundred kilograms of water into a forward tank on the water. This corrects the aft balance that the half-full hydrogen pod causes on the return, and the water is dumped before landing.

Settings (est): 100 to 800 kg, forward of the balance point by 3 to 7 m. The pilot can drop it in under 10 seconds. Variations: fresh water, two side tanks that also correct roll, or taking on only what the balance sum asks for.

## BRK-35: Water landing timed to a predicted calm period between wave groups

Use the onboard wave radar (WAT-038) or a buoy (WAT-036) to predict the short calm periods between wave groups, and time the touchdown for one, to lower the real slam loads that AP-020 found far above the rule value in short waves.

## BRK-36: Fin sized for losing half of one side's thrust, with two independent motors per propeller

In the fuel-cell versions, each propeller would be driven by two independent motor halves and inverters (EM-023), so that a single fault halves one side's thrust instead of removing it. The fin and rudder, sized by engine failure at minimum control speed, could then be smaller.

Settings (est): each half gives 50 to 70% of full power for at least 5 minutes. Variations: two motors on one gearbox, two windings on one rotor with a wall between them, or three or four thirds and quarters.

## BRK-37: Radiator exhaust air as the ventilation flow for hydrogen compartments

Route the warm exhaust from the fuel cell radiators (thermal cards TM-009 to TM-011) through the fuel cell bays and the pod fairing before it leaves the aircraft. That air flow is already paid for in cooling drag. It is about 1,900 kW of heat at full power, so its flow is far larger than the 0.14 to 1.4 kg/s that SC-006 needs. Its warmth also helps leaked hydrogen rise toward the top outlets. The cost of SC-006's separate ram-air ventilation (2 to 21 kg of cargo, our estimate) would then disappear. Risks: the radiator air may carry hydrogen past hot parts, and when the radiators are throttled at low power, ventilation drops with them.

Settings (est): draw air across the hydrogen spaces before it reaches the radiator as a safer order, with sensors that close the path above 1% hydrogen. Variations: air after the radiator, a fan at low speed, or outlets at the highest point of each bay.

## BRK-38: Lockheed's 1981 crash-fire calculation redone for a pod above the wing

NASA CR-165525 assumed tanks inside the fuselage. Redoing its spill, rise and burn-out calculation for a pod above and behind the wing would show whether the rising plume moves away from the cabin exits or collects under the wing and pod, where a partly confined cloud could explode. The same calculation would set where the pod goes and which side the exits are on.

## Notice

These ideas were drafted by AI systems and no person has checked them yet. This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
