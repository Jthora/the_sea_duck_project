# Problems we are solving

*Updated 2026-12-29. The biggest risk to the project comes first.*

Each problem has a proposed solution and a test that would show whether it works. If you have a better idea, open an issue and name the test.

| # | Problem | Proposed solution | Test |
|---|---|---|---|
| P1 | **The aircraft is too heavy.** We estimate 7,220 kg empty; carrying 1,000 kg over 600 nm needs about 5,775 kg | Add up the weight part by part, using published breakdowns for the PBY-5A and Metro II | Predict the total weights of the Arava, Twin Otter and Seastar without looking, within 3 points |
| P2 | **The wide cargo hull makes more drag** in water and air than a slim one | Use a narrower planing surface under the wide body, with a stern that sweeps up | Tow a scale model beside a conventional hull |
| P3 | **The aircraft floats tail-down.** At about 9° the ramp opening is 0.66 m under water and the fins touch the surface | Lengthen the rear hull, raise the ramp sill and fins, fit a watertight inner door and divide the hull into sealed compartments | Calculate flooding, then float a model with the ramp open |
| P4 | **The twin booms could flutter,** and we found no public test of a similar layout | Check our tools on known wings, then study our own booms and tail | Reproduce AGARD 445.6 and NACA TR 966, then test a flexible model |
| P5 | **Water hits small areas very hard** | Size the skin for local pressure and the frames for average pressure | Compare with JRS-1 landing data, then drop-test panels |
| P6 | **Spray could reach the engines and propellers** | Mount the engines high, use a smaller propeller with more blades, add spray strips and plan an engine rinse | Run a powered scale model in water |
| P7 | **Cargo and fuel move the balance point** | Put the hold and tanks around it | Calculate every loading, full and empty |
| P8 | **Printed parts have little certification history** | Start with one metal, one printer type and bolted main joints | Break plastic joints first, then run a metal programme |
| P9 | **Takeoff from water needs more thrust than cruise.** Spare thrust falls to about 3% near 70 knots | Choose engines for takeoff, then study saving fuel by resting one in cruise | Use tank drag data and keep at least 25% spare thrust all the way to liftoff |
| P10 | **Hydrogen tanks and batteries are heavy** | Use new energy for the trip and kerosene for the reserve | Weigh a complete tank system, then fly it on an uncrewed aircraft |

Many tests in the last column need money we do not have. Until then, we compare our calculations with [published experiments](research/engineering-capability-plan.md#other-people-already-did-the-experiments), which is free and shows whether a method can be trusted.

**Planing** means skimming over the water at speed. **nm** is a nautical mile, 1.85 km. A **percentage point** in P1 means empty weight as a share of takeoff weight, for example 65% becoming 66%.

More on P10 is in the [propulsion summary](research/propulsion-think-tank/README.md). The published weights for P1 and hull shapes for P2 are in the [blueprint report](research/reference-library/3-blueprints-and-specs.md).
