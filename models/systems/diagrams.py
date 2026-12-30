"""Draws the avionics system diagram and the one-line power diagram as SVG files.

Run:  python3 models/systems/diagrams.py        (plain Python; writes the .svg files and wire_estimates.csv)

Sizes come from electrical_loads.csv, so the drawings follow the table. Proposals for review, not build drawings.
"""
import csv, math, pathlib, sys
from html import escape

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import electrical_sizing as es

INK, DIM, PAPER = "#12313a", "#52676d", "#ffffff"
FILL = {"source": "#ffe3b8", "bus": "#0b5563", "ess": "#c4412a", "load": "#e6f1f3", "sensor": "#e3f3e6", "screen": "#e5e6fa", "alarm": "#fbdcd6", "own": "#f3f3f3"}


class Sheet:
    def __init__(s, w, h, title, sub):
        s.w, s.h, s.lines, s.boxes, s.title = w, h, [], [], title
        s.text(30, 44, title, 26, bold=True); s.text(30, 70, sub, 15, DIM)

    def text(s, x, y, t, size=14, fill=INK, bold=False, anchor="start"):
        s.boxes.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{" font-weight=\"700\"" if bold else ""}>{escape(t)}</text>')

    def box(s, x, y, w, h, kind, head, *body, dash=False):
        dark = kind in ("bus", "ess"); ink = "#fff" if dark else INK
        s.boxes.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{FILL[kind]}" stroke="{INK}" stroke-width="1.5"{" stroke-dasharray=\"6 4\"" if dash else ""}/>')
        n = len(body); y0 = y + h / 2 - n * 8.5 + 5
        s.text(x + w / 2, y0, head, 14, ink, True, "middle")
        for i, b in enumerate(body): s.text(x + w / 2, y0 + 17 * (i + 1), b, 12.5, ink if dark else DIM, False, "middle")

    def line(s, *pts, label=None, at=None, dash=False, width=2, color=INK, arrow=False):
        d = "M" + " L".join(f"{x} {y}" for x, y in pts)
        s.lines.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{" stroke-dasharray=\"6 4\"" if dash else ""}{" marker-end=\"url(#a)\"" if arrow else ""}/>')
        if label:
            x, y = at; w = 7 * len(label) + 8
            s.boxes.append(f'<rect x="{x - w / 2}" y="{y - 11}" width="{w}" height="16" fill="{PAPER}"/>'); s.text(x, y + 2, label, 12, DIM, False, "middle")

    def contactor(s, x, y, name):
        s.boxes.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M{x - 5} {y + 5} L{x + 5} {y - 5}" stroke="{INK}" stroke-width="2"/>'); s.text(x + 17, y + 5, name, 12, DIM)

    def save(s, name):
        (HERE / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="{escape(s.title)}">'
            f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L8 4 L0 8Z" fill="{INK}"/></marker></defs>'
            f'<rect width="100%" height="100%" fill="{PAPER}"/>' + "".join(s.lines + s.boxes) + "</svg>\n")


COPPER = 1.72e-8                 # ohm metre at 20 C
SIZES_MM2 = (0.6, 1, 1.2, 1.9, 3, 5, 9, 15, 19, 25, 34, 42, 54, 67, 85, 107)     # about AWG 20 to 4/0
BREAKERS = (1, 2, 3, 5, 7.5, 10, 15, 20, 25, 35, 50, 80, 100, 150, 200, 225, 300, 400, 500)


def wire(name, amps, length_m, drop_v, wires=1):
    """Smallest copper size that meets the voltage drop. Heating in bundles is NOT checked here.

    drop_v: AC 43.13-1B table 11-6 allows 1 V continuous and 2 V intermittent on a 28 V system.
    length_m is out and back, because a printed or composite skin may not carry return current.
    """
    mm2 = COPPER * 2 * length_m * amps / drop_v * 1e6
    size = next((a for a in SIZES_MM2 if a * wires >= mm2), SIZES_MM2[-1])
    return {"circuit": name, "amps": round(amps, 1), "one_way_length_m": length_m, "allowed_drop_v": drop_v, "needed_mm2": round(mm2, 1),
            "wires_each_way": wires, "size_each_mm2": size, "copper_kg": round(2 * length_m * wires * size * 1e-6 * 8960, 2),
            "breaker_a": next(b for b in BREAKERS if b >= 1.25 * amps)}


