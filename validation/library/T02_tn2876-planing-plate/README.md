# T02: V-bottom planing plate

**Question:** can a tool predict drag, wetted length and balance point for the simplest planing shape? The model is a plain V-shaped bottom, 4 in wide and 36 in long, with faces that rise 20 degrees from the keel. It has no step and no curved bow. This is the data for open case V-02.

## Use these files

| File | What it gives |
|---|---|
| `inputs/conditions.csv` | Shape, water, definitions and the source's stated accuracy |
| `inputs/runs.csv` | 134 runs: trim angle, load and speed |

Predict any of `resistance_lb`, `mean_wet_length_beams`, `keel_wet_length_beams`, `chine_wet_length_beams` and `centre_of_pressure_from_stern_beams`. "Beams" means multiples of the 4 in width.

**Held back:** every run at 2 and 6 degrees of trim (56 of 134, or 42%).

**Suggested first tool:** OpenPlaning. Many planing formulas were fitted partly to NACA plate tests like this one, so check whether your formula used this report before calling the test blind. A flow simulation does not have that problem.

**Pass mark set for V-02:** lift and centre of pressure within 10 to 15%. Here the load was set and the wetted length measured, so either compare wetted length or work out lift from the measured length after the prediction is sealed.

## Source

NACA Technical Note 2876, W. B. Chambliss and G. M. Boyd, January 1953: [NASA record](https://ntrs.nasa.gov/citations/19930083757). NASA marks it public, with public use permitted (checked 2026-12-29).

Conditions: PDF pages 4 to 9. Results: Table I. **The discussion and graphs give away answers.**

Fingerprint of the PDF (SHA-256): `a86d75b594736535382b41279202c2d48b5eb7b73dc18394829c3e11f0b1d244`

## How far to trust the numbers

The rows were typed from the page image and read a second time at higher magnification. The source prints several values that can be worked out from each other. Lift and wetted length agree in every row. Drag disagrees with itself in P001, P005 and P089, and the page really does print it that way.

Table I also has runs at 18, 24 and 30 degrees, and Table II covers a steeper 40-degree plate. Neither is typed yet.

A match shows that a tool handles a plain wetted V in calm water. A real hull adds a step, a curved bow and an afterbody. T01 tests those.
