# Which of our calculations can we trust?

Started 2026-12-30 00:22 CST. Finished 2026-12-30 01:02 CST. Prepared by AI agents; no person has checked it.

Fifteen old experiments now run as calculations, from start to finish, with one command. Every saved prediction is unchanged. **Four passed, ten missed and one was compared without a pass mark.** Two of the four passes (V-04 and V-13) were fully blind.

> **Correction, 2026-12-30.** See the [skeptic's report](5-skeptic.md). Where it disagrees with this page, use it.
> - "Fully blind" is too strong. Files and times support it, but nobody outside saw the predictions first, and an AI may remember old reports.
> - Water drag at the hump: neither tested hull is as long or as heavily loaded for its width as ours, so use it to compare hulls only. 15% is a typical error.
> - Thin webs: do not use the CalculiX model even for webs. It cannot tell you which part will fail first.
> - Flutter: after the 15% cut, 5 of 86 speeds were still too high. The method can reject a wing but not clear one.
> - Range and climb: errors go both ways, not only on the pessimistic side.
> - The weight pass (V-05b) used a loose mark. Parts were 12% too light together.
> - The next hull test needs a stricter mark than "between the two predictions".

```bash
python3 tools/virtual_lab/lab.py run all      # about 12 minutes
python3 tools/virtual_lab/lab.py report
```

[How to run it](../../../tools/virtual_lab/README.md) | [Full scoreboard](../../../validation/scoreboard.csv) | [All cases](../../../validation/README.md)

## What to use, and what to leave alone

| Question | Can we use our method? | Evidence |
|---|---|---|
| Climb thrust of a propeller with 3 or 4 blades | Yes | [V-13](../../../validation/V-13_propeller/README.md), blind: 3.4% average error |
| Flutter (a vibration that feeds on the air) of a plain wing | Yes, after lowering the speed by 15% | [V-04](../../../validation/V-04_weighted-wing-flutter/README.md), blind: 94% of runs within 15%, on average 8% too high |
| Lift before the stall | Yes, with 6% off the lift slope | [V-11](../../../validation/V-11_twin-boom-wing-tail/README.md), blind: 1% low |
| Water drag at the hump, the first peak of a takeoff | Allow 15%, and up to 33% too high | [V-09](../../../validation/V-09_savoia-hull/README.md), worked out after the test |
| Water drag near takeoff speed | **No** | V-09: about twice too high |
| Balance on the water or in the air | **No** | V-09, [V-10](../../../validation/V-10_planing-plate/README.md) and V-11 all missed |
| Drag of a whole aircraft shape | **No** | V-11: 35% too low without propellers |
| Strength of thin metal webs | Only when the web fails before its stiffeners | [V-05](../../../validation/V-05_thin-web-beams/README.md): up to 68% too strong otherwise |
| Empty weight | **Not as a single figure** | [V-14](../../../validation/V-14_flying-boat-weights/README.md): 1 of 4 passed. [V-17](../../../validation/V-17_part-weights/README.md): C-130 passed, F-28 missed |
| Range and one-engine climb | **No**, so far too pessimistic | [V-16](../../../validation/V-16_cn-235/README.md) |

"Blind" means saved before the measurements were opened. A pass covers similar shapes and speeds, and does not show that our aircraft is safe.

## Is the plan's condition met?

| Condition | Met? |
|---|---|
| At least two hull tests and two others run from start to finish | **Yes.** Two flying-boat hulls (V-01 and V-09), a planing plate (V-10) and twelve others |
| One tank test predicted within its pass mark | **No.** The closest is the drag of the plate, V-10: 10.1% against a mark of 10% |

The [plan](../engineering-capability-plan.md) lets Wave 2 start if the method meets its mark, "or we write down where it cannot be used". The reports on V-09 and V-10 do that. Whether this is enough is the project lead's decision, and Wave 2 needs approval in any case.

**Next chance:** predict the Latécoère 521 hull (NACA TN 836) from both measured hulls, with 80% of speeds between the two predictions.

## Checks on the laboratory itself

| Check | Result |
|---|---|
| Fingerprints of saved files | All 42 hold, and so do the test library's. One input of V-14, `group-weights.csv`, later gained rows at the end; its sealed part is the same |
| Predictions made again | All repeat within 0.1%, or 0.5% for beams and motor efficiency. Only 2 of the 34 simulated beams were repeated |
| Clean copy, full tool set | All 15 cases run in 735 seconds, and none of the saved files changed |
| Clean copy, small tool sets | Ten cases run. The other five need the full set |
| A prediction changed on purpose | Detected |

One seal could not be checked: no file matches the fingerprint that V-12 gives for its sealed measurements. Its predictions do match the ones published beforehand.

Every case fits the baseline laptop. The longest takes about three minutes and the largest uses 1.1 GB.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| Five cases need tools whose installer works only on Apple Silicon Macs | Write a Linux installer | `run all` on Linux skips nothing |
| V-05 is only sampled | Optional job `v05-all-beams`, about 2.7 hours | All 34 loads within 0.5% |
| The S-40 flow simulation gives 25% too little lift | Optional jobs with the hull 12 and 25 mm deeper | Lift of 267 N appears, or depth is ruled out |
| V-06 (panel) and V-08 (landing loads) do not exist yet | Build them from the named reports | Both run here |

`lab.py cards` describes the optional jobs, with hours, memory and how to pause. Nothing waits for them.

## The reports

[Choosing the tests](1-tests.md) | [Water](2-water.md) | [Air and flutter](3-air.md) | [Structure](4-structure.md)
