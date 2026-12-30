"""Flies a stand-in aircraft through four failures and saves a cockpit replay page.

Run:  source tools/setup/activate.sh
      python models/systems/cockpit_sim.py        (about 10 s; writes models/systems/cockpit_replay.html)

THE AIRCRAFT IS NOT OURS. JSBSim ships a model of the DHC-6 Twin Otter, a smaller twin turboprop on fixed
wheels. It has no hull, so nothing here touches water, and moving the wheels does not change its drag.
Our own parts are the electrical loads, the shedding rules and the warnings.
"""
import argparse, json, math, pathlib, sys
import jsbsim

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import electrical_sizing as es
from warning_logic import DOWN, LAND, MOVING, UP, WATER, WARNING, Inputs, PowerSystem, alerts

DT, KEEP = 1 / 60, 15                    # simulation step in seconds; save every 15th step (4 a second)
GEAR_S, GEAR_W, REACT_S = 12.0, 2030.0, 5.0   # wheel travel time and pump power (load table); pilot reaction time (guess)
clip = lambda x, a, b: max(a, min(b, x))


class StandIn:
    """JSBSim Twin Otter with a very simple autopilot that holds height or sink rate, speed and heading."""
    def __init__(self, height_ft, speed_kt):
        f = self.f = jsbsim.FGFDMExec(None); f.set_debug_level(0); f.load_model("DHC6"); f.set_dt(DT)
        for k, v in {"ic/h-agl-ft": height_ft, "ic/vc-kts": speed_kt, "ic/psi-true-deg": 90, "ic/terrain-elevation-ft": 0}.items(): f[k] = v
        f.run_ic()
        self.engine = [True, True]; self.flaps = 0.0; self.throttle_hold = None; self.brake = 0
        self.climb_i = self.roll_i = self.pitch_i = 0.0; self.speed_i = .6
        for e in (0, 1): f[f"propulsion/engine[{e}]/set-running"] = 1
        self.elevator = 0.0

    def __getitem__(self, k): return self.f[k]

    def step(self, height=None, climb=None, speed=110.0, pitch=None):
        f = self.f; q = math.degrees(f["velocities/q-rad_sec"]); p = math.degrees(f["velocities/p-rad_sec"])
        vs = f["velocities/h-dot-fps"] * 60
        if climb is None and height is not None: climb = clip(6 * (height - f["position/h-agl-ft"]), -600, 600)
        if pitch is None:
            err = climb - vs; self.climb_i = clip(self.climb_i + err * DT * .0012, -10, 14)
            pitch = clip(self.climb_i + .006 * err, -10, 14)
        e = f["attitude/theta-deg"] - pitch; self.pitch_i = clip(self.pitch_i + e * DT * .03, -.8, .8)
        f["fcs/elevator-cmd-norm"] = clip(.05 * e + self.pitch_i + .025 * q, -1, 1)
        err = speed - f["velocities/vc-kts"]; self.speed_i = clip(self.speed_i + err * DT * .004, .05, 1)
        t = self.throttle_hold if self.throttle_hold is not None else clip(self.speed_i + .02 * err, .05, 1)
        off = (f["attitude/psi-deg"] - 90 + 180) % 360 - 180
        bank = clip(-1.2 * off, -15, 15); e = bank - f["attitude/phi-deg"]
        self.roll_i = clip(self.roll_i + e * DT * .01, -.4, .4)
        f["fcs/aileron-cmd-norm"] = clip(.03 * e + self.roll_i - .015 * p, -1, 1)
        # Rudder leans against the dead engine, and steers on the ground.
        beta = f["aero/beta-deg"]
        f["fcs/rudder-cmd-norm"] = clip(-.06 * beta if not f["gear/unit[1]/WOW"] else .05 * off, -1, 1)
        for n in (0, 1):
            f[f"fcs/throttle-cmd-norm[{n}]"] = t if self.engine[n] else 0
            f[f"fcs/advance-cmd-norm[{n}]"] = 1; f[f"fcs/mixture-cmd-norm[{n}]"] = 1 if self.engine[n] else 0
            if not self.engine[n]: f[f"propulsion/engine[{n}]/set-running"] = 0
        f["fcs/flap-cmd-norm"] = self.flaps
        for side in ("left", "right"): f[f"fcs/{side}-brake-cmd-norm"] = self.brake
        f.run()


