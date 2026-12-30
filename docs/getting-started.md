# Getting started

Start small. The project itself is about 3 MB, and the first job needs no installation beyond Python. Add tools only when a task calls for them.

## Choose your starting point

| You want to | Install | Disk space |
|---|---|---|
| Read, write, review or run the calculator | Python 3.9 or newer | Nothing extra |
| Resize the aircraft and export 3D files | [uv](https://docs.astral.sh/uv/getting-started/installation/), then `uv sync --group shape` | About 0.5 GB |
| Study wings, water drag or flight simulation | uv, then `uv sync --group air` | About 0.4 GB |
| Edit the requirements | uv, then `uv sync --group rules` | About 0.3 GB |
| Render pictures | The `shape` set and [Blender 5](https://www.blender.org/download/) | About 1 GB more |
| Study strength, flutter (dangerous vibration in flight) or advanced modelling | The [full tool set](../tools/setup/README.md), Apple Silicon Macs only | About 2.2 GB |

uv is a free program that installs Python tools. It puts them in a `.venv` folder inside the project, so deleting that folder removes them.

`uv sync` keeps only the sets you name. To have two at once, name both: `uv sync --group shape --group air`.

**Keep your own setup private.** Shared files say what a task needs, not what you own. If you use Claude Code, copy [CLAUDE.local.example.md](../CLAUDE.local.example.md) to `CLAUDE.local.md` and describe your computer and tools there. Git ignores that copy.

## First ten minutes

**1. Get the project.**

```bash
git clone https://github.com/Jthora/the_sea_duck_project.git
cd the_sea_duck_project
```

**2. Run the calculator.** No other tools are needed.

```bash
python3 tools/sizing/sea_duck_sizing.py --cargo 800
```

Under each route, find the line that starts with `Typical`. It shows the takeoff weight needed, and our limit is 8,618 kg. `won't close` means that no workable weight was found: extra fuel makes the aircraft heavier, so it needs still more fuel. With 800 kg of cargo, only the route through Guayaquil fits. In the first table, L/D measures how efficiently an aircraft flies, and higher is better.

**3. Build a smaller aircraft.** This needs uv.

```bash
uv sync --group shape
uv run --group shape python models/concept/concept.py --span 18
```

The script prints the wing area, hull volume and how deep the hull would sit in the water. That depth assumes the full 8,618 kg at every size, so a smaller hull sits deeper. You can ignore a deprecation warning here. The 3D files are in `output/concept/`. Open `concept.step` in a CAD program such as FreeCAD or Fusion, or drag a file from the `stl` folder into Blender.

**4. Make a picture (optional).** This needs Blender 5.

```bash
blender -b -P models/concept/render.py -- hero output/picture.png 900 16
```

The two numbers are the picture width and quality. On a Mac, replace `blender` with `/Applications/Blender.app/Contents/MacOS/Blender`.

**5. Pick a first task** from [CONTRIBUTING.md](../CONTRIBUTING.md).

## If something goes wrong

| What you see | What to do |
|---|---|
| `python3: command not found` | Install Python from [python.org](https://www.python.org/downloads/). On Windows, type `python` instead of `python3` |
| `uv: command not found` | Close and reopen the terminal after installing uv |
| Blender uses all the memory | Our render script uses the processor instead of the graphics card for this reason. Use smaller numbers at the end of the command, such as `500 8` |
| Something else | Open an issue with the command you typed and the full message |

## What has been tested

The calculator, the `shape` set and the `air` set were tested in a fresh copy on an Apple Silicon Mac on 29 December 2026. The calculator tests and the concept shape are also set up to run on Linux each time the project is updated online. Nobody has tried Windows, or the `air` and `rules` sets on Linux. If you do, telling us what happened is a useful first contribution.

## For people maintaining the setup

These rules keep the project easy to join:

- The first task must work with a plain Python installation.
- A new tool goes into the smallest set that needs it, in [pyproject.toml](../pyproject.toml). Run `uv lock` afterwards.
- Large files stay out of the project. Record the link and fingerprint in [the data folder](../data/README.md) so anyone can fetch their own copy.
- Before a release, follow this page from the top in an empty folder and fix whatever fails.
