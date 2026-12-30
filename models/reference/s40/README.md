# Sikorsky S-40 hull

This flying-boat hull is rebuilt from a table that NACA, NASA's predecessor, published in 1934. We use it to test our methods, because the same report also gives measurements from a towing tank. It is separate from our own hull design.

| File | Use |
|---|---|
| `s40_offsets.csv` | The hull table, typed once from the scanned page |
| `s40_build.py` | Writes the 3D hull for Engineering Sketch Pad |
| `s40_float.py` | Works out how deep the hull floats and how it balances |

The table describes a 1/7-size model in inches. Heights are measured downward from a line along the deck. Multiply by 7 for the full-size hull, which is 17.7 m long.

```bash
cd models/reference/s40
python3 s40_float.py
mkdir -p ../../../output/s40 && python3 s40_build.py BLEND ../../../output/s40
```

**Checked on 29 December 2026.** The 3D volume is within about 0.1% of a hand sum. The calculated draft is within about 3% of Figure 9 in the report, and the balance angles are within about 0.1° of Figure 8. Both figures were read by eye.

**Still to do.** A second person needs to type the table independently. A few blank cells were filled by inference, along with a narrow flat strip on the keel. The full list is in the [methods report](../../../docs/research/reference-library/2-similar-projects-and-methods.md).

Source: [NACA TN 512](https://ntrs.nasa.gov/citations/19930081307), Table I, SRC-001 in the source log.
