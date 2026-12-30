"""Checks the project's documents. Broken links fail; style notes are only suggestions.

python3 tools/check_docs.py            front documents and all links
python3 tools/check_docs.py --reports  style notes for the research reports too
"""
import pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "output", "references", "external", "node_modules"}
STYLE = [
    (r"—", "long dash"),
    (r"\b(seamless(ly)?|leverag(e|ing)|unlock(s|ing)?|robust|genuinely|game.chang\w+|cutting.edge|delve|load-bearing)\b", "stock phrase"),
    (r"\b(it'?s|this is|that'?s) not (just|only|merely)\b", "sets up a contrast"),
    (r"\b(the honest (truth|answer|caveat)|here'?s the thing|the part that matters|worth noting)\b", "announces importance"),
]

def files():
    for p in sorted(ROOT.rglob("*.md")):
        if not SKIP & set(p.relative_to(ROOT).parts): yield p

def anchors(text):
    return {re.sub(r"[^\w\- ]", "", h.lower()).strip().replace(" ", "-") for h in re.findall(r"^#+ (.+)$", text, re.M)}

broken, notes, private = [], [], []
for p in files():
    rel = p.relative_to(ROOT); text = p.read_text()
    plain = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
    for target in re.findall(r"\]\(<?([^)\s>]+)>?\)", plain):
        if re.match(r"[a-z]+:", target): continue
        path, _, frag = urllib.parse.unquote(target).partition("#")
        dest = (p.parent / path).resolve() if path else p
        if not dest.exists(): broken.append(f"{rel}: {target}")
        elif frag and dest.suffix == ".md" and frag not in anchors(dest.read_text()): broken.append(f"{rel}: no heading for {target}")
    if rel.parts[0] == ".claude" or ("research" in rel.parts and "--reports" not in sys.argv): continue
    for n, line in enumerate(text.splitlines(), 1):
        notes += [f"{rel}:{n}: {why}" for rx, why in STYLE if re.search(rx, line, re.I)]
terms = ROOT / ".private-terms"   # optional, personal, ignored by Git: one pattern per line
if terms.exists():
    rx = re.compile("|".join(f"(?:{t})" for t in terms.read_text().splitlines() if t.strip() and t[0] != "#"), re.I)
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if SKIP & set(rel.parts) or not p.is_file() or p.name in (".private-terms", "CLAUDE.local.md"): continue
        if p.suffix not in {".md", ".py", ".json", ".csv", ".sdoc", ".yml", ".toml", ".sh", ".svg", ".txt", ".jsonl", ""}: continue
        for n, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            m = rx.search(line)
            if m: private.append(f"{rel}:{n}: ...{line[max(0, m.start() - 50):m.end() + 40].strip()}...")
print("\n".join(notes[:60]) or "No style notes.")
print(f"\n{len(broken)} broken links" + "".join("\n  " + b for b in broken))
if private: print(f"\n{len(private)} private details in shared files" + "".join("\n  " + x for x in private))
sys.exit(bool(broken or private))
