# Problems we are solving

*Updated 2026-12-29. The biggest risk to the project comes first.*

Each problem has a proposed solution and a test that would show whether it works. If you have a better idea, open an issue and name the test.

| # | Problem | Proposed solution | Test |
|---|---|---|---|
| P1 | **The aircraft is too heavy.** The concept is about 7,220 kg empty. Carrying 1,000 kg over 300 nm needs 6,310 kg, and over 600 nm 5,690 kg | Redraw it with a hull 2.1 m wide and a bare hold, for about 6,200 kg. See the [airframe summary](research/airframe-think-tank/README.md) | Predict the part-by-part weights of a small twin without looking, within 4% of takeoff weight. For the 17-tonne version, draw and weigh the folding wheels first: they are the [largest known gap](../validation/V-14_flying-boat-weights/README.md) |
| P2 | **The wide cargo hull makes more drag** in water and air than a slim one | Use a narrower planing surface under the wide body, with a stern that sweeps up | Tow a scale model beside a conventional hull |
| P3 | **The aircraft floats tail-down.** At about 9° the ramp opening is 0.66 m under water and the fins touch the surface | Use the slimmer hull, [now drawn](../analysis/AP-011_slim-aircraft/README.md). It floats about 4° tail-down with its rear edge 0.36 m above water. Fit a watertight inner door, and fill the space under the rear deck with foam or gas bags | Calculate flooding, then float a model with the ramp open |
| P4 | **The twin booms could flutter,** and we found no public test of a similar layout | Check our tools on known wings, then study our own booms and tail | Reproduce AGARD 445.6 and NACA TR 966, then test a flexible model |
| P5 | **Water hits small areas very hard** | Size the skin for local pressure and the frames for average pressure | Compare with JRS-1 landing data, then drop-test panels |
| P6 | **Spray could reach the engines and propellers** | Mount the engines high, use a smaller propeller with more blades, add spray strips and plan an engine rinse. On the 17-tonne version the propellers [sit too low](../analysis/AP-020_large-hull-water/README.md#spray-and-bouncing): try strips first, then raise the engines about 0.4 m | Run a powered scale model in water |
| P7 | **Cargo and fuel move the balance point** | Wing 0.10 m forward and wheels 0.2 m further back under it. With every known part placed, all loadings we checked [now balance](../analysis/AP-011_slim-aircraft/README.md), with about 1 point to spare | Calculate every loading, full and empty |
| P8 | **Printed parts have little certification history** | Start with one metal, one printer type and bolted main joints | Break plastic joints first, then run a metal programme |
| P9 | **Takeoff from water needs more thrust than cruise.** Spare thrust falls to about 3% near 70 knots | First check our guessed propeller figure, which may be [too low](../analysis/AP-014_cargo-first/README.md#one-number-could-change-the-answer). If it is right, PT6A-65B engines win back about 300 kg of cargo on a hot day | Use tank drag data and keep at least 25% spare thrust all the way to liftoff |
| P10 | **Hydrogen tanks and batteries are heavy** | Use new energy for the trip and kerosene for the reserve. Keep hydrogen above the wing: [six places compared](../analysis/AP-012_hydrogen-flotation/README.md) | Weigh a complete tank system, then fly it on an uncrewed aircraft |
| P11 | **The wheels are too close together,** so the slimmer aircraft could tip over on land | Two parallel arms on each side of the hull, [drawn and weighed](../analysis/AP-011_slim-aircraft/README.md) at about 273 kg with wheels. The folded wheel still needs 6 mm more room | Draw the wheel bay through its whole swing, then calculate tipping in a turn and a side wind |
| P12 | **The aircraft is too small for the benchmark trip.** Under 19,000 lb it cannot reach the Galápagos and return without refuelling | Design a version of 15 to 17 tonnes with better engines, skin and cruise height. The [17-tonne version is drawn](../analysis/AP-019_large-aircraft/README.md) and meets the 1,000 kg goal only [on an expected day](../analysis/AP-022_generator-2/README.md) | Weigh the drawn parts one by one, after predicting the Catalina's published part weights within 5% |
| P13 | **Short waves can hit harder than the hull is designed for.** With safer limits, even the sheltered side of Santa Cruz is usable on only about half the days | Deliver by island runway, and leave from water only when it is calm. See [the wave limits](../analysis/AP-020_large-hull-water/README.md#waves) | Predict the landing forces of the three models in NACA TN 2508, then compare |

Many tests in the last column need money we do not have. Until then, we compare our calculations with [published experiments](research/engineering-capability-plan.md#other-people-already-did-the-experiments), which is free and shows whether a method can be trusted.

**Planing** means skimming over the water at speed. **nm** is a nautical mile, 1.85 km. A **percentage point** in P1 means empty weight as a share of takeoff weight, for example 65% becoming 66%.

More on P10 is in the [propulsion summary](research/propulsion-think-tank/README.md). The published weights for P1 and hull shapes for P2 are in the [blueprint report](research/reference-library/3-blueprints-and-specs.md).
