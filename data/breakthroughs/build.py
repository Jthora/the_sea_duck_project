"""Check every breakthrough card and build the roster index.

    python3 data/breakthroughs/build.py        under a second; writes catalog.csv and roster.md, prints problems

Standard Python only.
"""
import csv, collections, json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
KEYS = ["id", "name", "breakthrough", "serves", "parameter", "today_limit", "mechanism", "how", "depends_on", "status", "evidence", "gain", "cargo_effect_kg", "limits", "conflicts", "our_side",
        "prepare_now", "free_test", "later_test", "kill", "rights", "rights_note", "maturity", "earliest_year", "sources"]
EVIDENCE = ["measured", "measured, source not read", "maker's claim", "study", "target", "idea"]; SIDE = ["ours", "both", "piggyback"]
TITLES = {"tank-structure": "Hydrogen tank structure and insulation", "hydrogen-handling": "Hydrogen handling, boil-off and gauging", "fuel-cell-stack": "Fuel cell stacks", "fuel-cell-system": "Fuel cell systems",
          "thermal": "Cooling and heat", "electric-machines": "Motors and drives", "power-network": "Power network and storage", "turboprops": "Turboprops, hydrogen and kerosene",
          "airframe": "Airframe and integration", "safety-certification-supply": "Safety, certification, manufacturing and supply"}


def load():
    cards, bad = [], []
    for p in sorted(HERE.glob("*.json")):
        if p.name == "review.json": continue
        try: rows = json.load(open(p))
        except ValueError as e: bad.append(f"{p.name}: does not parse ({e})"); continue
        for c in rows:
            miss = [k for k in KEYS if k not in c]
            if miss: bad.append(f'{c.get("id", "?")}: missing {", ".join(miss)}')
            if c.get("evidence") not in EVIDENCE: bad.append(f'{c.get("id")}: evidence "{c.get("evidence")}"')
            if c.get("our_side") not in SIDE: bad.append(f'{c.get("id")}: our_side "{c.get("our_side")}"')
            if c.get("rights") == "patented" and "lawyer" not in str(c.get("rights_note", "")): bad.append(f'{c.get("id")}: patented without a lawyer note')
            c["_file"] = p.stem; cards.append(c)
    ids = collections.Counter(c.get("id") for c in cards); bad += [f"{i}: id used {n} times" for i, n in ids.items() if n > 1]
    review = json.load(open(HERE / "review.json"))["cards"]
    for c in cards:
        c["_r"] = review.get(c.get("id"), {}); bad += [] if c["_r"] else [f'{c.get("id")}: not in review.json']
    here = set(ids); named = lambda c: set(re.findall(r"\b(?:HS|HF|FS|FB|TM|EM|EN|TP|AF|SC)-\d{3}\b", json.dumps({k: v for k, v in c.items() if k != "checker_note"})))
    bad += [f'{c["id"]}: names {i}, which does not exist' for c in cards for i in sorted(named(c) - here)]; return cards, bad


def cargo(c):
    e = c.get("cargo_effect_kg"); return f"{e[0]:,} to {e[1]:,}" if isinstance(e, list) and len(e) == 2 and all(isinstance(x, (int, float)) for x in e) else ""


if __name__ == "__main__":
    cards, bad = load()
    with open(HERE / "catalog.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "name", "subject", "serves", "parameter", "evidence", "maturity", "our_side", "earliest_year", "cargo_effect_kg", "counts_as", "kind", "rivals", "aircraft_use", "outside_source_read", "rights", "breakthrough"])
        for c in cards: w.writerow([c["id"], c["name"], TITLES.get(c["_file"], c["_file"]), " ".join(c.get("serves", [])), c.get("parameter"), c.get("evidence"), c.get("maturity"), c.get("our_side"), c.get("earliest_year"), cargo(c), c["_r"].get("counts_as"), c["_r"].get("kind"), "; ".join(c["_r"].get("rivals", [])), c["_r"].get("aircraft_use", ""), c["_r"].get("outside_source_read"), c.get("rights"), c.get("breakthrough")])
    out = [f"# Breakthrough roster: {len(cards)} cards", "", "Built by `build.py` from the card files in this folder. Each card explains why a breakthrough works, how it is built, what it depends on, a free test and its patent route. Open the JSON file for the full card.", "",
           "**Do not add the cargo figures together.** Many cards are rivals for the same job, and many explain how to reach a value that the design already assumes (marked *assumed*). `review.json` lists the rival groups.", "",
           "Kind: *frontier* means nobody has shown the key effect in usable conditions, *development* means it was shown elsewhere but not in the form we need, and *practice* means a known method. The [unsolved problems](../../docs/research/breakthrough-think-tank/frontier.md) are explained in full.", "",
           "Evidence: *measured*, *measured, source not read* (known only from a search summary), *maker's claim*, *study* (a published calculation), *target* or *idea* (published but untested). *Ours* means we can design it; *piggyback* means others develop it and we prepare for it.", ""]
    for stem, title in TITLES.items():
        rows = [c for c in cards if c["_file"] == stem]
        if not rows: continue
        out += [f"## {title} ({len(rows)})", "", f"File: [{stem}.json]({stem}.json)", "", "| Card | What it makes possible | Kind | Helps | Evidence | Side | Cargo, kg |", "|---|---|---|---|---|---|---|"]
        out += [f'| {c["id"]} {c["name"]} | {str(c.get("breakthrough", "")).replace("|", "/")} | {c["_r"].get("kind")} | {" ".join(c.get("serves", []))} | {c.get("evidence")} | {c.get("our_side")} | {cargo(c)}{" *assumed*" if cargo(c) and c["_r"].get("counts_as", "").startswith("part") else ""} |' for c in rows] + [""]
    (HERE / "roster.md").write_text("\n".join(out))
    n = collections.Counter
    print(len(cards), "cards;", dict(n(c["_file"] for c in cards))); print("evidence", dict(n(c.get("evidence") for c in cards))); print("side", dict(n(c.get("our_side") for c in cards))); print("maturity", dict(n(c.get("maturity") for c in cards)))
    print("kind", dict(n(c["_r"].get("kind") for c in cards)))
    print("problems:", len(bad)); [print(" ", b) for b in bad[:40]]
