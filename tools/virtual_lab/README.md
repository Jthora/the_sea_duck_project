# Virtual test laboratory

Old experiments, replayed as calculations. One command repeats a test from start to finish and says whether our method met its pass mark.

```bash
python3 tools/virtual_lab/lab.py list         # what there is and what each case needs
python3 tools/virtual_lab/lab.py run V-17     # one case; this one needs only Python and takes a second
python3 tools/virtual_lab/lab.py run all      # all of them, about 12 minutes
python3 tools/virtual_lab/lab.py report       # the scoreboard
```

**A missed pass mark is a result, and the runner treats it as one.** It reports a problem only when a script stops, a saved prediction has been changed, or the numbers no longer repeat.

## What happens in a run

1. The fingerprint (SHA-256) of each saved prediction is compared with the one written down before the measurements were opened.
2. The project's calculation folders are copied to a temporary folder. Your own files stay as they are.
3. The prediction is made again in the copy and compared with the saved one. Differences up to 0.1%, or one unit in the last printed digit, are ignored. A few cases allow 0.5%.
4. The **saved** prediction is scored again, and the result is read against the pass mark.

`report --save` writes [validation/scoreboard.csv](../../validation/scoreboard.csv) with the times of your own last runs. Full output is in `output/virtual_lab/`.

## Tools

| Cases | Install |
|---|---|
| V-05b, V-14, V-17 | Python 3.9 or newer, nothing else |
| V-01, V-09, V-10, V-11, V-13 | `uv sync --group air`, about 0.4 GB |
| V-15, V-16 | `uv sync --group air --group shape`, about 0.8 GB |
| V-03, V-04, V-05, V-07, V-12 | The [full tool set](../setup/README.md). Its installer works only on Apple Silicon Macs so far |

V-09, V-11 and V-14 each have an extra step that needs more tools. Without them the runner leaves that step out, says so, and still scores the case.

A case whose own tools are missing is skipped and named.

## Larger jobs

`python3 tools/virtual_lab/lab.py cards` lists five optional jobs with their question, input files, hours, memory and how to pause. Four can be started with `bigger_jobs.py`. Nothing in the project waits for them.

## Add a case

Put the scripts in `validation/`, save the prediction, and write its fingerprint in the case's README before opening the measurements. Then add an entry to `cases.json`: the files to make again, the scripts to run, and where each pass mark's number is found. `python3 -m unittest discover tools/virtual_lab` checks the runner.
