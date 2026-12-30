# Shorter disclosures: ideas from the airframe and hydrogen studies

| | |
|---|---|
| Disclosure number and version | IDEAS-GROUP-A, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by AI systems |
| Written | 2026-12-30 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Hydrogen aircraft, turboprops, fuel cell cooling, liquid hydrogen tanks, crash safety |
| Search words | hydrogen tank, fuel cell nacelle, propeller blade release, inclined radiator, tip clearance control, centrifugal compressor, thermal stratification, wall skirt, crash ventilation, spill tray, motor extension shaft |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

These 10 ideas came from studies AP-030 to AP-034. They were not searched for closely, so some may be older than this page. Every number is an estimate, and nothing here has been tested.

## GRA-01: Hydrogen turboprop with its turbines at the front

H1 fails because the turbine discs sit about 2.3 m behind the propeller and push the tank back. A reverse-flow engine, a known layout in which air enters at the rear and the turbines sit close to the propeller gearbox, would put the discs roughly 0.7 to 1.0 m further forward (est). The tank could then start about that much earlier, with a slimmer pod and the wing where the kerosene and fuel cell versions want it. Parts: propeller gearbox, power turbine and gas generator turbine directly behind it, combustor, compressor at the rear, intake duct along the nacelle, exhaust stubs at the front pointing down and away from the pod. To check: compressor discs now sit further back, so their zone sets the tank front instead. They may be light enough to contain or shield, and that must be shown. Size range 1,250 to 1,450 kW. First test: enter the disc places of a published reverse-flow engine in versions.py and rerun the balance.

## GRA-02: Fuel cells placed so that one blade cannot reach both sides

In F2, a blade from one propeller can cross the other nacelle's motor and fuel cells. Place the two halves at different distances from the propeller plane: for example the left half in the nacelle ahead of the wing beam, and the right half behind the rear beam at the front of the boom, 3 to 4 m further back and outside the 15 degree zone (which reaches about 2.4 m behind the plane at 8.4 m sideways). Each half keeps its own air pump, coolant loop, hydrogen shut-off and switch box, with one cable link that opens within milliseconds. The motors still share the propeller plane, so their controls and cables should enter from behind. Side effects: the two sides differ by up to about 385 kg in fore-and-aft place, so the sideways balance stays even but twist on the wing differs. Variations: both halves behind the wing with the tank moved forward, or a third small set in the hull that can climb the aircraft alone. First test: rerun the zone check with the new places, then the balance.

## GRA-03: Radiator laid along the nacelle, exhausting beneath the wing

A flat radiator facing the air needs 0.9 m2 per side at 160 C coolant and 1.9 m2 at 90 C, which is more than the nacelle's own front. Lay the core almost flat along the nacelle's underside, 1.1 m wide and 1.7 to 2.0 m long, tilted 15 to 25 degrees, so air enters a slot 0.25 to 0.35 m high behind the propeller, turns up through the core and leaves through an adjustable flap below the wing. This gives 1.9 to 2.2 m2 of core inside a frontal area of about 0.35 m2. Split it into two loops so that one leak leaves half the cooling. Fresh-water rinse nozzles in the slot remove salt, and a mesh or bend in front drains spray. The outlet stays low and far from the hydrogen pod. Variations: the same core in the wing's front edge between hull and nacelle, about 2.5 m on each side. First test: predict pressure loss and heat of a published inclined aircraft radiator, then size this one.

## GRA-04: Tip gap set by a sliding rear wheel, driven by the difference in growth of two metals

In a centrifugal last stage the exit gap is axial, so moving the shaft by a fraction of a millimetre changes it. A passive thrust-bearing carrier made of two nested sleeves with different thermal expansion (for example nickel alloy, about 13e-6 per K, inside a low-expansion alloy, about 5e-6 per K) sits in compressor exit air. With a 60 mm sleeve and a 300 K rise, the difference in length is about 0.14 mm, about what is needed to close a 0.25 mm gap to 0.11 mm once the engine is warm. A bleed orifice sets how quickly it warms (target 60 to 300 s), so the gap stays open through starting, takeoff and sudden power changes and closes in cruise. A solid stop prevents contact at a gap of 0.08 mm. Variations: sleeve length 40 to 100 mm; three stacked sleeves for more travel; an oil-pressure ring that opens the gap at once when power is cut. Test: a one-dimensional heating sum through a whole flight, then a bench sleeve in an oven with a dial gauge. All figures are estimates.

## GRA-05: Trade the gap where it costs most: loose rear wheel, tight axial stages

