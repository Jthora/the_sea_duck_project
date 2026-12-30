# The larger Sea Duck

**Status:** study shape, not a design to build. Everything here is an estimate, and no person has checked it yet.

![Top, front and side views of a white and teal twin-boom flying boat with long wings, and a red figure 1.8 m tall beside it.](three_view.png)

This script draws the 17-tonne Sea Duck with its 35.2 m wing and two GE CT7-9C engines. The sizes come from the [second aircraft generator](../../analysis/AP-022_generator-2/README.md), frozen in [generator2.json](../../analysis/AP-024_long-wing/inputs/generator2.json). People, pallets, tyres, doors and engines keep their real size, so the script has to find room for them.

```bash
source tools/setup/activate.sh
python models/large/large.py                  # 17 t, about 20 s, writes output/large/
python models/large/large.py --wing short     # the same aircraft with a 32.5 m wing
python models/large/large.py --wing ap019     # the earlier version that AP-019 checked
python models/large/large.py --tonnes 14      # another size, 12 to 20 t
python models/large/large.py --open 55        # rear cover raised
python models/large/large.py --checks-only    # numbers only, 4 s
python models/large/pictures.py               # both pictures, about 12 s, no Blender needed
```

## Kerosene and hydrogen versions

![Side and front views of three aircraft with the same hull and wing. The first has no pod, the second a slim pale blue pod above the wing, and the third a much fatter and longer one.](../../analysis/AP-030_two-versions-one-airframe/results/versions.png)

```bash
python models/large/large.py --version fuel_cell          # F2: 821 kg of hydrogen, fuel cells and motors, 25 s
python models/large/large.py --version hydrogen_turbine   # H1: 1,431 kg of hydrogen burned in turboprops, 25 s
python models/large/large.py --shared                     # kerosene, with the wing and wheels where F2 also balances
```

Kerosene is the default, and it gives exactly the same numbers and solids as before the hydrogen versions were added. [AP-030](../../analysis/AP-030_two-versions-one-airframe/README.md) checks this and explains what fits. The hydrogen parts are in [versions.py](versions.py). H1 is drawn to show its problem: it does not balance with its engines in this place.

The wing in the hydrogen and `--shared` drawings sits 0.20 m further back than in the standard one, and the wheels 0.29 m further back.

## Other settings

Sizes other than 17 tonnes still come from the [first generator](../../analysis/AP-018_aircraft-generator/README.md). They have older engine figures and weights.

Two more settings are for scripts: `engine_up` raises the engines above the booms, and `strip` sets the depth of the spray strips under the front of the hull. For example, `large.current("long", engine_up=0.3, strip=0)`.

The STEP file for CAD programs is about 8 MB, so it is written to `output/large/` and is not kept in Git.

![The same aircraft cut open from nose to tail. Two rows of three pallets stand in the hold, and the folded wheels sit in the hull below the floor.](inside.png)

Balance, flooding, strength and flutter of this version are in [AP-024](../../analysis/AP-024_long-wing/README.md). [AP-019](../../analysis/AP-019_large-aircraft/README.md) covers the earlier version. Its own scripts still use that version and still give the same numbers.