def power_sheet(L, R):
    size = R["generator"]["proposed_size_a"]
    s = Sheet(1400, 1010, "One-line power diagram, 28 volts DC",
              "Proposal B, 29 December 2026. One line stands for both the supply and return wires. An engineer must review it.")
    s.box(60, 110, 200, 64, "source", "Left starter-generator", f"{size} A, on the left engine")
    s.box(1140, 110, 200, 64, "source", "Right starter-generator", f"{size} A, on the right engine")
    s.box(520, 110, 160, 64, "source", "Main battery A", "26 V, 44 Ah lithium")
    s.box(720, 110, 160, 64, "source", "Main battery B", "26 V, 44 Ah lithium")
    s.box(305, 110, 170, 64, "source", "Shore power socket", "28 V, on the dock side")
    s.box(925, 110, 170, 64, "own", "Reserved port", "solar, fuel cell or turbine", dash=True)
    for x, n in ((160, "K1"), (1240, "K2")): s.line((x, 174), (x, 300)); s.contactor(x, 236, n)
    s.line((390, 174), (390, 300)); s.contactor(390, 236, "K3"); s.line((1010, 174), (1010, 300), dash=True); s.contactor(1010, 236, "K4")
    s.box(60, 300, 480, 40, "bus", "LEFT MAIN BUS"); s.box(860, 300, 480, 40, "bus", "RIGHT MAIN BUS")
    s.line((600, 174), (600, 262), (500, 262), (500, 300)); s.contactor(600, 214, "K5"); s.line((800, 174), (800, 262), (900, 262), (900, 300)); s.contactor(800, 214, "K6")
    s.line((540, 320), (860, 320)); s.contactor(700, 320, ""); s.text(700, 300, "K7 bus tie, open", 12, DIM, anchor="middle")
    s.box(420, 440, 240, 44, "ess", "ESSENTIAL BUS 1", "stays on without generators"); s.box(740, 440, 240, 44, "ess", "ESSENTIAL BUS 2", "stays on without generators")
    s.line((660, 462), (740, 462)); s.contactor(700, 462, ""); s.text(700, 432, "K9 opens", 12, DIM, anchor="middle"); s.text(700, 494, "on a short", 12, DIM, anchor="middle")
    s.line((480, 340), (480, 440), label="diode", at=(480, 392)); s.line((920, 340), (920, 440), label="diode", at=(920, 392))
    s.line((640, 174), (640, 440), dash=True, color="#c4412a"); s.line((760, 174), (760, 440), dash=True, color="#c4412a")
    s.text(700, 384, "direct battery", 12.5, "#c4412a", anchor="middle"); s.text(700, 400, "feeds", 12.5, "#c4412a", anchor="middle")
    s.box(420, 640, 560, 44, "ess", "SURVIVAL BUS", "high in the cabin roof, for use after a water landing")
    s.box(1080, 625, 200, 74, "source", "Survival battery", "26 V, 44 Ah lithium", "above the flooded waterline"); s.line((980, 662), (1080, 662))
    s.line((640, 484), (640, 530), (700, 530), (700, 640)); s.line((760, 484), (760, 530), (700, 530)); s.contactor(700, 580, "K8 charger: power flows down only")
    items = lambda *ids: [r for r in L if r["id"] in ids]
    def loads(x, y, w, bus_xy, head, ids, *body):
        r = items(*ids); a = sum(i["qty"] * i["watts_each"] for i in r) / 28
        up = bus_xy[1] < y; s.line(bus_xy, (bus_xy[0], y) if up else (bus_xy[0], y + 74)); s.box(x, y, w, 74, "load", head, *body, f"{a:.1f} A when all are on")
    loads(60, 440, 160, (140, 340), "Windshield heat, left", ["IC02", "IC05"], "and boot timers"); loads(60, 540, 160, (75, 340), "Fans and hold lights", ["CB01", "LT06", "AV23"], "shed first or second")
    loads(240, 440, 160, (320, 340), "Fuel pump, left", ["FU01", "AV17", "AV19", "AV24"], "traffic, recorder, cameras")
    loads(1180, 440, 160, (1260, 340), "Propeller heat", ["IC04", "IC03"], "right windshield heat"); loads(1000, 440, 160, (1080, 340), "Ramp power pack", ["AC04"], "plus a hand pump")
    loads(1180, 540, 160, (1330, 340), "Copilot side", ["AV02", "AV06", "AV09", "AV12", "AV15", "LT03"], "screen, radio, radar, lights")
    # Essential loads, drawn at the bottom: the left four on bus 1, the right four on bus 2.
    both = items("AV21", "IC01")                    # two of each are fitted, one per bus
    ex = [("Pilot screen, sensors", ["AV01", "AV05"]), ("Radio 1, autopilot", ["AV10", "AV11", "AV13", "AV20", "AV22"]), ("Wheels, flaps, fuel", ["AC01", "AC02", "FU02", "FU03", "AC05"]), None,
          None, ("Centre and standby", ["AV03", "AV04", "AV07"]), ("Navigation and trim", ["AV08", "AV14", "AV16", "AC03"]), ("Lights, ramp sensors", ["LT01", "LT02", "LT04", "LT05", "WA03"])]
    s.line((440, 484), (440, 520), (260, 520), (260, 620), (40, 620), (40, 846), (640, 846)); s.line((960, 484), (960, 619), (1360, 619), (1360, 846), (760, 846))
    s.text(60, 836, "On essential bus 1", 15, bold=True); s.text(1340, 836, "On essential bus 2", 15, bold=True, anchor="end"); y = 860
    for i, e in enumerate(ex):
        x = 60 + i * 161; h = e[0] if e else "One pitot heater"
        a = sum(r["qty"] * r["watts_each"] for r in items(*e[1])) / 28 if e else sum(r["watts_each"] for r in both) / 28
        s.line((x + 77, 846), (x + 77, y)); s.box(x, y, 154, 62, "load", h, *([] if e else ["one warning computer"]), f"{a:.1f} A when all on")
    sv = [("Satellite, marine radio, AIS", ["AV18", "WA04", "WA05", "WA06"]), ("Exit, cabin and anchor lights", ["LT07", "LT08"]), ("Six bilge pumps", ["WA01"]), ("Detectors, battery monitor", ["WA02", "CB03"])]
    for i, (h, ids) in enumerate(sv):
        a = sum(r["qty"] * r["watts_each"] for r in items(*ids)) / 28
        x = 270 + i * 218; s.line((440 + i * 173, 684), (440 + i * 173, 708), (x + 103, 708), (x + 103, 724)); s.box(x, 724, 206, 62, "load", h, f"{a:.1f} A when all are on")
    s.text(60, 956, f"Emergency average {R['emergency']['essential_average_w']} W. Both main batteries carry it for about {R['emergency']['minutes']['both main batteries, shed after 5 min']} minutes, "
                    f"or {R['emergency']['minutes']['both main batteries, shed after 5 min, loads 25% higher']} minutes if our load estimates are 25% low.", 14)
    s.text(60, 980, "K1 to K9 are remote switches (contactors). Every load also has its own circuit breaker. The standby instrument and the emergency beacon carry batteries of their own.", 14)
    s.save("one_line_power.svg")


