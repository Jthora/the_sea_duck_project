# 3D models

| Folder | What is inside | Made with |
|---|---|---|
| [concept/](concept/) | The aircraft shown in the README, plus the scripts for its pictures | build123d and Blender |
| [slim/](slim/) | The slimmer aircraft with wheels down, wing struts, inner door, rear deck and lifting cover | build123d and Blender |
| [large/](large/README.md) | **The main design:** a 17-tonne Sea Duck with a real hold, wheels and watertight spaces. It can be drawn from 12 to 20 tonnes | build123d |
| [layout/](layout/) | Hold, ramp, doors, engines, wheels, people and tanks placed inside the concept, with 25 fit checks | build123d |
| [systems/](systems/README.md) | Electrical loads, wiring diagrams, hazards and a simulated cockpit | Python |
| [energy/](energy/README.md) | Solar and energy calculations | Python |
| [reference/s40/](reference/s40/README.md) | A 1930s hull rebuilt from published data, used to test our methods | Engineering Sketch Pad |

The concept is an outer shape with solid parts. The layout adds space for the interior and landing gear. There is no detailed structure yet.

## Make the concept and its pictures

```bash
uv run --group shape python models/concept/concept.py --span 22.9
blender -b -P models/concept/render.py -- hero picture.png 900 16
```

The first command writes `concept.step` for CAD programs, an `stl` folder for Blender, and `checks.json` with the main measurements. In the second, 900 is the picture width and 16 is the quality. The picture always fits the frame, whatever the wingspan. Replace `hero` with `sections` for the pulled-apart view or `studio` for a plain background.

To look around the aircraft in Blender, use `studio aircraft.blend` and open the file it saves.

For the slimmer aircraft, `python models/slim/slim.py --open 55` writes `output/slim/` with the rear cover raised. It has a fixed size for now. [AP-011](../analysis/AP-011_slim-aircraft/README.md) explains its choices.

On a Mac, use `/Applications/Blender.app/Contents/MacOS/Blender` in place of `blender`.

## Rules for new models

1. Work in metres and kilograms. Measure x from the nose toward the tail, y toward the right wing and z upward.
2. Make outer sizes a fraction of wingspan, so that one number rescales the aircraft. People, doors, engines and bolts keep their real size.
3. Compare volume or area with a separate hand sum. A model can look right and still be wrong.
4. Commit the script. Large exported files are recreated when needed.
5. Record any outside drawing or model in the [source log](../data/README.md) before using it.
6. After a resize, repeat the strength, balance and flutter work.
7. Do not trace pictures of the Mallard ME-1A or the *TaleSpin* aircraft.
