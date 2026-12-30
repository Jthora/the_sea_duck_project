# Plan

*Updated 2026-12-30.* The next jobs, split for parallel work, are in [next work](next-work.md).

This stage ends with a digital aircraft that balances, floats and meets its mission on paper, with results that someone else can repeat.

| Step | What we will have | How we know it is done | State |
|---|---|---|---|
| 1. Workspace | Tested tools and an easy way in | Every tool passes its check, and a newcomer can run the calculator | Done |
| 2. Concept shape | A resizable outer shape | The hull volume matches a hand sum, and one number rescales the aircraft | Done for the concept. The slimmer aircraft is [drawn](../analysis/AP-011_slim-aircraft/README.md), but does not resize yet |
| 3. Weight and range ([AP-001](../analysis/AP-001_empty-weight/README.md)) | Empty weight added up part by part | Three real aircraft predicted within 3 percentage points | **Missed.** Errors were -4.7, -0.6 and up to -8.0 points. Next: calculate hull, wing and wheels from real parts |
| 4. Hull and takeoff ([AP-002](../analysis/AP-002_hull-and-takeoff/README.md)) | Our water-drag method compared with a 1934 tank test | Every difference is plotted and explained | First result. The formulas fail near takeoff speed, so we use the tank data |
| 5. Working layout | Hold, ramp, doors, engines, gear and people inside the shape | It still fits when resized, because people and engines keep their real size | First version fits. The ramp misses three targets |
| 6. Balance and floating ([AP-005](../analysis/AP-005_closure/README.md)) | Safe loading limits, including two flooded compartments | Requirements AC-5 and AC-6 are met on paper | Balances on paper. The slimmer aircraft floats about 4° tail-down and survives every pair of flooded spaces, though one leaves it 23° tail-down |
| 7. Stability and flutter ([AP-003](../analysis/AP-003_stability-and-loads/README.md)) | First tail size and boom stiffness | A published flutter test is reproduced before we study our own shape | Stable on paper. [Two published flutter tests](research/virtual-lab/3-air.md) reproduced, one of them blind. Our own booms still need a model with a moving wing |
| 8. Published structure tests | Strength calculations compared with old panel and beam tests | Predictions saved first; misses published | First result: [missed](../validation/V-05_thin-web-beams/README.md). A printed joint trial can follow if it becomes affordable |
| 9. Virtual test laboratory | Old towing-tank and wind-tunnel tests rebuilt as calculations that run with one command | At least two hull tests and two others, with safe ranges stated | Done: [21 tests run](research/virtual-lab/README.md). One towing-tank test has now [met its mark](../validation/V-20_latecoere-hull/README.md) |

**The mission is a benchmark trip:** cargo from Ecuador to the Galápagos, about 1,200 km, and back. [On paper](../analysis/AP-016_galapagos-benchmark/README.md), the slimmer aircraft carries about 400 kg there if it can refuel, and cannot return without refuelling. [The main reason is our own weight limit](../analysis/AP-017_what-limits-us/README.md). The main design is now [15 to 17 tonnes](../analysis/AP-018_aircraft-generator/README.md). On paper, 17 tonnes delivers [about 1,100 to 2,200 kg](../analysis/AP-022_generator-2/README.md) on an expected day. At the heavy end of our weight range it carries nothing, so testing the weights of the wing and folding wheels comes next.

No design we have tried does the full mission. The [airframe summary](research/airframe-think-tank/README.md) proposes the next shape and a smaller first mission. The [credibility summary](research/credibility-think-tank/README.md) gives a 12-step path to a design that an outside engineer could confirm.

Steps 3 and 4 give possible partners something to repeat. The [funding study](research/funding/README.md) explains why that matters.

**AP** means analysis package, a folder that lets another person repeat one calculation. **Flutter** is a vibration that air can feed until something breaks, which is why the long tail booms need careful study.

**Every step above can be done for free on an ordinary laptop.** Physical models and parts come later, if the means appear. The [capability plan](research/engineering-capability-plan.md) explains how.

The main risks are in the [problem list](problems.md). Choices and corrections are in [decisions](decisions.md).
