"""Makes the printable technology cards, plus one spreadsheet and one JSON file with the same data.

uv run --group cards python tools/technology_cards_pdf.py
"""
import csv, io, json, pathlib, re, sys, time
from collections import Counter
from xml.sax.saxutils import escape
from reportlab.lib.colors import HexColor as C, white
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle as Style
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from technology_cards import ROOT, load, faults

HERE = pathlib.Path(__file__).parent
for n, f in (("Body", "Regular"), ("Bold", "SemiBold")): pdfmetrics.registerFont(TTFont(n, str(HERE / f"fonts/IBMPlexSans-{f}.ttf")))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="Bold", italic="Body", boldItalic="Bold")
W, H = letter; M = 26; GAP = 12; CW = (W - 2 * M - GAP) / 2; TOP, FOOT = 40, 24; CH = (H - TOP - FOOT - GAP - 6) / 2
INK, SOFT, PAPER, NAVY, CORAL = C("#16323F"), C("#5B7480"), C("#F4F1EA"), C("#09263E"), C("#E8593B")
FIELDS = {"propellers": ("Propellers and quiet propulsion", "#0B6E7F"), "engines": ("Engines, fuel saving and emissions", "#B5471F"), "electric": ("Electric power, batteries and solar", "#B07A00"),
          "hydrogen": ("Hydrogen and other energy", "#2F6FB3"), "aerodynamics": ("Aerodynamics", "#3F7F55"), "water": ("Hulls, water and salt", "#155A8A"), "printing": ("3D printing", "#A33A63"),
          "structures": ("Structures and inspection", "#6B4E9B"), "ai-engineering": ("AI engineering", "#37474F"), "avionics": ("Avionics and autonomy", "#00695C"), "mission": ("Cargo, rescue and ground support", "#7A5C2E"),
          "overlooked": ("Overlooked and unusual ideas", "#8A2F2F")}
GRADES = {"A": ("In regular use", "#2E7D4F"), "B": ("Independently measured", "#2F6FB3"), "C": ("Developer's result", "#B07A00"), "D": ("Claim only", "#8B8B8B"), "X": ("Tests disagree", "#B3261E")}
RIGHTS = {"open": "Open licence", "expired": "Patent expired", "patented": "Patented", "mixed": "Mixed rights", "unknown": "Rights not checked"}
READY = {"now": "Ready now", "soon": "By about 2029", "later": "Later", "watch": "Watch"}
AI = {"ai": "AI", "printing": "3D printing", "both": "AI + 3D printing"}


def fit(c, text, x, top, width, room, size=7.7, colour=INK, lead=1.23, align=0, floor=5.6):
    """Draw text, shrinking it until it fits the room. Returns the height used."""
    while True:
        p = Paragraph(text, Style("s", fontName="Body", fontSize=size, leading=size * lead, textColor=colour, alignment=align)); _, h = p.wrap(width, 1000)
        if h <= room or size <= floor: break
        size -= .2
    p.drawOn(c, x, top - h); return h


def chip(c, x, y, text, fill, ink=white, size=6.4):
    w = pdfmetrics.stringWidth(text, "Bold", size) + 9
    c.setFillColor(fill); c.roundRect(x, y, w, size + 5.4, 3, stroke=0, fill=1); c.setFillColor(ink); c.setFont("Bold", size); c.drawString(x + 4.5, y + 3.6, text); return w + 4


