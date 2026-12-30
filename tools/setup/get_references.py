"""Downloads the project's source documents one topic at a time and checks each fingerprint.

python3 tools/setup/get_references.py                 list the topics
python3 tools/setup/get_references.py hydro           download files whose folder or title contains "hydro"
"""
import csv, functools, hashlib, pathlib, re, sys, urllib.parse, urllib.request
from collections import Counter

print = functools.partial(print, flush=True)
ROOT = pathlib.Path(__file__).resolve().parents[2]
rows = [r for f in [ROOT / "data/source-log.csv", *sorted((ROOT / "data/library").glob("*.csv"))]
        for r in csv.DictReader(open(f, encoding="utf-8")) if r["local_file"].startswith("references/") and r["sha256"]]
topic = lambda r: "/".join(r["local_file"].split("/")[1:-1]) or "main"

if len(sys.argv) < 2:
    for name, n in sorted(Counter(map(topic, rows)).items()): print(f"{n:4}  {name}")
    sys.exit("\nAdd a topic or a word from a title to download those files.")

def direct(row):
    """NASA and Zenodo pages have a predictable address for the file itself."""
    link = row["link"]
    z = re.fullmatch(r"https://zenodo\.org/records/(\d+)/?", link)
    if z: return f"https://zenodo.org/records/{z[1]}/files/{urllib.parse.quote(pathlib.Path(row['local_file']).name)}?download=1"
    m = re.fullmatch(r"https://ntrs\.nasa\.gov/citations/(\d+)/?", link)
    return f"https://ntrs.nasa.gov/api/citations/{m[1]}/downloads/{m[1]}.pdf" if m else link

word, failed = " ".join(sys.argv[1:]).lower(), 0
for r in [r for r in rows if word in (topic(r) + " " + r["title"]).lower()]:
    dest = ROOT / r["local_file"]
    good = lambda data: hashlib.sha256(data).hexdigest() == r["sha256"]
    if dest.exists() and good(dest.read_bytes()): print("have  ", r["title"]); continue
    if ROOT / "references" not in dest.resolve().parents: print("SKIP   unsafe path in the log:", r["title"]); failed += 1; continue
    try:
        ask = urllib.request.Request(direct(r), headers={"User-Agent": "Mozilla/5.0 (reference downloader)"})
        data = urllib.request.urlopen(ask, timeout=90).read()
    except Exception as e: print(f"FAILED {r['title']}\n       {e}\n       Open it yourself: {r['link']}"); failed += 1; continue
    if not good(data):
        print(f"CHECK  {r['title']}\n       The link gives a web page or a changed file. Open it yourself: {r['link']}"); failed += 1; continue
    dest.parent.mkdir(parents=True, exist_ok=True); dest.write_bytes(data); print("saved ", r["title"])
sys.exit(bool(failed))