By our figures a 1% gap costs about 1.6 points in a small axial stage but only about 0.25 in a vaned centrifugal stage. A design rule follows: place the shaft's axial fixed point, the bearings and the stiffest casing by the axial stages, and let the rear wheel take the thermal growth. Parts: thrust bearing in front of the first axial stage, a roller bearing behind the wheel, a short stiff barrel casing over the axial stages with an abradable lining 0.5 to 1 mm thick, and a rear shroud with a gap of 0.25 to 0.35 mm. Expected effect: about 0.5 points from halving the axial gaps, against about 0.15 to 0.3 lost if the wheel's gap doubles from 2.5 to 5%. Variation: move work from the last axial stage to the wheel, raising the wheel from 3.5:1 to 4.5:1, so that the shortest axial blades disappear. Test: calculate both layouts with the same thermal growth and compare; then predict a published multi-stage gap test. All figures are estimates.

## GRA-06: Wall skirt that leads the warm stream straight to the gas outlet

A thin plastic or composite skirt stands 20 to 40 mm inside the tank wall, open at the bottom and ending just below the lowest expected liquid level, with slots for other levels. Heat entering the wall warms only the liquid between wall and skirt. That liquid climbs and boils at a narrow strip of surface under a collecting hood, which feeds the fuel cell. The main liquid stays cold and still, so it is saved as a heat reserve for a long wait or a failed fuel cell. For our tank the warm stream is about 60 to 100 m3/h (est), so a 30 mm gap along both 4.2 m sides would run at roughly 0.1 m/s. Estimated weight 5 to 10 kg at 0.3 kg/m2. Variations: skirt on the upper half only; perforated skirt that also damps sloshing; skirt used as the support for level sensors. Free test: add a second liquid column to the V-22 model and compare hydrogen used in 12 hours. Drop it if it saves less than its own weight in one overnight wait.

## GRA-07: Stay layered on the dock, stir just before takeoff

Layering is useful while waiting, because warm gas carries away more heat per kilogram and the cold liquid below is saved. It is harmful at takeoff, because waves can throw cold liquid to the surface and collapse the pressure that feeds the fuel cells. So the tank waits still while gas is drawn from the top, then a small jet runs for 5 to 15 minutes before taxi, with the crew watching the pressure settle to its mixed value. If that value is too low for the fuel cells, a heater or warmed hydrogen raises it before departure instead of during the takeoff run. Parts: the eight-nozzle jet line of about 13 m3/h, temperature sensors, and a display showing pressure now and pressure if mixed. Variations: use engine-start vibration or a short taxi circuit instead of a pump; stir only the end nearest the outlet. Free test: predict the pressure after mixing in NASA's published jet tests from their starting temperatures.

## GRA-08: Crash air curtain: blow clean air through the hold so the hydrogen cloud cannot enter

A battery fan in the nose, started by the crash switch, draws air from the side away from the pod and keeps the hold slightly above outside pressure for about 120 s. Air then flows out through any open door or tear instead of gas flowing in. Our estimate for one 1.5 m² door at 2 m/s is 3 m³/s, about 0.5 to 1 kW, with a fan, battery and ducts of 8 to 15 kg. Two intakes, left and right near the nose, each have a hydrogen sensor, and the cleaner one opens. If both read above 1%, both shut and the fan stops. Variations: a stored-air bottle for the first 5 s, or use of the normal hold ventilation fan. Risks: feeding a fire, or drawing in gas when the wind reverses. First test: add fan flow to the hold sum in AP-033, then an open flow program with wind from each side. Pass if the hold stays below 1% with one door open.

## GRA-09: Spill gutter on the wing top that carries liquid hydrogen away from doors

A shallow tray under the pod, wider than the pod by 0.2 to 0.3 m each side, slopes aft and ends in a spout behind the wing's trailing edge, so liquid from a cracked tank or pipe falls behind the rear exits instead of down the hull sides by the side door. It is thin aluminium or stainless sheet, 0.4 to 0.5 mm, on foam 10 to 20 mm thick, with open sides for gas and no covered channel. Area about 15 to 20 m², weight about 15 to 35 kg (est). It should carry a 50 mm pipe break of about 3 kg/s; a fully torn tank will overflow it. Variations: only below pipes and valves (3 to 5 m², 4 to 8 kg), or two spouts so that it still drains when the aircraft leans. Risks: extra drag, trapped rain or salt water, and liquid air dripping from cold metal. First test: open-channel flow sum at 0 to 15° of lean, then a water-flow model at reduced size.

## GRA-10: Motors set back on a shaft, out of the far propeller's blade path

An aircraft with two side-by-side electric propellers fed from one shared supply can lose both if a broken blade cuts the motor on the far side. Each motor, its inverters and its cables therefore sit behind their own propeller plane by at least the sideways distance between propellers times the tangent of the blade path angle: 0.74 m for 8.4 m and 5 degrees, with a range of 0.5 to 2.5 m. A hollow shaft in two bearings joins motor and propeller. Variations: a gearbox at the front with the motor behind it; motors set back by different amounts on each side; a thin fragment shield where the shaft cannot be long enough; or cables entering only from behind.

## Notice

These ideas were drafted by AI systems and no person has checked them yet. This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