def system_sheet():
    s = Sheet(1400, 910, "Avionics system diagram", "Proposal B, 29 December 2026. Arrows show information, not power. Two independent sides; either one can finish the flight.")
    s.text(60, 112, "SENSORS", 13, DIM, True); s.text(430, 112, "COMPUTERS", 13, DIM, True); s.text(800, 112, "WHAT THE CREW SEES AND HEARS", 13, DIM, True); s.text(1130, 112, "ACTION", 13, DIM, True)
    y = 128
    A = [("Pitot, static and air temperature", "two sides, heated"), ("Attitude and heading sensors", "two units"), ("Satellite navigation antennas", "two"), ("Radio altimeter", "height above surface"), ("Engine and fuel sensors", "both engines"),
         ("Wheel position, two per leg", "different sensor types"), ("Ramp locks, seal, inner door", "two sensors each"), ("Water detectors", "two types in each hull bay"), ("Generator and battery sensors", "voltage, current, charge")]
    for i, (h, b) in enumerate(A): s.box(60, y + i * 80, 250, 62, "sensor", h, b)
    s.box(430, 128, 250, 62, "load", "Air data and attitude, side 1"); s.box(430, 208, 250, 62, "load", "Air data and attitude, side 2")
    s.box(430, 288, 250, 62, "load", "Navigators and radios 1 and 2"); s.box(430, 418, 250, 72, "load", "Engine data units", "left and right")
    s.box(430, 530, 250, 92, "alarm", "Warning computer 1", "wheels and water, ramp,", "hull flooding, power"); s.box(430, 680, 250, 92, "alarm", "Warning computer 2", "same job, different hardware", "separate wiring")
    s.box(800, 128, 250, 62, "screen", "Pilot flight display"); s.box(800, 208, 250, 62, "screen", "Copilot flight display"); s.box(800, 288, 250, 62, "screen", "Centre display", "map, engines, alerts")
    s.box(800, 368, 250, 62, "screen", "Standby instrument", "own sensors and battery"); s.box(800, 540, 250, 72, "alarm", "Audio panel and warning lights", "\"Water landing: wheels are down\""); s.box(800, 690, 250, 72, "screen", "LAND or WATER switch", "the pilot must choose")
    s.box(1130, 128, 220, 82, "load", "Autopilot", "four servos the pilot", "can always overpower"); s.box(1130, 230, 220, 62, "load", "Transponder with ADS-B", "seen by traffic and rescuers")
    s.box(1130, 312, 220, 62, "load", "Weather radar", "and traffic display"); s.box(1130, 540, 220, 72, "load", "Bilge pumps", "float switch in each bay,", "plus pilot override")
    s.box(1130, 640, 220, 72, "load", "Satellite tracker,", "marine radio and AIS", "on the survival battery"); s.box(1130, 740, 220, 62, "own", "Emergency beacon", "own battery, fully separate")
    go = lambda *p, **k: s.line(*p, arrow=True, **k)
    m = lambda i: y + i * 80 + 31
    go((310, m(0) - 10), (430, 149)); s.line((310, m(0) + 10), (352, m(0) + 10), (352, 229)); go((352, 229), (430, 229)); go((310, m(1) - 10), (380, m(1) - 10), (380, 172), (430, 172)); go((310, m(1) + 12), (430, m(1) + 12))
    go((310, m(2)), (430, 319)); go((310, m(4)), (400, m(4)), (400, 454), (430, 454))
    for i in (3, 5, 6, 7, 8): s.line((310, m(i)), (365, m(i)))
    s.line((365, m(3)), (365, m(8))); go((365, 576), (430, 576)); go((365, 726), (430, 726))
    go((680, 149), (800, 149)); go((680, 239), (800, 239)); s.line((680, 172), (725, 172), (725, 220)); go((725, 220), (800, 220)); s.line((680, 220), (705, 220), (705, 172)); go((705, 172), (800, 172))
    go((680, 319), (800, 319)); s.line((680, 454), (745, 454), (745, 336)); go((745, 336), (800, 336)); go((680, 566), (800, 566)); s.line((680, 716), (725, 716), (725, 590)); go((725, 590), (800, 590))
    s.line((680, 548), (765, 548), (765, 304)); go((765, 304), (800, 304)); go((800, 736), (680, 736)); s.line((800, 748), (770, 748), (770, 640), (555, 640)); go((555, 640), (555, 622))
    go((1050, 149), (1130, 149)); go((1130, 335), (1050, 335))
    s.text(60, 880, "The pilot's own controls are cables and rods. No computer sits between the pilot and the control surfaces, and any warning computer can fail without moving anything.", 14)
    s.save("system_diagram.svg")


