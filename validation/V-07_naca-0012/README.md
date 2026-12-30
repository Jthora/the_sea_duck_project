# V-07: wing-section tools against a wind tunnel

*Run 2026-12-29, repeated by script. XFOIL 6.99 and NeuralFoil (in AeroSandbox).*

**Result: drag passes on a rough surface and lift just misses. On a smooth surface it is the other way round. The case as a whole has not passed.**

```bash
source tools/setup/activate.sh && python validation/V-07_naca-0012/run.py     # 2 seconds, 0.13 GB
```

![Four graphs of lift and drag. Both tools follow the wind-tunnel points closely until near the stall.](comparison.png)

The NACA 0012 is a symmetric wing section tested many times. We used a Reynolds number of 6 million, a measure of size and speed that suits our wing at low speed. "Tripped" means grit was glued on to make the airflow turbulent, as dirt or salt might do.

| Case and tool | Lift slope error (pass: 5%) | Drag error, average / worst (pass: 10%) | Highest lift error |
|---|---|---|---|
| Tripped, XFOIL | **6.4%, miss** | -2.3 / -7.7%, pass | +6.8% |
| Tripped, NeuralFoil | **6.0%, miss** | -2.9 / -9.2%, pass | -1.2% |
| Smooth, XFOIL | 4.9%, pass | **-12.5 / -15.8%, miss** | +9.4% |
| Smooth, NeuralFoil | 4.5%, pass | **-13.2 / -17.5%, miss** | +1.5% |

**Why they differ.** The tools assume an ideal flow with no tunnel walls, and XFOIL is known to be hopeful near the stall. The smooth drag points were read from a poor printed graph, so part of that miss may be the data. NeuralFoil learned from XFOIL, so the two agreeing proves little.

**How to use them.** Assume a dirty wing, take 6% off the lift slope and 10% off XFOIL's highest lift, and add 10% to drag. These allowances are ours and come from this one section. Test them next on a thicker, curved section like ours (the concept uses about 15% thickness).

**Counting rule.** Drag is compared only before the stall. The first run wrongly counted test points after the stall, and the script now excludes them.

**Data**
- `ladson_tm4074.csv`: Ladson, [NASA TM-4074](https://ntrs.nasa.gov/citations/19880019495), Mach 0.15, grit at 5% of the chord. Copied from [NASA's turbulence modelling site](https://tmbwg.github.io/turbmodels/naca0012_val.html). Five values were compared with the report's Table XI and agree.
- `abbott_lift.csv`, `abbott_drag.csv`: Abbott and von Doenhoff, *Theory of Wing Sections*, as read from the graph by the same NASA site, which calls it approximate.