def card(c, d, x, y, rank=None):
    title, colour = FIELDS[pathlib.Path(d["_file"]).stem]; colour = C(colour)
    c.setFillColor(white); c.setStrokeColor(C("#D5D0C4")); c.setLineWidth(.7); c.roundRect(x, y, CW, CH, 8, fill=1, stroke=1)
    head = 46; c.setFillColor(colour); c.roundRect(x, y + CH - head, CW, head, 8, stroke=0, fill=1); c.rect(x, y + CH - head, CW, 10, stroke=0, fill=1)
    c.setFillColor(white); c.setFont("Bold", 7); c.drawString(x + 10, y + CH - 13, f"{d['id']}   {d['group']}")
    if rank: c.setFont("Bold", 7); c.drawRightString(x + CW - 44, y + CH - 13, f"PICK {rank}")
    fit(c, f"<b>{escape(d['name'])}</b>", x + 10, y + CH - 17, CW - 58, 27, 11.5, white, 1.08)
    g, gc = GRADES[d["evidence"]]; c.setFillColor(white); c.circle(x + CW - 23, y + CH - 23, 15, stroke=0, fill=1); c.setFillColor(C(gc)); c.setFont("Bold", 17); c.drawCentredString(x + CW - 23, y + CH - 29, d["evidence"])
    c.bookmarkPage(d["id"]); yy = y + CH - head - 16; xx = x + 10
    xx += chip(c, xx, yy, READY[d["ready"]], INK); xx += chip(c, xx, yy, d["when"].capitalize(), SOFT)
    xx += chip(c, xx, yy, RIGHTS[d["rights"]], C("#2E7D4F") if d["rights"] in ("open", "expired") else C("#B3261E") if d["rights"] == "patented" else C("#8A7A55"))
    if d["ai_or_printing"] in AI and xx < x + CW - 60: xx += chip(c, xx, yy, AI[d["ai_or_printing"]], CORAL)
    t = yy - 6; bottom = y + 40; label = lambda s, k: f"<font name='Bold' color='#{colour.hexval()[2:]}'>{s}</font> {escape(d[k])}"
    blocks = [escape(d["what"]), label("Reported gain.", "benefit"), label("For our aircraft.", "use"), label("Watch out.", "catch"), label("First test.", "first_test"),
              f"<font color='#5B7480'><b>Evidence {d['evidence']}, {g.lower()}.</b> {escape(d['evidence_note'])} <b>Rights.</b> {escape(d['rights_note'])}</font>"]
    if d.get("open_route"): blocks.insert(5, f"<font name='Bold' color='#2E7D4F'>Open route.</font> {escape(d['open_route'])}")
    size = 7.9
    while True:
        ps = [Paragraph(b, Style("b", fontName="Body", fontSize=size - (.6 if i == len(blocks) - 1 else 0), leading=(size - (.6 if i == len(blocks) - 1 else 0)) * 1.24, textColor=INK)) for i, b in enumerate(blocks)]
        hs = [q.wrap(CW - 20, 1000)[1] for q in ps]
        if sum(hs) + 4 * len(hs) <= t - bottom or size < 5.6: break
        size -= .15
    gap = min(8, (t - bottom - sum(hs)) / len(hs))
    for q, h in zip(ps, hs): q.drawOn(c, x + 10, t - h); t -= h + gap
    c.setStrokeColor(C("#E3DED2")); c.line(x + 10, y + 36, x + CW - 10, y + 36)
    links = "  ".join(f"<a href='{escape(s['url'], {chr(39): '%27'})}' color='#1F5FA8'>[{i}] {escape(s['title'])[:70]}</a>" for i, s in enumerate(d["sources"], 1))
    fit(c, links, x + 10, y + 33, CW - 20 - (46 if d["problems"] else 0), 27, 6.2, INK, 1.15, floor=4.4)
    c.setFont("Bold", 6.4); c.setFillColor(SOFT); c.drawRightString(x + CW - 10, y + 8, " ".join(d["problems"]))


def page(c, title, colour, n):
    c.setFillColor(PAPER); c.rect(0, 0, W, H, stroke=0, fill=1); c.setFillColor(colour); c.rect(0, H - 26, W, 26, stroke=0, fill=1)
    c.setFillColor(white); c.setFont("Bold", 11); c.drawString(M, H - 18, title); c.setFillColor(SOFT); c.setFont("Body", 7)
    c.drawString(M, 11, "Early research cards. A grade describes evidence, not suitability. Rights notes are not legal advice."); c.drawRightString(W - M, 11, str(n))


