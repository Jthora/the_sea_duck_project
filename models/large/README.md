# The larger Sea Duck

**Status:** study shape, not a design to build. Everything here is an estimate, and no person has checked it yet.

![Top, front and side views of a white and teal twin-boom flying boat, with a red figure 1.8 m tall beside it.](three_view.png)

This script draws a Sea Duck of any runway weight from 12 to 20 tonnes. The wing, hull width, tail and engine power come from the [aircraft generator](../../analysis/AP-018_aircraft-generator/README.md). People, pallets, tyres, doors and engines keep their real size, so the script has to find room for them.

```bash
source tools/setup/activate.sh
python models/large/large.py                  # 17 t, about 20 s, writes output/large/
python models/large/large.py --tonnes 14      # another size
python models/large/large.py --open 55        # rear cover raised
python models/large/large.py --checks-only    # numbers only, 4 s
python models/large/pictures.py               # both pictures, about 12 s, no Blender needed
```

The STEP file for CAD programs is about 8 MB, so it is written to `output/large/` and is not kept in Git.

![The same aircraft cut open from nose to tail. Two rows of three pallets stand in the hold, and the folded wheels sit in the hull below the floor.](inside.png)

What fits, how it balances and how it floats with holes in it are in [AP-019](../../analysis/AP-019_large-aircraft/README.md).
