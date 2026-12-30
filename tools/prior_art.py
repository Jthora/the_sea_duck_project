"""Check the project's prior-art disclosures, index them and record their fingerprints.

    python3 tools/prior_art.py             check docs/prior-art/PA-*.md, write index.md and manifest.json
    python3 tools/prior_art.py --urls      also print each file's permanent GitHub address at the current commit
    python3 tools/prior_art.py --archive   send those addresses to the Wayback Machine. Only with a maintainer's approval

Standard Python only. See docs/prior-art/README.md.
"""
import csv, datetime, hashlib, json, pathlib, re, subprocess, sys, time, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]; DIR = ROOT / "docs/prior-art"
FIELDS = ["Disclosure number and version", "Written", "Technical field", "Licence"]
SECTIONS = ["Summary", "The problem", "What already exists", "Drawings", "How it is built and how it works", "Sizes and settings", "Variations", "Worked examples", "Test results", "Summary statements", "Use of AI", "Notice"]


def check(p):
    t = p.read_text(); bad = []
    for f in FIELDS:
        m = re.search(rf"^\| {re.escape(f)} \| (.*) \|$", t, re.M)
        if not m or not m.group(1).strip() or m.group(1).strip().startswith("["): bad.append(f"field not filled: {f}")
    if p.name.startswith("PA-"): bad += [f"missing section {s}" for s in SECTIONS if not re.search(rf"^## (?:\d+\. )?{re.escape(s)}", t, re.M)]
    if re.search(r"\[(?:Summary|Problem|Text|Steps|Title and link|One line|Part|Material|What it does| )\]", t): bad.append("template text left in")
    if "Checklist before publishing" in t: bad.append("checklist still in the file")
    title = t.splitlines()[0].lstrip("# ").strip(); words = re.search(r"^\| Search words \| (.*) \|$", t, re.M)
    written = re.search(r"^\| Written \| (.*) \|$", t, re.M)
    return dict(file=p.name, title=title, written=written.group(1) if written else "", words=words.group(1) if words else "", sha256=hashlib.sha256(p.read_bytes()).hexdigest(), problems=bad)


def git(*a): return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout.strip()


if __name__ == "__main__":
    rows = [check(p) for p in sorted(DIR.glob("PA-*.md")) + sorted(DIR.glob("ideas-*.md"))]
    for r in rows:
        for b in r["problems"]: print(f'{r["file"]}: {b}')
    out = ["# Published disclosures", "", "Built by `tools/prior_art.py`. Each is public earlier work that anyone may build on. See the [guide](README.md).", "", "| Disclosure | Written | Search words |", "|---|---|---|"]
    out += [f'| [{r["title"]}]({r["file"]}) | {r["written"]} | {r["words"]} |' for r in rows] or ["| None yet | | |"]
    (DIR / "index.md").write_text("\n".join(out) + "\n")
    figs = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(DIR.glob("PA-*.svg"))}
    (DIR / "manifest.json").write_text(json.dumps({**{r["file"]: r["sha256"] for r in rows}, **figs}, indent=1) + "\n")
    print(len(rows), "disclosures,", sum(bool(r["problems"]) for r in rows), "with problems")
    if "--urls" in sys.argv or "--archive" in sys.argv:
        base = git("remote", "get-url", "origin").removesuffix(".git"); sha = git("rev-parse", "HEAD")
        if git("status", "--porcelain", "docs/prior-art"): sys.exit("Commit and push docs/prior-art first, so the addresses show what was published.")
        log = DIR / "archive-log.csv"; new = not log.exists(); have = set()                      # files whose present text already has a dated copy
        for x in ([] if new else csv.DictReader(open(log))):
            m = re.search(r"/([0-9a-f]{40})/docs/prior-art/(.+)$", x["address"])
            if m and x["result"] == "200" and git("rev-parse", f"{m[1]}:docs/prior-art/{m[2]}") == git("rev-parse", f"HEAD:docs/prior-art/{m[2]}"): have.add(m[2])
        names = [n for n in [r["file"] for r in rows] + ["manifest.json"] if n not in have]; urls = [f"{base}/blob/{sha}/docs/prior-art/{n}" for n in names]; print(len(have), "already archived;", len(urls), "to send"); print("\n".join(urls), flush=True)
        if "--archive" in sys.argv:
            with open(log, "a", newline="") as f:
                w = csv.writer(f)
                if new: w.writerow(["time_utc", "address", "result", "archive_copy"])
                for u in urls:
                    req = urllib.request.Request("https://web.archive.org/save/" + u, headers={"User-Agent": "prior-art-archiver/1.0"})
                    try:
                        with urllib.request.urlopen(req, timeout=120) as r: res, copy = r.status, r.geturl()
                    except Exception as e: res, copy = f"failed: {e}", ""
                    if not copy and "/blob/" in u: urls.append(u.replace("https://github.com/", "https://raw.githubusercontent.com/").replace("/blob/", "/"))      # try the plain-text address as well
                    w.writerow([datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), u, res, copy]); print(res, copy); time.sleep(15)      # the archive limits how fast one address may ask
            print("Also save the whole repository with the form at https://archive.softwareheritage.org/save/ using", base)
