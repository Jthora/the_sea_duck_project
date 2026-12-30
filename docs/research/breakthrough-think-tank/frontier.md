# Twenty unsolved problems behind the breakthroughs

*Finished 2026-12-30 01:34 CST. Drafted by AI, not yet checked by a person. Later corrections are in [decisions](../../decisions.md).*

A breakthrough is a specific thing that nobody can do yet. This page names twenty that would help the Sea Duck. For each one it explains the physics that makes it possible, the obstacle, some ways past it, and the test that would settle it.

The numbers come from [frontier_sums.py](frontier_sums.py), from the cards named in each heading, or from textbook physics. They are first estimates. The ways past each obstacle are candidates for study, and several may fail. The cards hold the sources, and many of those were known only from search summaries. Cargo figures are for the 17-tonne aircraft. They overlap, so do not add them together.

| | Problem | What must be discovered or shown |
|---|---|---|
| [1](#1-a-carbon-tank-that-stays-tight-at--253-c) | Carbon hydrogen tank | A wall whose cracks never join up, over thousands of fills |
| [2](#2-foam-that-survives-cold-and-keeps-air-out) | Tank foam | Foam that stretches with the metal and never draws in air |
| [3](#3-a-sealed-stop-on-the-island) | Two-hour island limit | How to stop warm hydrogen layering at the surface |
| [4](#4-aluminium-plates-that-release-almost-no-metal) | Lighter fuel cells | A coating with no pinholes, or one that heals them |
| [5](#5-an-efficient-cell-at-160-c) | Hot fuel cells | A fixed acid that leaves platinum free |
| [6](#6-platinum-alloy-that-keeps-its-partner-metal) | Longer-lived catalyst | Ordered atoms in particles small enough to be useful |
| [7](#7-cells-cooled-by-boiling-water) | Cells without coolant channels | Even water delivery to every cell |
| [8](#8-breathing-at-5400-m) | Air supply at height | A turbine that tolerates wet, cold exhaust |
| [9](#9-removing-heat-with-little-drag) | Cooling drag | Fine passages that stay clear of salt |
| [10](#10-getting-heat-out-of-a-12-kwkg-motor) | Light motors | Coolant that touches the copper, safely |
| [11](#11-a-superconducting-stator) | Superconducting motors | Wire with very small losses in a changing field |
| [12](#12-high-voltage-in-thin-air) | High-voltage wiring | Insulation with no gas-filled voids after years of use |
| [13](#13-shared-power-that-cannot-fail-all-at-once) | Shared power | Proof that no single cause removes two sections |
| [14](#14-burning-hydrogen-without-flashback) | Hydrogen turboprop | A burner a flame cannot climb back into |
| [15](#15-a-small-turboprop-that-wastes-less) | Lower fuel burn | A small compressor nearly as efficient as a large one |
| [16](#16-getting-water-back-from-the-exhaust) | Steam-injected engine | A condenser with little weight and drag |
| [17](#17-smooth-airflow-after-a-salt-water-takeoff) | Low-drag wing | A leading edge that sheds sea drops |
| [18](#18-a-hull-step-that-disappears-in-flight) | Low-drag hull | Air to the step on water, no ledge in flight |
| [19](#19-a-hydrogen-crash-people-can-walk-away-from) | Crash safety | Whether escaping gas can collect and explode |
| [20](#20-the-same-part-from-a-hundred-printers) | Printed structure | A way to make many printers behave as one |

## Hydrogen tank

### 1. A carbon tank that stays tight at -253 °C
*Cards HS-005, HS-006, HS-008, HS-009. Worth 85 to 125 kg.*

**Why it can work.** Carbon fibre hardly shrinks when cold, but the resin around it wants to shrink a lot. Each layer is therefore stretched sideways by about 0.65% by its neighbours (est). A crack opens only if the stretched layer holds enough energy to feed it, and that energy falls with layer thickness. An ordinary 0.13 mm layer holds about 108 J/m², close to the roughly 100 J/m² that a cold resin crack needs (est). A 0.05 mm layer holds about 42, so cracks should not start.

**What nobody can do yet.** We found no public proof that such a wall stays tight through thousands of fills. One crack does no harm. Cracks in neighbouring layers that touch make a path for hydrogen.

**Ways past it.** Use very thin layers throughout. Or put them only on the inside, where a leak path must begin. A resin toughened for cold would raise the energy a crack needs. A thin metal foil between layers would stretch across a crack and block it. Different ply angles would shrink the area where cracks can cross.

**The deciding test.** *Free:* predict the temperature at which published thin and thick laminates first crack, before reading the answers. *Later:* chill small tubes 1,000 times and measure the leak. **Drop it if** the leak grows with each cycle and does not level off.

### 2. Foam that survives cold and keeps air out
*Cards HS-018, HS-019, HS-020. Reinforcing costs 5 to 25 kg of cargo, and our whole tank design depends on it.*

**Why it can work.** Foam insulates because gas trapped in tiny cells carries little heat. Our tank uses 80 mm of it and needs no vacuum shell.

**What nobody can do yet.** We found no foam shown to last thousands of flights at sea. It shrinks more than the metal beneath it and is stretched about 0.6% at its coldest face on every fill (est). Any crack also pulls in air. The air turns liquid against the cold wall, more follows, and it becomes gas again when the tank warms, lifting the foam off.

**Ways past it.** Cut the foam into tiles with soft joints, so the shrinkage never adds up. Mix in short glass fibres to stop cracks. Put a layer that stays flexible at 20 K between metal and foam. Fill the space at the wall with hydrogen or helium, which do not freeze there, so nothing is drawn in. Seal the outside against salt water.

**The deciding test.** *Free:* calculate the stress in tiles of several sizes, and check the method on published Shuttle foam tests. *Later:* cool a foam panel with liquid nitrogen and spray it with salt water for 1,000 cycles. **Drop it if** heat leak doubles.

### 3. A sealed stop on the island
*Cards HF-007, HF-005, HF-006, HF-012. No gain in cargo. It decides how long a hydrogen aircraft can wait.*

**Why it can work.** A sealed tank cannot boil away. Its heat warms the liquid instead, and the pressure rises. If all the liquid warmed together, a half-full tank would take hours to reach its limit.

**What nobody can do yet.** Keep a still tank from layering. Warm hydrogen floats to the top and sets the pressure while the rest stays cold. Our [layered sum](../../../analysis/AP-032_island-stop/README.md) agreed with NASA's 4.89 m³ tank, and it gives ours only 20 to 60 minutes when half full. We found no measurements for a tank rocking on water.

**Ways past it.** Draw about 5 kg/h of the warm gas from the top and run a fuel cell on it, which carries away the most heat for each kilogram. Lower the pressure before landing, so the tank starts cold. Stir it with a small jet. Lead the warm stream along the wall straight to the outlet. Use vacuum insulation, which weighs about 130 kg more and waits for days.

**The deciding test.** *Free:* predict a published test in which gas was drawn from the top of a still tank. **Drop the gas draw if** pressure keeps climbing with it.

## Fuel cells

### 4. Aluminium plates that release almost no metal
*Cards FS-031, FS-030, FS-029. Worth 115 to 175 kg, part of which the design already assumes.*

**Why it can work.** Metal plates between the cells are a large part of a stack's weight. Aluminium weighs 40% less than titanium for the same thickness. A coating keeps the acid away and carries the current.

**What nobody can do yet.** Make a coating perfect enough. At the usual corrosion target of 1 microampere per cm², aluminium would release about 90 times as many ions in 5,000 hours as the membrane has acid sites, if all of them stayed there. Those ions replace the protons the cell needs. The real target may be 100 times stricter, and one pinhole can eat through the plate.

**Ways past it.** Stack several thin coatings, so that no pinhole passes through all of them. Deposit the last layer one atom at a time, which fills holes that sprayed coatings miss. Roll a titanium foil onto each side. Give the coating an ingredient that forms a plug wherever acid reaches metal. Keep the plate negative enough that aluminium does not dissolve.

**The deciding test.** *Free:* use published ion measurements to work out how much metal a membrane tolerates. *Later:* hold coated samples in warm acid and measure dissolved aluminium. **Drop it if** no coating gets below 0.01 microampere per cm².

### 5. An efficient cell at 160 °C
*Cards FS-018, FS-019, FB-013. Worth up to 127 kg, already assumed in the breakthrough version.*

**Why it can work.** A hot cell is easy to cool and needs no humidifier. Protons hop along a chain of acid groups without water to carry them.

**What nobody can do yet.** Reach 52% efficiency at 160 °C, which needs about 0.72 V from each cell at full power. The acid that carries protons also sticks to the platinum and covers the places where oxygen should react.

**Ways past it.** Fasten the acid groups to a polymer, so they carry protons but cannot lie flat on the metal. Make those groups bulky. Change the platinum's surface so that acid holds on less tightly. Keep a film that dissolves much more oxygen beside each particle. Separate the jobs, with a strongly acid membrane and a nearly acid-free electrode.

**The deciding test.** *Free:* fit a simple voltage model to one published hot cell, then predict a second one. *Later:* a 5 cm² cell on air. **Drop it if** no cell gives 0.7 V at 1 A/cm² by 2033. We lose only about 107 kg without it.

### 6. Platinum alloy that keeps its partner metal
*Cards FS-002, FS-001, FS-035. Worth 25 to 50 kg, already assumed.*

**Why it can work.** Cobalt atoms are smaller than platinum. A cobalt-rich core pulls the platinum skin tighter, so oxygen sticks less strongly and reacts faster. When the two metals sit in a regular pattern, each cobalt atom is held by platinum on all sides.

**What nobody can do yet.** Get full order in very small particles. Ordering needs heat, and heat makes particles merge. Larger particles waste platinum.

**Ways past it.** Trap each particle in a carbon pore or a temporary shell while heating it. Add a third metal, such as manganese, that lets atoms rearrange at a lower temperature. Heat for milliseconds, long enough to order but not to merge. Limit the cell's highest voltage, so that less metal dissolves in the first place.

**The deciding test.** *Free:* predict voltage loss from published cobalt loss, then compare. **Drop it if** ordered and ordinary alloys fade equally in the long truck test.

### 7. Cells cooled by boiling water
*Cards FS-028, FS-023. Worth 30 to 90 kg, already assumed.*

**Why it can work.** Evaporating a kilogram of water takes about 2,300 kJ. Water sprayed into the cell would remove heat where it is made, so the plates need no coolant channels.

**What nobody can do yet.** Do it at aircraft size and life. The cells make about 1,200 kg of water an hour at full power, enough to carry only 40% of the heat. The other 60% needs water recovered from the exhaust. Every one of hundreds of cells must also get its share, because a dry cell burns through.

**Ways past it.** Use a wick inside each plate, which draws in more water wherever it dries. Mist the air before it enters. Recover water at stack pressure, where it condenses at a higher temperature. Use evaporation only for takeoff and a small coolant loop for cruise.

**The deciding test.** *Free:* weigh the plates saved against the condenser needed. **Drop it if** the condenser weighs more.

### 8. Breathing at 5,400 m
*Cards FB-002, FB-001, FB-005, FB-043. Worth 60 to 150 kg, already assumed.*

**Why it can work.** Air at our cruise height has half the pressure of sea level. Squeezing it to 2 bar takes about 320 kW, nearly a fifth of cruise power. A turbine in the exhaust can return more than half of that.

**What nobody can do yet.** We found no public test of such a unit at height. The exhaust of an 80 °C stack is full of water. As it expands it cools to about freezing, so ice and droplets strike a wheel turning at very high speed.

**Ways past it.** Spin the water out before the turbine. Use hotter exhaust, which leaves the turbine well above freezing and returns about 37 kW more in our sum. Warm the wheel housing with stack coolant. Run at lower pressure in cruise and accept a slightly larger stack.

**The deciding test.** *Free:* predict a published turbocharger's performance at reduced inlet pressure. **Drop the turbine if** it and its separator weigh more than the cargo its power is worth.

### 9. Removing heat with little drag
*Cards TM-009, TM-010, TM-002, TM-004. Worth 22 to 140 kg, partly assumed.*

**Why it can work.** Every kilogram of cooling air costs drag. Air that leaves 120 °C hotter does twice the work of air that leaves 60 °C hotter: 8 kg/s instead of 17 for 1,000 kW. Heated air pushed out through a nozzle also returns some thrust.

**What nobody can do yet.** We found no air-cooled aircraft radiator with passages fine enough to do this in little weight, and still clear after months of salt spray. Flight speed sets another limit. At Mach 0.24 at most 1.1% of the heat can become thrust, so claims of free cooling thrust do not apply to us.

**Ways past it.** Close the inlets during the water run. Rinse the core with the fuel cells' own pure water. Use plastic hollow fibres, which do not corrode. Shape passages so that crystals crack off when the core warms. Reverse the airflow for a few seconds with a fan.

**The deciding test.** *Free:* predict a NACA ducted-radiator test before reading its result. *Later:* blow salt mist through two small cores for 100 hours. **Drop fine passages if** salt halves their cooling.

## Electric drive

### 10. Getting heat out of a 12 kW/kg motor
*Cards EM-012, EM-010, EM-017, EM-014. Worth up to 120 kg, already assumed.*

**Why it can work.** A motor's force depends on the current in its copper, and heat limits the current. At 12 kW/kg, a 1,394 kW motor weighs about 116 kg and must shed about 50 kW (est). Paper-thin insulation around each wire blocks most of the heat.

**What nobody can do yet.** Hold that power continuously at megawatt size. The best figure we found is a maker's claim of 10.7 kW/kg for a 200 kW motor. Larger motors have less surface for each kilogram.

**Ways past it.** Let oil flow between the wires. Print copper with channels inside. Use an electrical insulator that conducts heat, such as boron nitride. Build one large motor from several thin discs, each with its own cooling surface. Spin faster and add a light gearbox.

**The deciding test.** *Free:* predict the published temperature of the NASA or MIT megawatt machine from its geometry. **Drop a layout if** its hottest point passes the insulation's limit at steady full power.

### 11. A superconducting stator
*Cards EM-038, EM-034, EM-037. Worth 60 to 140 kg against ordinary motors.*

**Why it can work.** Below a certain temperature some materials carry current with no resistance. Our fuel arrives at 20 K, cold enough for several of them.

**What nobody can do yet.** Keep losses tiny when the field changes direction many times a second. Moving magnetic field drags on the wire and makes heat. Boiling our cruise fuel absorbs only about 11 kW at 20 K. Both motors together may therefore lose no more than about 0.7% of their power there, and less in descent, when little fuel flows.

**Ways past it.** Make the superconducting threads about 10 micrometres thick and twist them, which cuts the loss in proportion. Turn slowly, with few magnetic poles. Keep only the rotor superconducting, because its field is steady. Use very pure aluminium, which almost superconducts. Store cold in a block of frozen neon for descent and faults.

**The deciding test.** *Free:* calculate the loss from published wire data at our frequency. **Drop it if** the loss exceeds the cold on offer in descent.

### 12. High voltage in thin air
*Cards EM-033, EN-003, EN-007, EN-009. No cargo gain. Every electric version needs it.*

**Why it matters.** Higher voltage means thinner, lighter cables. But a tiny gas bubble in the insulation sparks at a lower voltage at height: about 550 V at 5,400 m for a 0.1 mm bubble, against 865 V at sea level. Each spark is small, and together they eat through the insulation.

**What nobody can do yet.** Show windings that stay free of voids through years of heating, cooling and damp salt air. New insulation can pass its test and open up later as parts expand differently.

**Ways past it.** Put a slightly conducting layer on both faces of the insulation, so any gap has no voltage across it. Fill windings under vacuum with a resin that stays soft. Keep cables at ground pressure in a sealed tube. Add clay or ceramic grains that resist spark damage. Listen for sparks in flight and lower the voltage.

**The deciding test.** *Free:* predict published spark voltages at low pressure from bubble size. **Limit the voltage if** aged samples spark below twice the working voltage.

### 13. Shared power that cannot fail all at once
*Cards EN-025, EN-020, SC-021, SC-022. Worth 150 to 270 kg.*

**Why it can work.** If both propellers draw on one shared supply, losing part of it slows both a little and stops neither. After a failure we need about 1,450 to 1,500 kW to climb. Two sections would leave 1,150 kW. Three leave 1,540 kW and four leave 1,730 kW.

**What nobody can do yet.** Convince a regulator that no single cause removes two sections. Today's rules expect engines to be independent of each other. Shared hydrogen, cooling, software or a flying blade could break that.

**Ways past it.** Give each section its own air, coolant, controller and place in the aircraft. Use two outlets from the tank. Let converters limit fault current, so a short circuit in one section cannot drag the others down. Write the controllers separately. Prove by exhaustive computer search that no listed fault stops both sides.

**The deciding test.** *Free:* build the fault tree and search it with open software. **Return to separate sets if** any single fault leaves less than climb power. That costs about 430 kg. Our [first search](../../../analysis/AP-034_shared-power-failures/README.md) finds that three sections in three places leave only the tank, and a blade that reaches the far motor.

## Turboprops, including the kerosene version

### 14. Burning hydrogen without flashback
*Cards TP-001, TP-003, TP-004, TP-042. It makes the hydrogen turboprop possible.*

**Why it can work.** Hydrogen burns so fast that its flame can climb back into the place where fuel and air mix. If hundreds of tiny jets mix with air only as they leave the burner, there is no mixture upstream for a flame to enter.

**What nobody can do yet.** We know of no aircraft engine that has flown with such a burner. A ground engine of 2 MW has run with one. An aircraft must also light it at height, change power quickly, and swallow rain and salt.

**Ways past it.** Switch rings of jets on in turn, so each burns at its best mixture. Shape the metal beside each hole so that air always moves faster there than the flame. Warm the hydrogen first, so its flow is steady. Filter it finely, because one blocked hole overheats its neighbour.

**The deciding test.** *Free:* predict when published hydrogen burners flash back, using the flow speed at the wall. **Drop a burner if** no hole size keeps its face cool at takeoff pressure.

### 15. A small turboprop that wastes less
*Cards TP-025, TP-026, TP-027, TP-021. The largest gain for the kerosene version: about 250 kg from a compressor like the best tested today, and 580 kg at the goal NASA set in 1986.*

**Why it can work.** A small engine wastes more than a large one. In its last compressor stages the blades are very short, so the gap at their tips is a larger share of the blade, and air leaks back. Our [engine study](../../../analysis/AP-027_heat-saving-turboprop/README.md) finds that a better compressor would save about 15% of the fuel, with no hotter materials.

**What nobody can do yet.** Bring a small compressor near the quality of a large one. NASA expected it by the year 2000. The best certified engine in our list still burns nearly half as much fuel again as the engine NASA forecast.

**Ways past it.** Let the casing grow and shrink with the rotor, so the gap stays small. Replace the last short blades with one centrifugal wheel. Print blades and disc as one piece, and polish them. Search for blade shapes with free optimisation software. Or avoid the need for high pressure: a heat exchanger that warms the air with exhaust gives the same fuel use at 11:1 instead of 25:1. It pays only if it weighs less than about 38 kg for each kg/s of air, and published designs range from 19 to 50.

**The deciding test.** *Free:* predict a published NASA small-compressor test before reading it. **Drop a design if** its gain disappears at the tip gap that can be held in service.

### 16. Getting water back from the exhaust
*Card TP-016. Worth up to 400 kg on the hydrogen turboprop.*

**Why it can work.** Hydrogen makes 9 kg of water for each kilogram burned. Boiling that water with exhaust heat and sending the steam through the turbine adds power, and the pump that feeds it needs very little.

**What nobody can do yet.** Collect the water with a condenser that is light and slim enough. The steam is thinly spread in a large flow of hot gas, so it condenses only when that whole flow is made cool. Pratt & Whitney is working on this and says it may take until about 2050.

**Ways past it.** Use the liquid hydrogen as the first cold surface, although it has only about 110 kW of cooling to give. Condense at higher pressure, before the last turbine stage. Pull water through a membrane instead of cooling all the gas. Spin droplets out rather than letting them drip. Recover part of the water and inject steam only during climb.

**The deciding test.** *Free:* calculate the condenser's size and drag on a hot day and in cruise. **Drop it if** that drag costs more than the fuel saved.

## Airframe, for both versions

### 17. Smooth airflow after a salt-water takeoff
*Cards AF-008, AF-010, AF-012, AF-011. Worth 68 to 208 kg.*

**Why it can work.** Air that slides over a wing in smooth layers rubs far less than tumbling air. Gliders manage this over half the wing at similar conditions.

**What nobody can do yet.** We found no seaplane shown to keep it after taking off from the sea. A crystal about 0.1 to 0.3 mm high is enough to trip the flow. A sea drop shrinks to about a quarter of its width as it dries, so only drops wider than about 0.4 mm leave crystals that tall. The task is therefore smaller than it looks: remove the large drops and ignore the mist.

**Ways past it.** Fold out a shield ahead of the wing during takeoff. Rinse the edge with a few litres of fresh water before it dries. Coat it with a slippery oil-filled surface. Shake the edge briefly with small vibrators. Climb through rain when there is some.

**The deciding test.** *Free:* use published spray sizes to count large drops that would reach our wing. *Later:* dry sea drops on a painted panel and measure the crystals. **Drop it if** large crystals remain after rinsing.

### 18. A hull step that disappears in flight
*Cards AF-015, AF-016, AF-018. Worth 35 to 150 kg.*

**Why it can work.** A flying boat needs a sharp ledge under its hull to break free of the water. In the air the ledge leaves a pocket of low pressure that drags it back. NACA models in 1947 had up to 44% less drag with a faired step.

**What nobody can do yet.** Fill in the ledge without the water sticking to it again. A smooth curve sucks the hull down.

**Ways past it.** Keep a gentle fairing and blow air behind the step through side ducts. Use air from the fuel cells or radiator. Fit a flexible skin that flattens in flight and is pulled in on the water. Make the step pointed, so that air enters from the sides. Hold the fairing with springs that water pressure pushes flat.

**The deciding test.** *Free:* predict one published NACA tank test of a faired step before reading it. **Drop it if** water drag at the hardest point rises by more than 10%.

## Safety and manufacturing

### 19. A hydrogen crash people can walk away from
*Cards SC-013, SC-014, SC-015, HS-028. No cargo gain. Without it no hydrogen version can carry people.*

**Why it can work.** Spilled hydrogen boils in seconds. Its cold cloud can stay low before it rises. A 1981 NASA study calculated that its fire would end far sooner than one of kerosene, which burns in a pool for many minutes.

**What nobody can do yet.** Show it for a tank above a wing, on water. The whole load would make about 9,700 m³ of gas when warm, and it burns over a very wide range of mixtures. Our [first study](../../../analysis/AP-033_crash-cloud/README.md) finds that the open gap under the pod clears in about 20 seconds. Closed spaces are the danger: the hold with both ends open, and the space inside the pod skin.

**Ways past it.** Leave wide gaps, so gas cannot collect. Make the pod's top panels blow off. Fill the space around the tank with gas that cannot burn. Let the mounts crush slowly, so the tank stays whole. Close valves on both sides of any pipe that tears. Release fuel before a planned water landing.

**The deciding test.** *Free:* predict published hydrogen spill tests, then run our shape with an open fire program. **Move the tank if** any survivable crash lets a trapped cloud form.

### 20. The same part from a hundred printers
*Cards SC-028, SC-029, SC-030, SC-032. It decides whether small printers can build the aircraft.*

**Why it can work.** Plastic layers join when long molecules cross the boundary while it is hot. The heat history of each layer therefore predicts its strength.

**What nobody can do yet.** Give parts from many different machines one trusted strength. The design must use the weakest likely part. With 5% scatter it may use about 92% of average strength, and with 15% only about 76%. That difference is extra weight in every printed part.

**Ways past it.** Measure each layer's temperature and stop a bad print early. Slow down where the part is small and the layers are still hot. Print a test strip beside every part. Let each printer correct itself from its own broken strips. Reheat finished parts inside packed powder, so that layers finish joining.

**The deciding test.** *Free:* predict published layer strengths from print settings. *Later:* the same bar from ten machines. **Keep printing to minor parts if** machine differences stay above about 10%.

## What to work on first

These five need no purchase and could change the design. The order is our judgement.

1. **The small compressor (15).** It has the largest gain, and it helps the kerosene version.
2. **The sealed island stop (3).** It uses existing hardware and removes a limit on every hydrogen version.
3. **Shared power (13).** It is a logic problem that a computer can search completely.
4. **The crash cloud (19).** A bad answer would move the tank and change everything else.
5. **Thin-ply tank cracking (1).** Published data already exists to test the sum.
