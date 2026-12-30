# Test library: measurements to try our tools against

Each folder holds a published experiment, split in two. `inputs/` tells you what was tested. `sealed/` holds what was measured. You predict first and look second, so a good match means something.

## Try one

1. Pick a test below and read its README. **Leave `sealed/` closed**, and do not open the source report: its text and graphs give the answers away.
2. Predict the runs listed in `inputs/`. Save the numbers in a CSV file whose first line reads `# saved YYYY-MM-DD HH:MM ZONE, method and version`.
3. Compare with the practice half:
   `python3 validation/library/tools/compare.py my-prediction.csv <test folder>/sealed/practice/<file>.csv`
4. Improve the method if you like, and write down what you changed. Save a new prediction for the held-back runs before you open them.
5. Compare with `sealed/held-back/` once. That score is the one to publish, including when it misses.

A set of held-back results can be used once per method. After somebody has seen it, say so in the report.

## Ready to use

| Test | What was measured | Runs to predict | Held back |
|---|---|---|---|
| [T01 Savoia S-55-X hull](T01_tn635-savoia-hull/README.md) | Water drag and trimming moment of one hull of a twin-hull, twin-boom flying boat | 259, plus one free-to-pitch run | 88, plus the free-to-pitch run |
| [T02 V-bottom planing plate](T02_tn2876-planing-plate/README.md) | Water drag, wetted length and centre of pressure of a simple V-shaped plate | 134 | 56 |
| [T03 Twin-boom wing and tail](T03_tn1649-twin-boom-wing-tail/README.md) | Lift, drag and pitching moment in a wind tunnel, with tail and flap changes | 269 | 120 |
| [T04 Thin-web shear beams](T04_tn2662-shear-web-beams/README.md) | Strength of thin metal beams that buckle before they break | 34 | 12 |

Begin with T02 if you are new. It has the simplest shape and the most careful measurements.

## Next tests to prepare

[`tests.csv`](tests.csv) ranks 28 published tests, what each would teach us and how much work it needs. A test marked `listed` has been found in NASA's catalogue, but its data have not been checked yet.

## Adding a test

Copy the folder layout of T04. Choose the held-back runs by a simple rule before anyone predicts, and keep at least a third of them. Put shape, conditions and units in `inputs/`, and nothing that was measured as an answer. Type each value twice, let `scripts/build.py` check it against the source's own arithmetic, and list the values you doubt.

`fingerprints.txt` lets you confirm that no file has changed. Run `shasum -a 256 -c fingerprints.txt` in this folder.
