# Full tool set

Most people do not need this page. [Getting started](../../docs/getting-started.md) covers the calculator and the small tool sets.

The full set adds strength, flutter and advanced modelling. It runs on Apple Silicon Macs, takes about 2.2 GB in `~/sea-duck-tools` and leaves the rest of the computer unchanged. To remove it, delete that folder.

**You need:** Apple's command line tools (`xcode-select --install`), [uv](https://docs.astral.sh/uv/) and Python 3.13.

```bash
bash tools/setup/install_tools.sh     # once per computer, about 1.3 GB to download
source tools/setup/activate.sh        # in each new terminal
python tools/setup/check_tools.py     # every line should say PASS
```

| Tool | Version | Used for |
|---|---|---|
| Engineering Sketch Pad, with AVL and XFOIL | 1.30 | Resizable aircraft models, stability and wing sections |
| AeroSandbox and NeuralFoil | 4.6.2 and 0.4.10 | Quick wing and aircraft comparisons |
| OpenPlaning | 0.4.9 | Water drag and bouncing at speed |
| JSBSim | 1.3.3 | Flight simulation |
| build123d | 0.15.0 | 3D parts |
| Gmsh and CalculiX | 5.0.0 and 2.24 | Strength and vibration |
| SDPM and PyPK | 1.4.0 and 1.2.0 | Flutter |
| StrictDoc | 0.33.1 | Requirements |
| OpenMDAO | 3.46.0 | Linking calculations together |

`serveESP` opens Engineering Sketch Pad in the browser.

A PASS here means that the tool runs and gives a sensible answer to a known problem. Before we use a tool for design, it also needs to pass its case in [validation](../../validation/README.md).

## Known limits

- The installer was assembled from the steps that worked on one Mac. It has not been run from start to finish on a second one.
- Engineering Sketch Pad's analysis add-ons, called CAPS, are not included. Modelling, AVL and XFOIL work without them.
- XFOIL cannot draw plots without XQuartz. Type `PLOP`, then `G F`, to turn plotting off.
- CalculiX and Gmsh number two corners of a 10-point solid in a different order. `check_tools.py` shows how to swap them.
- AeroSandbox's stored copies of two wing sections, `naca23015` and `naca4415`, are off by up to 0.6% of chord. Use the published NACA coordinates when that matters.

## For maintainers

`requirements.in` lists the versions we chose, and `requirements.lock` fixes every package with a fingerprint. `esp.sha256` is the fingerprint of the Engineering Sketch Pad download that we tested, because its makers do not publish one. The smaller sets are defined in [pyproject.toml](../../pyproject.toml).
