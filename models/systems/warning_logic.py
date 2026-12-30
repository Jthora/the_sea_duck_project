"""Warning and power-shedding logic for the simulated cockpit. A teaching prototype, never for flight.

Plain Python; it needs only electrical_sizing.py beside it. Everything it decides comes from the values passed in, so each
rule can be tested by itself. Run the tests:  python3 -m unittest discover -s models/systems

Wheels-and-water rule: the pilot says "land" or "water", and the computer compares that answer with the
wheels. An expired patent (US 4,516,124, filed 1982) describes this method. We do not sense the surface
with two light or radio wavelengths, which an active patent (US 9,586,694) requires. A lawyer must check.
"""
from dataclasses import dataclass, field

from electrical_sizing import after_shedding, average_w

LAND, WATER = "LAND", "WATER"
UP, DOWN, MOVING, UNKNOWN = "UP", "DOWN", "MOVING", "UNKNOWN"
WARNING, CAUTION, ADVICE = 3, 2, 1          # red: act now; amber: act soon; white: know this

ASK_FT, CAUTION_FT, WARNING_FT = 1000, 800, 500   # heights above the surface. Our first guesses, for pilots to tune
SLOW_KT = 110                                     # used when the height sensor fails


@dataclass
class Inputs:
    height_ft: float = 2000.0         # radio altimeter
    height_ok: bool = True
    speed_kt: float = 130.0
    climb_fpm: float = 0.0            # negative while descending
    surface: str = None               # LAND, WATER or None when the pilot has not chosen
    gear_a: str = UP                  # two separate position sensors on the wheels
    gear_b: str = UP
    flaps_down: bool = False
    takeoff_power: bool = False
    on_surface: bool = False
    ramp_locked: tuple = (True, True) # one sensor per side
    inner_door_closed: bool = True
    wet: tuple = ((False, False),) * 6   # two different detectors in each of six hull compartments
    pump_on: tuple = (False,) * 6
    generators: tuple = (True, True)
    battery_minutes: float = None


def gear_position(a, b):
    """Two sensors must agree. If they do not, say so instead of guessing."""
    return a if a == b else UNKNOWN


def gear_alerts(i):
    gear = gear_position(i.gear_a, i.gear_b)
    # With no height, treat slow flight with flaps as an approach that is already low.
    height = i.height_ft if i.height_ok else (WARNING_FT - 1 if i.speed_kt < SLOW_KT and i.flaps_down else 9999)
    out = []
    if not i.height_ok: out.append((CAUTION, "HEIGHT SENSOR LOST"))
    # Flaps down in near-level flight also counts: over glassy water pilots sink at only about 150 ft/min.
    landing = i.climb_fpm < -100 or (i.flaps_down and i.climb_fpm < 100)
    if i.on_surface or i.takeoff_power or not landing: return out
    if i.surface is None:
        if height <= WARNING_FT: out.append((WARNING, "LAND OR WATER? GO AROUND"))
        elif height <= ASK_FT: out.append((CAUTION, "CHOOSE LAND OR WATER"))
        return out
    wanted = DOWN if i.surface == LAND else UP
    if gear == wanted or height > CAUTION_FT: return out
    level = WARNING if height <= WARNING_FT else CAUTION
    if gear == UNKNOWN: text = "WHEEL SENSORS DISAGREE"
    elif gear == MOVING: text = "WHEELS STILL MOVING"
    elif i.surface == WATER: text = "WATER LANDING: WHEELS ARE DOWN"
    else: text = "RUNWAY LANDING: WHEELS ARE UP"
    return out + [(level, text + (". GO AROUND" if level == WARNING else ""))]


def ramp_alerts(i):
    locked = all(i.ramp_locked)
    if locked and i.inner_door_closed: return []
    what = "RAMP LOCK SENSORS DISAGREE" if any(i.ramp_locked) and not locked else "RAMP NOT LOCKED" if not locked else "INNER DOOR OPEN"
    return [(WARNING, what + ". STOP TAKEOFF")] if i.on_surface and i.takeoff_power else \
           [(CAUTION if i.on_surface else WARNING, what)]


def hull_alerts(i):
    out = []
    for n, (a, b) in enumerate(i.wet, 1):
        if a and b: out.append((WARNING, f"WATER IN HULL BAY {n}" + ("" if i.pump_on[n - 1] else ". PUMP NOT RUNNING")))
        elif a or b: out.append((CAUTION, f"CHECK HULL BAY {n}: ONE DETECTOR WET"))
    if sum(a and b for a, b in i.wet) >= 2: out.append((WARNING, "TWO BAYS FLOODING. PREPARE TO LEAVE"))
    return out


def power_alerts(i):
    ok = sum(i.generators)
    if ok == 2: return []
    if ok == 1: return [(CAUTION, ("LEFT" if not i.generators[0] else "RIGHT") + " GENERATOR LOST")]
    m = i.battery_minutes
    return [(WARNING, "BOTH GENERATORS LOST. LAND SOON" + (f": {m:.0f} MIN" if m is not None else ""))]


def alerts(i):
    """All active alerts, most urgent first."""
    found = gear_alerts(i) + ramp_alerts(i) + hull_alerts(i) + power_alerts(i)
    return sorted(found, key=lambda a: -a[0])


@dataclass
class PowerSystem:
    """Two generators, two main batteries and a separate survival battery. Averages, not a circuit model."""
    loads: list                               # rows from electrical_sizing.loads()
    main_wh: float                            # usable energy in both main batteries
    survival_wh: float
    confirm_s: float = 2.0                    # a generator must be missing this long before loads are cut
    generators: tuple = (True, True)
    main_left: float = field(init=False)
    survival_left: float = field(init=False)
    level: int = field(init=False, default=0)
    _missing_s: float = field(init=False, default=0.0)

    def __post_init__(self): self.main_left, self.survival_left = self.main_wh, self.survival_wh

    def step(self, dt, generators, phase, extra_w=0.0):
        """Advance dt seconds. extra_w is a short demand such as the gear pump. Returns what is happening."""
        self.generators = tuple(generators); lost = 2 - sum(self.generators)
        self._missing_s = self._missing_s + dt if lost > self.level else 0.0
        if self._missing_s >= self.confirm_s: self.level, self._missing_s = lost, 0.0
        # Loads stay off until the crew resets them, so a flickering generator cannot switch them on and off.
        phase = "emergency_flight" if self.level == 2 else phase
        keep = after_shedding(self.level)
        total = average_w(self.loads, phase, keep) + extra_w
        survival = average_w(self.loads, phase, lambda r: keep(r) and r["bus"] == "SURV")
        if lost < 2: gen_w, battery_w = total, 0.0
        else:
            gen_w, battery_w = 0.0, total
            self.survival_left = max(0.0, self.survival_left - survival * dt / 3600)
            self.main_left = max(0.0, self.main_left - (total - survival) * dt / 3600)
        steady_w = total - extra_w - survival        # a short pump run should not make the clock jump
        minutes = 60 * self.main_left / steady_w if lost == 2 and steady_w > 0 else None
        return {"load_w": total, "generator_w": gen_w, "battery_w": battery_w, "level": self.level,
                "main_left": self.main_left / self.main_wh, "survival_left": self.survival_left / self.survival_wh,
                "minutes": minutes, "powered": lost < 2 or self.main_left > 0}

    def reset(self):
        """Crew action: restore loads that the working generators can carry."""
        self.level = 2 - sum(self.generators)