def wires(L):
    # Lengths follow the concept shape: booms and engines sit 3.55 m from the centreline; cockpit about 2.5 m, engines 6.1 m from the nose.
    W = [wire("Left generator to left bus (one engine out, with gear pump)", 231, 5.5, 0.5, 2), wire("Right generator to right bus (same)", 231, 5.5, 0.5, 2),
         wire("Main battery to bus, engine start", 400, 3.0, 0.5, 2), wire("Gear power pack, short use", 3740 / 28, 5.0, 2.0), wire("Ramp power pack, short use", 2500 / 28, 12.0, 2.0, 2),
         wire("Windshield heat, each side", 1000 / 28, 2.5, 1.0), wire("Propeller heat, each side", 630 / 28, 6.5, 1.0), wire("Bilge pump, farthest bay", 6.0, 10.0, 1.0), wire("Tail light and trim, along one boom", 21 / 28 + .2, 17.0, 1.0), wire("Pilot display", 45 / 28, 2.0, 1.0)]
    with open(HERE / "wire_estimates.csv", "w", newline="") as f:
        w = csv.DictWriter(f, W[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(W)
    return W


if __name__ == "__main__":
    L = es.loads(); power_sheet(L, es.solve()); system_sheet()
    for w in wires(L): print(f"{w['circuit']:62s}{w['amps']:7.1f} A  {w['wires_each_way']} x {w['size_each_mm2']:5} mm2  {w['copper_kg']:6.2f} kg  breaker {w['breaker_a']} A")
