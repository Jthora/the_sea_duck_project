"""Three-view drawing of the concept shape, traced from flat Blender renders.

python models/concept/drawing.py FOLDER_WITH_front_side_top_PNGS OUTPUT.png
"""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
src, out = pathlib.Path(sys.argv[1]), sys.argv[2]
root = pathlib.Path(__file__).resolve().parents[2]
B = json.loads((root / "output/concept/checks.json").read_text())["span_m"]
W, H = 1800, 1130
NAVY, LINE, DIM, CORAL = (9, 38, 62), (226, 240, 246), (120, 186, 208), (255, 122, 84)
def font(size, bold=False):
    for f in ("IBMPlexMono-%s.otf" % ("SemiBold" if bold else "Regular"),):
        p = pathlib.Path.home() / "Library/Fonts" / f
        if p.exists(): return ImageFont.truetype(str(p), size)
    return ImageFont.load_default(size)
im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
for i in range(0, W, 25): d.line((i, 0, i, H), fill=(14, 48, 75) if i % 125 else (20, 60, 90))
for i in range(0, H, 25): d.line((0, i, W, i), fill=(14, 48, 75) if i % 125 else (20, 60, 90))
def view(name, scale):
    """White outlines where neighbouring pixels differ. Returns picture and pixels per metre."""
    a = np.asarray(Image.open(src / f"{name}.png").convert("RGB")).astype(int)
    e = np.zeros(a.shape[:2], bool)
    e[:, 1:] |= np.abs(np.diff(a, axis=1)).sum(2) > 6; e[1:] |= np.abs(np.diff(a, axis=0)).sum(2) > 6
    e[:, :-1] |= e[:, 1:]; e[:-1] |= e[1:]
    m = Image.fromarray((e * 255).astype("uint8")); body = Image.fromarray(((a.sum(2) > 0) * 30).astype("uint8"))
    s = (int(m.width * scale), int(m.height * scale))
    return m.resize(s, Image.LANCZOS), body.resize(s), a.shape[1] / (1.06 * B) * scale
def put(name, cx, cy, scale):
    m, body, k = view(name, scale); at = (int(cx - m.width / 2), int(cy - m.height / 2))
    im.paste(Image.new("RGB", m.size, DIM), at, body); im.paste(Image.new("RGB", m.size, LINE), at, m); return k
def dim(x1, y1, x2, y2, text, tick=9):
    d.line((x1, y1, x2, y2), fill=DIM, width=2)
    for x, y in ((x1, y1), (x2, y2)): d.line((x - (0 if x1 != x2 else tick), y - (tick if x1 != x2 else 0), x + (0 if x1 != x2 else tick), y + (tick if x1 != x2 else 0)), fill=DIM, width=2)
    f = font(22); w = d.textlength(text, f); x, y = (x1 + x2) / 2, (y1 + y2) / 2
    if x1 != x2: d.rectangle((x - w / 2 - 8, y - 15, x + w / 2 + 8, y + 15), fill=NAVY); d.text((x - w / 2, y - 14), text, DIM, f)
    else: d.text((x + 14, y - 14), text, DIM, f)
both = lambda m: f"{m:.1f} m / {m / .3048:.0f} ft"
k = put("top", 480, 590, .56)
half = .5 * B * k; dim(480 - half, 1050, 480 + half, 1050, both(B))
k = put("side", 1330, 390, .56); z = lambda h: 390 - (h - .15) * B * k; xs = lambda x: 1330 - (x - .44) * B * k
dim(xs(.87), z(-.045), xs(0), z(-.045), both(.87 * B)); dim(xs(-.018), z(0), xs(-.018), z(.268), "")
d.text((xs(-.018) - 200, z(.268) - 34), both(.268 * B) + " tall", DIM, font(22))
px, h = xs(.60), 1.8 * k                                # person, 1.8 m, for scale
d.ellipse((px - .13 * k, z(0) - h, px + .13 * k, z(0) - h + .26 * k), fill=CORAL)
d.rounded_rectangle((px - .24 * k, z(0) - h + .3 * k, px + .24 * k, z(0) - .8 * k), int(.1 * k), fill=CORAL)
for s in (-1, 1): d.rectangle((px + s * .13 * k - .08 * k, z(0) - .85 * k, px + s * .13 * k + .08 * k, z(0)), fill=CORAL)
d.text((px - 30, z(0) - h - 34), "1.8 m", CORAL, font(20))
k = put("front", 1330, 800, .56)
z = lambda h: 800 - (h - .15) * B * k
dim(1330 - .155 * B * k, z(-.04), 1330 + .155 * B * k, z(-.04), f"booms {.31 * B:.1f} m")
d.text((48, 40), "CONCEPT 0.1", LINE, font(46, True)); d.text((50, 100), "Early shape for discussion. Not a design to build.", DIM, font(22))
d.text((905, 1060), "Drawn from models/concept/concept.py", DIM, font(22)); d.rectangle((14, 14, W - 15, H - 15), outline=DIM, width=2)
im.quantize(96, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(out, optimize=True)
