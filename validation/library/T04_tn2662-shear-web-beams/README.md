# T04: thin-web shear beams

**Question:** can a tool predict how much load a thin-skinned metal beam carries, and which part fails? Spars and hull frames are often built this way. The thin sheet (the web) buckles early and then carries load like a set of diagonal straps, while upright stiffeners hold the edges apart. Engineers call this diagonal tension. This is the data for open case V-05.

## Use these files

| File | What it gives |
|---|---|
| `inputs/beams.csv` | 34 beams: depth, web thickness, upright spacing and size, and metal |
| `inputs/conditions.csv` | How each group was built, held and loaded |
| `inputs/beams_typed.txt` | The table as typed, for checking |

Predict `highest_load_kip` (thousands of pounds, applied at the free end) and `failure_seen`. Use one of these words for the failure: `web`, `upright column`, `forced crippling`, `flange` or `none`. Forced crippling means that the buckled web crushes an upright locally.

**Held back:** the first beam in the table and every third one after it (12 of 34, or 35%).

**Suggested tools:** hand formulas first, then CalculiX with large movements switched on. Suggested pass mark: highest load within 10% on average and the right failure in three beams out of four. This is our own target.

**A warning about the hand formulas.** NACA's own method, in [TN 2661](https://ntrs.nasa.gov/citations/19930083335), was partly adjusted to these beams. Repeating it checks your arithmetic and is not a blind test. A finite-element model is.

## Source

NACA Technical Note 2662, P. Kuhn, J. P. Peterson and L. R. Levin, May 1952: [NASA record](https://ntrs.nasa.gov/citations/19930083352). NASA marks it public, with public use permitted (checked 2026-12-29).

Beams: PDF page 39 and figures on pages 53 to 55. Results: page 40. **The rest of the report discusses the results.** The beam table and the three drawing pages are safe.

Fingerprint of the PDF (SHA-256): `3e8739a065856c7c2aff319ba7a24023267cde5d78be9f8034cdad4ff76f05e1`

## How far to trust the numbers

Both tables were typed from page images and read twice. For every beam, the printed area ratios follow from the typed areas, and the printed stress follows from the typed load. The upright sections come from small drawings and have no such check.

| Missing or doubtful | What to do |
|---|---|
| Strength of the actual metal | Not tabulated. Use published typical values for 2024-T3 (called 24S-T here), 2017-T4 (17S-T) and clad 7075-T6 (75S-T), and label them estimates |
| Rivet pattern | Only a strength ratio is given for double uprights |
| Web position in the single-sided beams | Read from small sketches. Check it before detailed modelling |
| Flanges of the four largest beams | Drawn in figure 9(a), not typed |
| Stress measured in the uprights | Drawn in figures 11 to 15, not typed. V-05 asks for stress within 10%, so these are needed to close it |

A match supports a tool for flat, riveted aluminium webs under a single steady load. It does not cover curved skins, repeated loads, corrosion or bonded and printed parts.