def printable(cards):
    """Stop if the font lacks a character. A missing minus sign once turned 10⁻³ into 10³."""
    have = pdfmetrics.getFont("Body").face.charToGlyph; small = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789"); lost = {}
    def clean(v, d):
        if isinstance(v, str):
            v = re.sub("⁻([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "^-" + m[1].translate(small), v).translate({0x2011: "-", 0x202f: " ", 0x2009: " ", 0x200b: None, 0xfeff: None})
            for ch in v:
                if ord(ch) not in have and ch != "\n": lost.setdefault(ch, d["id"])
            return v
        return [clean(x, d) for x in v] if isinstance(v, list) else {k: clean(x, d) for k, x in v.items()} if isinstance(v, dict) else v
    cards = [clean(d, d) for d in cards]
    if lost: sys.exit(f"The font cannot print these characters: {lost}")
    return cards


def main():
    cards = [d for k in FIELDS for d in load() if pathlib.Path(d["_file"]).stem == k]; f = faults(cards)
    if f: sys.exit("Fix these first:\n" + "\n".join(f[:20]))
    cards = printable(cards)
    pk = ROOT / "data/technologies/picks.json"; extra = json.loads(pk.read_text()) if pk.exists() else {"picks": [], "combinations": []}
    ranks = {p["id"]: p["rank"] for p in extra["picks"]}; by = {d["id"]: d for d in cards}; out = ROOT / "docs/technology-cards.pdf"
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=letter); stamp = time.strftime("%d %B %Y").lstrip("0"); c.setTitle("Technology cards"); c.setSubject(f"{len(cards)} technologies for an amphibious cargo aircraft"); n = 1
    # cover
    c.setFillColor(NAVY); c.rect(0, 0, W, H, stroke=0, fill=1); iw = H * .42 * 1800 / 820
    c.saveState(); q = c.beginPath(); q.rect(0, H * .58, W, H * .42); c.clipPath(q, stroke=0); c.drawImage(str(ROOT / "docs/images/hero.jpg"), -iw * .15, H * .58, iw, H * .42); c.restoreState()
    c.setFillColor(CORAL); c.rect(0, H * .58 - 5, W, 5, stroke=0, fill=1); c.setFillColor(white); c.setFont("Bold", 40); c.drawString(M + 10, H * .58 - 62, f"{len(cards)} technology cards")
    fit(c, "Ideas, tools and projects from around the world that could help build a better amphibious cargo aircraft.", M + 10, H * .58 - 76, W * .74, 60, 15, C("#CFE3EA"))
    y = H * .58 - 150; count = Counter(pathlib.Path(d["_file"]).stem for d in cards)
    for i, (k, (t, col)) in enumerate(FIELDS.items()):
        x, yy = M + 10 + (i % 2) * 275, y - (i // 2) * 27; c.setFillColor(C(col)); c.roundRect(x, yy - 5, 30, 19, 4, stroke=0, fill=1); c.setFillColor(white); c.setFont("Bold", 10); c.drawCentredString(x + 15, yy, str(count[k]))
        c.setFont("Body", 11); c.drawString(x + 38, yy, t); c.linkAbsolute("", k, (x, yy - 6, x + 260, yy + 15))
    c.setFillColor(C("#9FBCC8")); c.setFont("Body", 9); c.drawString(M + 10, 40, f"Researched and checked by AI agents, {stamp}. A person should open the source before relying on a card."); c.showPage(); n += 1
    # how to read
    page(c, "How to read a card", NAVY, n); c.bookmarkPage("read"); c.addOutlineEntry("How to read a card", "read"); y = H - 50
    y -= fit(c, "Each card covers one technology. The coloured band shows its field, and the large letter shows how strong the evidence is for the reported gain.", M, y, W - 2 * M, 60, 11) + 16
    for g, (t, col) in GRADES.items():
        c.setFillColor(C(col)); c.circle(M + 13, y - 11, 13, stroke=0, fill=1); c.setFillColor(white); c.setFont("Bold", 14); c.drawCentredString(M + 13, y - 16, g)
        long = {"A": "People already use it on aircraft, boats, vehicles or in industry.", "B": "Someone other than the maker measured it and published the result.", "C": "The developer reported it, or it rests on one study or simulation.", "D": "The gain is claimed, but we found no adequate measurements.", "X": "Independent tests contradict the main claim."}[g]
        fit(c, f"<b>{t}.</b> {long}", M + 36, y - 4, W - 2 * M - 36, 30, 10.5); y -= 34
    y -= 6
    for t in ("<b>Rights</b> show what our search found: an open licence, an expired patent, a current patent, a mixture, or not checked. A patent lawyer should confirm anything we plan to use.",
              "<b>P1 to P10</b> at the bottom of a card point to the project's problem list: weight, hull drag, ramp leaks, flutter, water loads, spray, balance, printed parts, takeoff thrust and energy storage.",
              "<b>First test</b> is a cheap way to learn whether the idea helps us. It is not a safety approval.",
              "<b>For AI tools and spreadsheets:</b> the same data is attached to this PDF as catalog.json and catalog.csv, and is in the project's data/technologies folder. Each card has a fixed code, such as PRP-001."): y -= fit(c, t, M, y, W - 2 * M, 80, 10.5) + 11
    mix = Counter(d["evidence"] for d in cards); tot = max(1, len(cards)); x = M; y -= 26; c.setFillColor(INK); c.setFont("Bold", 11); c.drawString(M, y + 20, "Evidence across the whole collection")
    for g, (t, col) in GRADES.items():
        w = (W - 2 * M) * mix[g] / tot; c.setFillColor(C(col)); c.rect(x, y - 16, w, 26, stroke=0, fill=1)
        if w > 22: c.setFillColor(white); c.setFont("Bold", 10); c.drawCentredString(x + w / 2, y - 7, f"{g} {mix[g]}")
        x += w
    c.showPage(); n += 1
    if extra["picks"]:
        page(c, "Best picks for this project", CORAL, n); c.bookmarkPage("picks"); c.addOutlineEntry("Best picks", "picks"); y = H - 44; half = (len(extra["picks"]) + 1) // 2; step = (H - 80) / half
        for i, p in enumerate(sorted(extra["picks"], key=lambda p: p["rank"])):
            d = by[p["id"]]; x = M + (i // half) * (CW + GAP); yy = y - (i % half) * step; col = C(FIELDS[pathlib.Path(d["_file"]).stem][1])
            c.setFillColor(white); c.roundRect(x, yy - step + 7, CW, step - 6, 6, stroke=0, fill=1); c.setFillColor(col); c.roundRect(x, yy - step + 7, 26, step - 6, 6, stroke=0, fill=1); c.setFillColor(white); c.setFont("Bold", 14); c.drawCentredString(x + 13, yy - step / 2 - 2, str(p["rank"]))
            fit(c, f"<b>{escape(d['name'])}</b> <font color='#5B7480' size='7'>{d['id']}, evidence {d['evidence']}</font><br/>{escape(p['why'])}", x + 33, yy - 3, CW - 40, step - 10, 8.6); c.linkAbsolute("", d["id"], (x, yy - step + 7, x + CW, yy))
        c.showPage(); n += 1
    if extra["combinations"]:
        page(c, "Ideas that work better together", CORAL, n); c.bookmarkPage("combos"); c.addOutlineEntry("Combinations", "combos"); step = min(110, (H - 80) / len(extra["combinations"])); y = H - 44
        for p in extra["combinations"]:
            c.setFillColor(white); c.roundRect(M, y - step + 8, W - 2 * M, step - 8, 7, stroke=0, fill=1); names = ", ".join(f"<a href='#{i}' color='#1F5FA8'>{escape(by[i]['name'])} ({i})</a>" if i in by else i for i in p["ids"])
            fit(c, f"<b><font size='11'>{escape(p['name'])}</font></b><br/>{names}<br/>{escape(p['why'])} <b>First test.</b> {escape(p['first_test'])}", M + 12, y - 5, W - 2 * M - 24, step - 16, 8.8, lead=1.3); y -= step
        c.showPage(); n += 1
    for k, (t, col) in FIELDS.items():
        mine = [d for d in cards if pathlib.Path(d["_file"]).stem == k]
        for i in range(0, len(mine), 4):
            page(c, t, C(col), n)
            if i == 0: c.bookmarkPage(k); c.addOutlineEntry(t, k)
            for j, d in enumerate(mine[i:i + 4]): card(c, d, M + (j % 2) * (CW + GAP), H - TOP + 4 - CH - (j // 2) * (CH + GAP), ranks.get(d["id"]))
            c.showPage(); n += 1
    c.save()
    clean = [{k: v for k, v in dict(field=pathlib.Path(d["_file"]).stem, **d, pick=ranks.get(d["id"])).items() if k != "_file"} for d in cards]
    js = json.dumps(clean, indent=1, ensure_ascii=False); s = io.StringIO(); cols = ["id", "field"] + [k for k in clean[0] if k not in ("id", "field", "sources")] + ["sources"]; w = csv.DictWriter(s, cols, extrasaction="ignore", restval=""); w.writeheader()
    for d in clean: w.writerow(dict(d, problems=" ".join(d["problems"]), sources=" ".join(x["url"] for x in d["sources"])))
    D = ROOT / "data/technologies"; (D / "catalog.json").write_text(js, encoding="utf-8"); (D / "catalog.csv").write_text(s.getvalue(), encoding="utf-8", newline="")
    from pypdf import PdfReader, PdfWriter
    pw = PdfWriter(clone_from=PdfReader(io.BytesIO(buf.getvalue()))); pw.add_attachment("catalog.json", js.encode()); pw.add_attachment("catalog.csv", s.getvalue().encode()); pw.compress_identical_objects(); pw.write(str(out))
    print(f"{len(cards)} cards on {n - 1} pages: {out.relative_to(ROOT)} ({out.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__": main()
