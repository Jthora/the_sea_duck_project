# Working rules for AI agents

**Purpose:** engineer a real, certifiable, full-scale Sea Duck, then a family of aircraft. Read `README.md`, `docs/plan.md` and `docs/decisions.md` first. `docs/decisions.md` holds corrections that override older reports.

## How to work with people
- Many contributors are new to aircraft engineering. Use plain language and explain terms.
- Pair every problem with a solution and a test that would prove it.
- Do not argue against things nobody proposed. Keep safety and certification limits honest.

## Writing for people
When you create, edit or review text that people will read, follow the `human-facing-writing` skill in `.claude/skills/`. Check what really exists before describing it. Never invent abilities, statistics or claims. This applies to chat replies too.

## Research and think tanks
- Save every result in `docs/research/`, with start and finish times (date, time, zone) under the title. Save the calculation scripts too.
- Add each report to `docs/research/README.md`, and each correction to `docs/decisions.md`.
- Prefer a small working file with a short report over a long report.

## Patents: keep ideas free
- The project files no patents. Everything we design is published as dated prior art, so that nobody can patent it later. See [keeping our ideas free](docs/prior-art/README.md).
- Write each new design or idea as a disclosure from `docs/prior-art/TEMPLATE.md`: enough to build it, with exact values, ranges, named variations and search words. Publish soon, because an earlier filing by someone else still wins.
- Before publishing, act as a rival filer and add text that closes each gap. Run `python3 tools/prior_art.py`.
- After each push of new disclosures, run `python3 tools/prior_art.py --archive` to copy them to the Wayback Machine (standing approval from the owner, 2026-12-30). Anything else sent to an outside archive, disclosure site or patent office needs a maintainer's approval.
- Whenever research or design work meets someone else's patent, propose an open alternative that does the job as well or better, and a test that would prove it. A valid route leaves out something every independent claim requires, or uses expired patents and older public work. Relabelling a patented design as open source still infringes.
- Mark each route around someone else's patent "needs a patent lawyer's check" until that is done. Keep views on whether a patent is valid or infringed out of disclosures.

## Engineering
- SI units in files; add feet, pounds or nautical miles where aviation uses them.
- Every number needs a unit and a source. Label estimates as estimates.
- A tool is trusted for design only after its case in `validation/` passes.
- Report misses and failed checks. Never tune a result to match.
- Analyses go in `analysis/AP-xxx_name/`, copied from `analysis/_template/`.
- When a requirement changes, edit `requirements/*.sdoc` and check that it exports.
- AI may draft, model and check. It never signs, approves or claims something is airworthy.

## Shared project, private setups
- This is a collaborative project. Shared files say what a task **needs**, never what one person **has**. Leave out anyone's equipment, computers, location, money, skills or schedule.
- Personal details go in `CLAUDE.local.md`, which Git ignores. `CLAUDE.local.example.md` is the template. Read the private file, but never quote it in shared files.
- `tools/check_docs.py` also looks for words listed in a private `.private-terms` file, if there is one.

## Limits
- **Required work must cost a contributor $0.** AI use costs somebody money, so keep agent groups small. Never make progress depend on purchases, paid services, physical tests, grants or income. Physical work is optional and prepared for later.
- Replace a missing physical test with a published one: save the prediction first, then compare, and say what the match does not prove.
- Never open, load or summarize ASTM standards with AI. Check the terms of SAE, RTCA and other paid standards first.
- Log outside material in `data/source-log.csv` before committing it.
- Contact nobody and submit nothing on the project's behalf without a maintainer's approval.
- Keep personal details and the project's name out of requests to outside services.
- Commit or push only when the person you work for asks.
- `docs/external/` is background chat, not a specification.

## Commands
```bash
python3 tools/check_docs.py                    # broken links and style notes
uv run --group shape python models/concept/concept.py   # concept model
source tools/setup/activate.sh                 # full engineering tools on the path
python tools/setup/check_tools.py              # known-answer check of every tool
python3 -m unittest discover tools/sizing      # calculator tests
python3 tools/virtual_lab/lab.py run all       # repeat all 21 published tests, about 13 minutes
strictdoc export . --output-dir output/requirements
python3 compute/flow.py list                   # optional flow simulations; read compute/README.md first
```
**Baseline computer:** required work must run on a laptop with 8 GB of memory, 5 GB of free disk and no special graphics card. Run one heavy job at a time. Bigger jobs are optional: save the input files with an estimate of hours and memory, so that anyone with a suitable machine can run them. Render in Blender on the processor, because compiling for the graphics card can fill 8 GB.

Keep joining easy: the first task must work with plain Python 3.9, and new tools go in the smallest set in `pyproject.toml`.
