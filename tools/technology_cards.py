"""Checks the technology cards. Standard library only.

python3 tools/technology_cards.py check [FILE.json ...]
"""
from __future__ import annotations

import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CARDS = ROOT / "data/technologies/cards"
LIMITS = {"name": 60, "group": 40, "what": 220, "benefit": 240, "use": 200, "catch": 200, "first_test": 180,
          "evidence_note": 160, "rights_note": 160}
CHOICES = {"evidence": "ABCDX", "rights": ["open", "expired", "patented", "mixed", "unknown"], "ready": ["now", "soon", "later", "watch"],
           "when": ["first aircraft", "test aircraft", "later aircraft", "ground", "design tool"], "ai_or_printing": ["ai", "printing", "both", "neither"]}


def load(files=None):
    cards = []
    for f in files or sorted(CARDS.glob("*.json")):
        for c in json.loads(pathlib.Path(f).read_text(encoding="utf-8")):
            cards.append(dict(c, _file=pathlib.Path(f).name))
    return cards


def faults(cards):
    out, ids, names = [], {}, {}
    for i, c in enumerate(cards):
        tag = f"{c['_file']} {c.get('id', f'card {i + 1}')}"
        bad = lambda text: out.append(f"{tag}: {text}")
        for k, n in LIMITS.items():
            v = c.get(k)
            if not isinstance(v, str) or not v.strip(): bad(f"{k} is missing")
            elif len(v) > n: bad(f"{k} has {len(v)} characters; the limit is {n}")
        for k, allowed in CHOICES.items():
            if c.get(k) not in list(allowed): bad(f"{k} is {c.get(k)!r}; use one of {', '.join(allowed)}")
        for k in ("checker_note", "open_route"):
            if len(c.get(k) or "") > 200: bad(f"{k} is over 200 characters")
        if not re.fullmatch(r"[A-Z]{3}-\d{3}", c.get("id", "")): bad("id should look like PRP-001")
        if any(not re.fullmatch(r"P([1-9]|10)", p) for p in c.get("problems", ["?"])): bad("problems should be a list such as [\"P1\"]")
        s = c.get("sources") or []
        if not 1 <= len(s) <= 4: bad("give one to four sources")
        for x in s:
            if not re.match(r"https?://\S+\.\S+", x.get("url", "")) or not x.get("title") or not isinstance(x.get("opened"), bool): bad("each source needs title, url and opened (true or false)")
        if c.get("evidence") in ("A", "B") and not any(x.get("opened") is True for x in s): bad("grade A or B needs at least one source that was opened")
        for seen, key, what in ((ids, c.get("id"), "id"), (names, c.get("name", "").lower(), "name")):
            if key in seen: bad(f"{what} already used in {seen[key]}")
            seen[key] = tag
    return out


if __name__ == "__main__":
    if sys.argv[1:2] != ["check"]: sys.exit(__doc__)
    cards = load(sys.argv[2:]); f = faults(cards)
    todo = [c.get("id") for c in cards if c.get("rights") in ("patented", "mixed", "unknown") and not c.get("open_route")]
    if todo: print(f"Note for checkers: {len(todo)} cards still need an open_route: {' '.join(map(str, todo[:40]))}")
    print("\n".join(f[:80]) or "No faults."); print(f"{len(cards)} cards, {len(f)} faults"); sys.exit(bool(f))
