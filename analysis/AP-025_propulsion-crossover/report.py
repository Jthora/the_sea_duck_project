"""AP-025: draw the crossover chart and write triggers.json from the saved results. Takes seconds.

    python analysis/AP-025_propulsion-crossover/report.py
"""
import json, pathlib
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = pathlib.Path(__file__).resolve().parent; R = json.load(open(HERE / "results/thresholds.json")); S = json.load(open(HERE / "technology.json"))["sets"]
rows = [r for r in R["tank_needed"] if "where" not in r]; same = R["kerosene_kg"]["target_2032 likely"]
def line(goal, w="likely"): return [(r["over"]["fc"], 100 * r["tank_needed"]) for r in rows if r["system"] == "fc_shared" and r["weight"] == w and r["goal_kg"] == goal and r["tank_needed"]]
def need(system, goal, w="likely", fc=None): return next(r["tank_needed"] for r in rows if r["system"] == system and r["weight"] == w and r["goal_kg"] == goal and r["over"].get("fc") == fc)

INK, GREY = "#191919", "#666666"; plt.rcParams.update({"font.family": "sans-serif", "font.size": 11, "text.color": INK})
f, a = plt.subplots(figsize=(8.4, 5.2), dpi=150)
for goal, c, name, at in ((1000, "#257de0", "Carries 1,000 kg", (4.05, 24.2)), (same, "#f47230", f"Carries as much as a\n2032 kerosene version ({same:,} kg)", (4.05, 36))):
    x, y = zip(*line(goal)); a.plot(x, y, color=c, lw=2, marker="o", ms=5, label=name.replace("\n", " ")); a.text(*at, name, va="center", fontsize=10)
for k, n, off in (("today", "Today", (8, -4)), ("target_2032", "2032 targets", (8, -5)), ("breakthrough", "Breakthrough", (8, 4))):
    x, y = S[k]["fc"]["value"], 100 * S[k]["tank"]["value"]; a.plot(x, y, "D", color=INK, ms=8, mec="white", mew=2, zorder=5); a.annotate(n, (x, y), xytext=off, textcoords="offset points", fontsize=10, weight="bold")
a.set(xlim=(.6, 5.6), ylim=(15, 75), xticks=[1, 2, 3, 4], xlabel="Fuel cell system, kW per kg", ylabel="Hydrogen share of the full tank weight, %"); a.grid(color="#ececec", lw=.8); a.set_axisbelow(True); a.tick_params(colors=GREY, length=0); a.xaxis.label.set_color(GREY); a.yaxis.label.set_color(GREY)
for s in ("top", "right", "left"): a.spines[s].set_visible(False)
a.spines["bottom"].set_color("#cccccc"); a.legend(frameon=False, loc="upper right", fontsize=9.5, title="Lightest tank needed", title_fontsize=9.5)
f.suptitle("How good must hydrogen tanks and fuel cells become?", x=.02, ha="left", fontsize=14, weight="bold"); a.set_title("17-tonne Sea Duck, Ecuador to the Galápagos and back, expected day, most likely weight. Above a line is good enough.", loc="left", x=-.07, fontsize=9.3, color=GREY)
f.tight_layout(); f.savefig(HERE / "results/crossover.png"); plt.close(f)

g = {(r["system"], r["value"], r["moved_to"]): r["change_kg"] for r in R["one_at_a_time"]}
def t(**k): return k
T = [t(id="T1", technology="Complete liquid hydrogen tank", now=S["today"]["tank"]["value"], unit="hydrogen / filled system weight", reopen_at=need("fc_shared", 1000, fc=2.), beats_kerosene_at=need("fc_shared", same, fc=2.), holds_if="fuel cells reach 2.0 kW/kg", evidence="A tank of 100 kg or more of hydrogen, weighed complete by someone independent, after cold cycles"),
     t(id="T2", technology="Fuel cell system without radiators", now=S["today"]["fc"]["value"], unit="kW net per kg", reopen_at=1.5, beats_kerosene_at=2.0, holds_if=f'tank reaches {need("fc_shared", 1000, fc=1.5):.2f} to reopen, {need("fc_shared", same, fc=2.):.2f} to beat kerosene', evidence="A complete system of 200 kW or more, weighed and run at 5,400 m conditions"),
     t(id="T3", technology="Hydrogen turboprop", now=S["today"]["tank"]["value"], unit="hydrogen / filled system weight", reopen_at=need("h2_turbine", 1000), beats_kerosene_at=need("h2_turbine", same), holds_if="a certifiable turboprop near 1,400 kW burns hydrogen", evidence="As T1, and an engine endurance test on hydrogen"),
     t(id="T4", technology="Motor with inverter", now=S["today"]["motor"]["value"], unit="kW continuous per kg", reopen_at=8.0, beats_kerosene_at=None, holds_if="T1 and T2 are met", evidence="A motor of 700 kW or more held at full power until its temperature is steady"),
     t(id="T5", technology="Takeoff battery", now=S["today"]["battery_kw_kg"]["value"], unit="kW per kg, complete pack", reopen_at=2.0, beats_kerosene_at=None, holds_if="the pack gives at least as many kW per kg as the fuel cells it replaces; worth under 170 kg of cargo in the cases tried", evidence="A complete pack at 90 s of full power, with its fire protection weighed")]
(HERE / "results/triggers.json").write_text(json.dumps(dict(status="estimate, not approved for any use", basis="17 t, expected day, most likely weight, runway on the island; other values at 2032 targets", when_met="Put the measured value in technology.json, run crossover.py --check, crossover.py and crossover.py --thresholds, then review AP-025", planning_weight=dict(tank_for_1000_kg=need("fc_shared", 1000, "planning", 2.), tank_to_match_kerosene=need("fc_shared", R["kerosene_kg"]["target_2032 planning"], "planning", 2.)), triggers=T), indent=1) + "\n"); print(json.dumps(T, indent=0))
