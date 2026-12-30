# Data and sources

| File | What it holds |
|---|---|
| `comparable-aircraft.csv` | Real aircraft used to check the calculator |
| `group-weights.csv` | Published weights of wings, hulls, tails and other parts |
| `hull-offsets.csv` | Published hull measurements |
| `source-log.csv` | Outside sources used directly in our work |
| `breakthroughs/` | 400 breakthrough cards and their [roster](breakthroughs/roster.md) |
| `claims/` | The project's main claims, how each was checked, and a script that repeats them |
| `library/*.csv` | Documents and models collected for study |

## Before adding outside material

Add a line to the log first. It should say where the file came from, who owns it, what the terms allow, and whether it carries a military or export marking. Being able to see a drawing online does not give permission to publish a model made from it.

US government research reports and our own measurements are usually the safest sources. Do not add ASTM text or anything marked restricted, proprietary or export-controlled.

## Getting the documents

Source documents are kept out of the project because together they take about 700 MB. This command lists the topics, and adding a word downloads the matching files into `references/`:

```bash
python3 tools/setup/get_references.py
python3 tools/setup/get_references.py seaplane
```

Each download is compared with its recorded fingerprint. Some websites refuse automatic downloads. The command then gives you the link to open yourself.
