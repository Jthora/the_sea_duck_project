"""Compare a saved prediction with a sealed result file. Plain Python 3.9, nothing to install.

    python3 validation/library/tools/compare.py PREDICTION.csv RESULTS.csv

The first line of the prediction file must be a comment that gives the time and the method:
    # saved 2026-01-31 14:05 UTC, OpenPlaning 0.5, no adjustment
Then comes a header. Its first column is the run, point or beam name used in inputs/, and every
other column uses the name of a result column. Column names are listed in each test's README.
"""
import csv, hashlib, re, sys
from datetime import datetime
if len(sys.argv) != 3: sys.exit(__doc__)
pred, real = sys.argv[1:]
text = open(pred, encoding="utf-8").read(); first, _, body = text.partition("\n")
if not re.match(r"#\s*saved \d{4}-\d\d-\d\d \d\d:\d\d \S+", first):
    sys.exit("Stopped before opening the results: the first line must say '# saved YYYY-MM-DD HH:MM ZONE, method'.")
mine = {r[0]: r for r in csv.reader(body.splitlines()[1:]) if r}; head = next(csv.reader(body.splitlines()))
print("prediction:", first.lstrip("# ")); print("fingerprint:", hashlib.sha256(text.encode()).hexdigest())
print("compared:", datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z"))
rows = list(csv.DictReader(open(real, encoding="utf-8"))); key = list(rows[0])[0]; groups, words, missing = {}, {}, 0
for r in rows:
    m = mine.get(r[key])
    if m is None: missing += 1; continue
    for c, v in zip(head[1:], m[1:]):
        if c not in r or r[c] == "" or v == "" or c == "coefficient": continue
        name = r["coefficient"] if "coefficient" in r else c
        try: pair = (float(v), float(r[c]))
        except ValueError: words.setdefault(name, []).append(v.strip().lower() == r[c].strip().lower())
        else: groups.setdefault(name, []).append(pair)
print("measured rows without a prediction:", missing)
for n, p in groups.items():
    e = [a-b for a, b in p]; size = sum(abs(b) for _, b in p)/len(p)
    print(f"{n}: {len(p)} values | average error {sum(e)/len(e):+.4g} | typical (root-mean-square) error {(sum(x*x for x in e)/len(e))**.5:.4g}"
          f" | largest {max(e, key=abs):+.4g} | typical error is {100*(sum(x*x for x in e)/len(e))**.5/size:.1f}% of the average measured size")
for n, p in words.items(): print(f"{n}: {sum(p)} of {len(p)} match")