class Flight:
    """Runs one scenario and records it."""
    def __init__(self, height, speed, phase, surface=None, gear=0.0):
        self.a, self.t, self.phase = StandIn(height, speed), 0.0, phase
        wh = {k: es.usable_wh(v) for k, v in es.FITTED.items()}
        self.power = PowerSystem(es.loads(), wh["main A"] + wh["main B"], wh["survival"])
        self.gen_fault = [False, False]; self.gear = self.gear_to = gear; self.surface = surface
        self.ramp, self.wet, self.frames, self.log, self.note = (True, True), [(False, False)] * 6, [], [], ""
        self.first_alert, self.k, self.alerts, self.i = {}, 0, [], Inputs()

    def say(self, text): self.note = text; self.log.append([round(self.t, 1), text])

    def step(self, takeoff_power=False, **command):
        a = self.a; a.step(**command); self.t += DT
        moving = abs(self.gear_to - self.gear) > 1e-6
        self.gear += clip(self.gear_to - self.gear, -DT / GEAR_S, DT / GEAR_S)
        gens = tuple(a["propulsion/engine[%d]/n1" % n] > 50 and a.engine[n] and not self.gen_fault[n] for n in (0, 1))
        s = self.power.step(DT, gens, self.phase, GEAR_W if moving else 0)
        g = DOWN if self.gear > .999 else UP if self.gear < .001 else MOVING
        self.i = Inputs(a["position/h-agl-ft"], True, a["velocities/vc-kts"], a["velocities/h-dot-fps"] * 60, self.surface, g, g,
                        a.flaps > .1, takeoff_power, bool(a["gear/unit[1]/WOW"] or a["gear/unit[2]/WOW"]), self.ramp, True,
                        tuple(self.wet), tuple(x and y for x, y in self.wet), gens, s["minutes"])
        self.alerts = alerts(self.i)
        for lv, text in self.alerts:
            key = text.split(":")[0] if text.startswith("BOTH") else text
            if key not in self.first_alert: self.first_alert[key] = [round(self.t, 2), round(self.i.height_ft), lv]
        if self.k % KEEP == 0:
            v = self.i
            self.frames.append([round(self.t, 2), round(v.height_ft, 1), round(v.speed_kt, 1), round(v.climb_fpm), round(a["attitude/theta-deg"], 1),
                                round(a["attitude/phi-deg"], 1), round(a["attitude/psi-deg"], 1), round(a["propulsion/engine[0]/n1"] if a.engine[0] else 0),
                                round(a["propulsion/engine[1]/n1"] if a.engine[1] else 0), round(self.gear, 2), self.surface or "", int(gens[0]), int(gens[1]),
                                round(s["load_w"]), round(s["generator_w"]), round(s["battery_w"]), s["level"], round(s["main_left"], 4), round(s["survival_left"], 4),
                                round(s["minutes"]) if s["minutes"] is not None else None, int(all(self.ramp)), [int(x) + int(y) for x, y in self.wet],
                                round(a.flaps, 2), self.alerts, self.note])
        self.k += 1

    def fly(self, seconds, until=lambda f: False, **command):
        end = self.t + seconds
        while self.t < end and not until(self): self.step(**command)

    def done(self, name, about):
        return {"name": name, "about": about, "frames": self.frames, "log": self.log, "first_alert": self.first_alert}


warn = lambda text: lambda f: any(lv == WARNING and text in t for lv, t in f.alerts)


