# AP-003: stability, strength and first flutter look

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI agent &nbsp; **Checked by:** nobody yet

1. **Claim.** The concept is stable in pitch and yaw, its rudders can hold one stopped engine, and simple aluminium booms carry limit load.
   **Outcome: true on paper for the first two. True for the booms only with thicker or stiffened skin.**
2. **Decision.** Tail size, boom skin and where the load may sit.
3. **Requirement.** AC-10 and problems P4 and P7.
4. **Design.** [Concept model](../../models/concept/concept.py) as of 2026-12-29, not committed.
5. **Method.** AVL for wing and tails, textbook formulas for the hull, beam sums and CalculiX shells for strength, and our own small program for flutter.
6. **Inputs.** All in the scripts, with reasons. Main estimates: skin thicknesses, wing mass 900 kg, 850 kg at each engine and boom, tail lift coefficient 0.8 at 129 kt.
7. **Assumptions.** Solid aluminium, not printed. No propeller wash. Wing held still in the boom and flutter work.
8. **Verification.** See the checks below.
9. **Validation.** None. V-03 and V-04 are open.
10. **Result.** Below.
11. **Sensitivity.** Hull effect on balance, tail load, and boom skin.
12. **Limits.** Not for sizing real parts. No gust, water-landing, joint, fatigue or printing effects.

**Run it again**
```bash
source tools/setup/activate.sh
python analysis/AP-003_stability-and-loads/stability.py    # 25 s, 0.61 GB
python analysis/AP-003_stability-and-loads/structure.py    # 6 s, 0.29 GB
python analysis/AP-003_stability-and-loads/flutter.py      # 6 s, 0.32 GB
```

## Stability

Positions are in percent of the average wing chord (2.71 m), measured from its front edge, which is 7.57 m from the nose.

| Item | Result |
|---|---|
| Neutral point, where the aircraft stops being stable | 77% without the hull, **62% with it** (9.25 m from the nose) |
| Rear balance limit, with 5% margin and 5% for propeller effects | 52% (8.98 m) |
| Front limit set by the elevator | -18% |
| Margin over [AP-001's](../AP-001_empty-weight/README.md) proposed 12 to 27% range | 35 to 50%: very stable, perhaps too much |
| Tail volumes, horizontal / vertical | 0.90 / 0.093 |
| Yaw stability with the hull | 0.130 per radian (positive is stable) |
| Roll from sideslip (dihedral effect) | -0.080 per radian (negative is stable) |
| Rudder needed with one engine stopped at 74 kt | 14°, or 16° if the propeller is not feathered |
| Slowest speed that 25° of rudder can hold | about 57 kt |

The tail may be larger than needed. Try 70% of its area and rerun. The hull formulas are recalled from textbooks and must be confirmed.

Checks: twice as many panels moved the neutral point by 0.05%. Hand sums gave 74% without the hull (AVL 77%) and a yaw value of 0.23 (AVL 0.21).

## Strength at limit load

Limit load is the highest load expected in service, here 2.93 times weight. That factor is from the former small-aircraft rule and needs an engineer's confirmation. Real parts must also survive 1.5 times more.

| Part | By hand | CalculiX |
|---|---|---|
| Wing stress 0.9 m outside the hull | 105 MPa | 101 MPa |
| Wing tip deflection | 264 mm | 283 mm |
| Boom stress 1.5 m behind the root, 1.6 mm skin | 108 MPa | 109 MPa |
| Tail deflection, 1.6 mm skin | 132 mm | 134 mm |
| Boom twist under fin load, 1.6 mm skin | 0.70° | 0.70° |

| Boom skin | Metal per boom | Stiffness at the tail | Load factor before wrinkling, real tube | Tail effect left at 130 / 230 kt |
|---|---|---|---|---|
| 1.2 mm | 65 kg | 91 kN/m | 0.35 | 80 / 56% |
| 1.6 mm | 86 kg | 121 kN/m | 0.67 | 84 / 63% |
| 2.4 mm | 129 kg | 181 kN/m | 1.67 | 89 / 72% |
| 3.2 mm | 172 kg | 241 kN/m | 3.17 | 91 / 77% |

A bare 1.6 mm tube would wrinkle below limit load. Frames and lengthwise stiffeners should cure this with less metal than a thick skin. Test: model one stiffened bay, then crush a printed plastic one.

**The computer model can mislead here.** For a perfect 2.4 mm tube it gave 3.16, 2.61, 2.45 and 2.36 times limit load as we refined it from 720 to 17,280 shells. It was still falling. The formula gives 2.97 before the allowance for real tubes. Use the lower values. Run `wrinkle_mesh.py` to repeat this.

## Flutter

The simple model found no flutter below about 400 kt for any skin from 1.2 to 3.2 mm. An example target is 276 kt: 1.2 times an assumed 230 kt dive speed, using the factor in [AC 23.629-1B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC23-629-1b.pdf).

**This does not show that the booms are safe.** Wing motion, moving controls, engines and propellers are left out, and any of them could bring flutter in much earlier. The booms' lowest calculated frequencies are 3 to 5 Hz, close enough to typical wing bending that a whole-aircraft model is the next step.

Check: the program gives 2.18 for a two-part textbook wing where we recall an answer of 2.17.
