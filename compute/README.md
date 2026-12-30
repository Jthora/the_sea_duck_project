# Run the flow simulations

This folder takes a copy of the project to a Linux computer, sets up free software, and simulates water flowing past a hull. **None of it is required.** Every job is optional, can be paused, and starts with a short trial that tells you how long the rest will take.

> **Tested so far:** a Mac with Apple silicon, 29 December 2026. The dam break passed. The coarse ship hull came within 7% of the tank but had not fully settled, so it is not a pass yet. The coarse flying-boat hull missed: its drag was close, and its lift was 25% too low. The grid looks too coarse at the edge of the hull's step. [Full record](../docs/research/computing-check.md).
> **Not tested yet:** Linux, ARM Linux, containers and the graphics-card run. The Linux steps are based on the makers' own packages, which we unpacked and checked. The first person to run them should [report what happened](#8-share-the-result).

| File | What it does |
|---|---|
| `first_run.py` | Tests everything that is installed, in one go, and saves a private result |
| `check_computer.py` | Shows what your computer can run. Changes nothing |
| `install_linux.sh` | Installs OpenFOAM or the graphics test, and asks before using administrator rights |
| `flow.py` | Builds, times, runs, pauses and reports a simulation |
| `gpu_speed.py` | Measures a graphics card on a flow problem with an exact answer |
| `jobs.json` | The list of jobs, the question each one answers, and its pass mark |
| `results/` | Finished results, including misses |
| `cases.py` | Builds the simulation files. `flow.py` uses it |

**OpenFOAM** is free software that divides the space around a hull into small boxes, called **cells**, and works out the flow in each one. Smaller cells give better answers and take longer.

## Short version for a Linux computer

Do this once by hand, because the second line asks before it uses administrator rights:

```bash
git clone --recurse-submodules https://github.com/Jthora/the_sea_duck_project.git && cd the_sea_duck_project
bash compute/install_linux.sh openfoam
bash compute/install_linux.sh gpu          # only with an NVIDIA card. Meant for JetPack 5 and 6, not tried there yet
python3 compute/first_run.py
```