def dark_flight():
    f = Flight(2000, 115, "cruise_night_ice")
    f.say("Night, ice about, both engines and both generators working"); f.fly(20, height=2000, speed=115)
    f.a.engine[1] = False; f.say("Right engine stops. Its generator goes with it"); f.fly(40, height=2000, speed=105)
    f.gen_fault[0] = True; f.say("Left generator fails. Batteries only"); f.fly(20, height=2000, speed=105)
    f.phase = "approach_landing"; f.a.flaps = .2; f.gear_to = 1.0
    f.say("Descent begins. By runway habit, the pilot puts the wheels down"); f.fly(200, lambda x: x.i.height_ft < 1000, climb=-600, speed=90)
    f.fly(3, climb=-600, speed=90); f.surface = WATER; f.say("The computer asks: land or water? The pilot answers WATER")
    f.fly(200, warn("WHEELS"), climb=-500, speed=88); f.fly(REACT_S, climb=-500, speed=88)
    f.gear_to = 0.0; f.say("Pilot levels off and raises the wheels")
    f.fly(GEAR_S + 2, height=380, speed=88); f.say("Wheels up and warning clear. Approach continues")
    f.fly(200, lambda x: x.i.height_ft < 60, climb=-350, speed=85)
    f.say("Stopped at 60 ft: this stand-in has no hull, so the splashdown is not simulated"); f.fly(1, climb=-100, speed=85)
    return f.done("Both generators lost, then wheels down for water", "Right engine fails, then the left generator. The pilot sets up a water landing with the wheels down.")


def ignored():
    f = Flight(1200, 90, "approach_landing", WATER, 1.0); f.a.flaps = .2
    f.say("Water landing chosen, wheels left down, everything else working"); f.fly(200, warn("WHEELS"), climb=-500, speed=88)
    f.say("The pilot does not respond at first"); f.fly(200, lambda x: x.i.height_ft < 200, climb=-500, speed=88)
    f.a.throttle_hold = 1.0; f.a.flaps = .15; f.say("At 200 ft the pilot goes around"); f.fly(25, takeoff_power=True, climb=700, speed=88)
    f.say("Climbing away. The warning stops because this is no longer a landing"); f.fly(10, takeoff_power=True, climb=700, speed=88)
    return f.done("Warning ignored, then a go-around", "Shows how much height a late response uses.")


def runway():
    f = Flight(1100, 90, "approach_landing", LAND, 1.0); f.a.flaps = .3
    f.say("Runway chosen, wheels down. The warning system should stay silent"); f.fly(200, lambda x: x.i.height_ft < 45, climb=-500, speed=80)
    f.say("Flare"); f.a.throttle_hold = 0.0; f.fly(30, lambda x: x.i.on_surface, climb=-120, speed=70)
    f.say("Touchdown on wheels"); f.a.brake = .4; f.fly(14, pitch=0)
    return f.done("Normal runway landing", "A warning system that cries wolf gets ignored, so silence is also a result.")


def ramp():
    f = Flight(5.5, 0, "takeoff_climb", LAND, 1.0); f.a.throttle_hold = 0.0
    f.say("Settling on the runway with the ramp shut"); f.fly(6, pitch=0)
    f.a.throttle_hold = 1.0; f.say("Takeoff power"); f.fly(8, takeoff_power=True, pitch=0)
    f.ramp = (True, False); f.say("One ramp lock lets go"); f.fly(2.0, takeoff_power=True, pitch=0)
    f.a.throttle_hold = 0.0; f.a.brake = .8; f.say("Pilot stops the takeoff"); f.fly(12, pitch=0)
    f.wet[3] = (True, False); f.say("Extra fault: one of two detectors in hull bay 4 reads wet"); f.fly(5, pitch=0)
    f.wet[3] = (True, True); f.say("Both detectors agree. The bay 4 pump starts"); f.fly(6, pitch=0)
    return f.done("Ramp lock fails during takeoff", "A ramp lock lets go at takeoff power. After the aircraft stops, a leak appears in one hull compartment.")


SCENARIOS = {"dark": dark_flight, "ignored": ignored, "runway": runway, "ramp": ramp}

if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--out", default=str(HERE / "cockpit_replay.html")); o = a.parse_args()
    runs = [make() for make in SCENARIOS.values()]
    for r in runs:
        print(r["name"]); print("  " + "\n  ".join(f"{t:6.1f} s  {x}" for t, x in r["log"]))
        for text, (t, h, lv) in r["first_alert"].items(): print(f"  {t:6.1f} s  at {h:5d} ft  level {lv}  {text}")
    page = (HERE / "cockpit_template.html").read_text().replace("/*DATA*/null", json.dumps(runs, separators=(",", ":")))
    pathlib.Path(o.out).write_text(page); print(f"wrote {pathlib.Path(o.out).name}, {len(page) / 1024:.0f} kB")