The last line takes about ten minutes. It tests the memory, the graphics card and OpenFOAM, and lists whatever it had to skip. It uses a quarter of the cores. The result stays private in `output/compute/`. Add `--share` to put a copy without private details in `compute/results/`. After that, [a scheduler can carry on by itself](#let-the-computer-choose-its-own-moments).

**Handing the work to someone else, or to an AI agent that looks after the computer?** Give them [the handoff guide](https://github.com/Jthora/PhysForge/blob/main/docs/handoff.md). It covers the first session, daily running, limits, and the next development tasks.

**Which part uses the graphics card?** The memory test, the CUDA loops, the water solver and the graphics flow test. The OpenFOAM hull runs use the ordinary processor cores.

The steps below explain each part.

## 1. What you need

- Ubuntu 22.04 or 24.04, on an ARM or an Intel/AMD processor. Ubuntu 20.04 works with an older OpenFOAM. NVIDIA's JetPack 5 is based on 20.04, and JetPack 6 on 22.04.
- 8 GB of free disk to install, and 5 GB kept free afterwards.
- About 2 GB of memory for each million cells. This is an estimate, and `flow.py` measures the real figure.
- A graphics card is **not** needed. The hull runs use the ordinary processor.

## 2. Get the project and check the computer

Copy the project folder across, or clone it with Git. Then, from the project folder:

```bash
python3 compute/check_computer.py
```

It prints the processor, memory, disk, system versions and current load, and tells you which route to take in step 3. The details stay in `output/`, which Git ignores.

## 3. Install OpenFOAM

**Ubuntu 20.04, 22.04 or 24.04 (about 100 MB to download, plus the packages it needs)**

```bash
bash compute/install_linux.sh openfoam
```

**Any other Linux, or if you want nothing installed.** If Docker is present, `flow.py` uses OpenFOAM's official container on its own when it finds no installed copy. The container is 386 MB to download and includes an ARM version.

```bash
docker pull opencfd/openfoam-default:2512
```

**Mac with Apple silicon.** Download [OpenFOAM-v2606.app](https://github.com/gerlero/openfoam-app/releases/tag/v2.3.1) (260 MB, 1.1 GB unpacked) and put it in `/Applications` or `~/sea-duck-tools/openfoam/`.

**Something else.** Set `OPENFOAM_CMD` to any command that starts OpenFOAM and accepts `-c "command"`.

## 4. Prove that it works

```bash
python3 compute/flow.py run dam-break
```

A block of water collapses in a tank. It takes a few seconds and must end with `passed True`.

## 5. Run a hull

Always start with a trial. It builds the mesh, times 40 steps and prints an estimate for the rest.

```bash
python3 compute/flow.py list
python3 compute/flow.py trial dtc-coarse
```

If the estimate suits you, continue in sessions of any length:

```bash
python3 compute/flow.py run dtc-coarse --minutes 60
```

When the hour is up, it saves and stops. Run the same command to continue from that point. To stop sooner, press Ctrl-C once, or type this in another terminal:

```bash
python3 compute/flow.py stop dtc-coarse
```

**On a computer that is busy with other work,** use few cores and add `--gentle`, which gives way to other programs:

```bash
python3 compute/flow.py trial dtc-coarse --cores 2 --gentle
```

`--gentle` shares processor time only. The simulation still takes memory, so compare the trial's memory figure with what the other work needs. To run while you are logged out, start it inside `tmux`.

### Let the computer choose its own moments

A scheduler, or an AI agent that looks after the computer, can call this as often as it likes:

```bash
python3 compute/flow.py next --minutes 30 --keep-free 4 --max-load 0.7 --max-hours 12 --max-temp 85
```

Each call does one polite session on the next unfinished job, saves and exits. It uses a quarter of the cores unless you set `--cores`. It refuses to start if less than 4 GB of memory would be left for other programs, or if more than 70% of the processor is in use. It skips any job with more than 12 hours left at the measured speed. `--max-temp 85` saves and stops at 85 °C, on Linux only. When a job finishes, its result is copied to `compute/results/`.

| Exit code | Meaning | What the scheduler should do |
|---|---|---|
| 0 | One session finished | Call again when convenient |
| 3 | Nothing left to do | Stop calling |
| 75 | The computer is busy, or under 5 GB of disk is free | Try again later |
| Anything else | A fault, which marks that job as failed | Read the message. Later calls move on to the next job |

To make it give way at once, send the process a normal stop signal (`kill`, not `kill -9`). It saves within a step or two. Do steps 2 to 4 by hand first, because installing needs a person to agree.

**For AI agents:** do not change a pass mark, grid or setting to get a pass. Record the miss. Commit only files in `compute/results/`, on a branch, and only if the person you work for has asked for that.

### Which job, in which order

| Job | Cells | Time measured | Checked against |
|---|---|---|---|
| `dtc-coarse` | 114,199 | 11 min on 4 cores, 0.6 GB | Container-ship model, towing tank, 31.83 N |
| `dtc-medium` | about 300,000 | not run | Same |
| `dtc-full` | about 850,000 | not run | Same |
| `s40-hump-coarse` | 265,510 | 34 min on 4 cores, 0.9 GB | Flying-boat hull, 1933 tank test |
| `s40-hump-medium`, `-full` | about 0.6 and 1.6 million, estimated | not run | Same |
| `s40-fast-coarse`, `-medium`, `-full` | as above | not run | Same hull near takeoff speed |

Do the ship first. OpenFOAM's makers supply that case, so a bad answer there points to the set-up. The S-40 is the hull that matters to us. **Its set-up is new, and its first run missed the lift.**

## 6. Test the graphics card (optional)

```bash
bash compute/install_linux.sh gpu
output/compute/gpu-env/bin/python compute/gpu_speed.py
```

This needs [uv](https://docs.astral.sh/uv/getting-started/installation/) and an NVIDIA driver with CUDA 11 or newer. The installer picks a version of Warp, the library we use, that fits your system. For JetPack 5 that is Warp 1.8.1. Add `--require-cuda` to the second line to stop with an error if no card is used. NVIDIA lists its small ARM computers as supported by Warp. Nine sizes run in turn, from 33,000 to 20 million cells, for about 3 seconds each, and the script stops before memory gets short.

**It does not speed up the hull runs.** The installed OpenFOAM uses the processor only. OpenFOAM v2612, released in December 2026, can move some work to a graphics card. Its release notes do not mention the water-surface solver we use or small ARM computers, so we treat that as unproven. The test tells us whether writing or adopting a graphics-card solver would be worth the effort.

### Making the hull runs faster

That work has its own repository, [PhysForge](https://github.com/Jthora/PhysForge). It holds a profile of where the time goes, a comparison of graphics-card software, and a tool that tests one changed setting. Most of this guide works without it. The memory test, the CUDA loops and the water solver need it. To fetch it into the `physforge/` folder:

```bash
git submodule update --init
```

Its changed solver runs with `--backend fast`, in a folder of its own. `python3 compute/flow.py compare dtc-coarse` then puts both results side by side, and fails if the drag differs by more than 1%.

## 7. Read the result

```bash
python3 compute/flow.py report dtc-coarse
```

| Line | Meaning |
|---|---|
| `drag_error_percent` | Difference from the tank measurement |
| `settled` | The last quarter of the run is steady: under 2% drift and under 10% swing |
| `passed` | Settled **and** inside the pass mark in `jobs.json` |
| `seconds_per_step`, `peak_GB`, `hottest_C` | What the run cost. Temperature appears on Linux only |

One grid proves little. Run coarse, medium and full. If the answer still moves between medium and full by more than the decision can bear, the grid is too coarse for that decision.

**A pass does not prove** that our own hull will behave, that the full-size aircraft matches the model, or that an authority will accept the result. It shows that this method handled a known hull at one speed.

## 8. Share the result

```bash
python3 compute/flow.py report dtc-coarse --share
```

This saves a small file in `compute/results/`. It holds the cells, cores, time, memory and errors, and no computer name. Record misses too. Leave the rest of the folder out, because it is large and can be rebuilt.

## How much detail does each question need?

Use the cheapest method that can answer the question, prove it on a published test, and move up only when it falls short.

| Question | Start with | Move up when |
|---|---|---|
| Weight, range, floating level | Our calculators, on any laptop | Never needs flow simulation |
| Takeoff drag, first estimate | Measured drag from old tank tests, scaled ([AP-002](../analysis/AP-002_hull-and-takeoff/README.md)) | Our hull shape differs too much from the tested one |
| Is hull A better than hull B? | Coarse and medium runs of both, same grid | The difference is smaller than the change between grids |
| Drag from spray hitting the rear hull | `s40-fast` at three grids | The full grid still misses the 1933 test by more than 15% |
| Bouncing on takeoff (porpoising) | Published stability limits, then a moving hull. **Case not built** | The still-hull runs pass first |
| Landing impact | Rule formulas, then a falling-wedge run. **Case not built** | Local pressures decide the structure |
| Air drag of the whole aircraft | AeroSandbox and OpenVSP, on a laptop | Joints, engines and booms interact |
| Flutter | SDPM and PyPK, on a laptop | Control surfaces or high speed bring separated flow |

The rule for small aircraft, [14 CFR 23.2010](https://www.ecfr.gov/current/title-14/section-23.2010), requires a method that the authority accepts. It does not ask for any class of computer. A larger computer is needed only if we can show that a decision needs a finer grid than these jobs can reach.

## When something goes wrong

| What you see | What to do |
|---|---|
| "OpenFOAM was not found" | Open a new terminal, or go back to step 3 |
| "The installed tutorial is different" | You have an untested OpenFOAM version. Use 2606, 2512 or 2206 |
| "An earlier build did not finish" | Repeat the command with `--fresh`, which deletes that case and starts again |
| "Another simulation is running" | Only one runs at a time. If you see none, look for `interFoam` in the process list. After a power cut the lock is gone, and the run continues from its last save |
| The solver stops with a floating-point fault | Keep `log.solver.*` and `log.checkMesh`, and report it. Do not change settings until it passes |
| It is much slower than the trial said | Other work has started, or the computer is hot. Use fewer cores |
| "There are not enough slots" | You asked for more cores than exist. Use `--fresh --cores` with a smaller number |
| Docker says permission denied | Your account is not allowed to use Docker. The Ubuntu packages avoid this |

## Other solvers we looked at

| Tool | Licence | Why it is not the first choice |
|---|---|---|
| [DualSPHysics](https://github.com/DualSPHysics/DualSPHysics) | LGPL 2.1 | Treats water as particles, which suits splashes and landing impact. We found no ARM instructions, so it would have to be compiled. Best second step |
| [FluidX3D](https://github.com/ProjectPhysX/FluidX3D) | No commercial or military use | Fast, with a water surface, but the licence does not fit an aircraft that may be sold |
| [Warp](https://github.com/NVIDIA/warp) | Apache 2.0 | A toolkit, not a ready solver. We use it for the speed test |
| [SU2](https://su2code.github.io/) | LGPL 2.1 | For air. ARM Linux builds exist on conda-forge |

The evidence behind these choices is in the [computing check](../docs/research/computing-check.md).
