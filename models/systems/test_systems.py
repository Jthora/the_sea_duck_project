"""Tests of the load sums and the warning logic.   python3 -m unittest discover -s models/systems"""
import csv, itertools, pathlib, sys, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import electrical_sizing as es
from warning_logic import *
from warning_logic import alerts

texts = lambda i: " | ".join(t for _, t in alerts(i))
top = lambda i: max((lv for lv, _ in alerts(i)), default=0)


class Loads(unittest.TestCase):
    def test_reproduces_nasa_x57_essential_energy(self):
        rows = list(csv.DictReader((HERE / "x57_essential_loads.csv").read_text().splitlines()))
        wh = sum(float(r["watts"]) * float(r["minutes"]) / 60 for r in rows)
        self.assertAlmostEqual(wh, 187.08, delta=0.3)          # NASA prints watts to one decimal place

    def test_table_is_complete_and_sane(self):
        L = es.loads(); self.assertEqual(len({r["id"] for r in L}), len(L))
        for r in L:
            self.assertTrue(r["source"] and r["evidence"], r["id"])
            self.assertGreaterEqual(r["peak_watts_each"], r["watts_each"], r["id"])
            self.assertEqual(r["essential"] == "yes", r["priority"] == "E", r["id"])
            for p in es.PHASES: self.assertTrue(0 <= r["duty_" + p] <= 1, r["id"])

    def test_shedding_only_ever_removes_load(self):
        L = es.loads()
        for p in es.PHASES:
            w = [es.average_w(L, p, es.after_shedding(k)) for k in (0, 1, 2)]
            self.assertTrue(w[0] >= w[1] >= w[2], p)

    def test_chosen_generator_and_battery_meet_the_stated_rules(self):
        r = es.solve(); g = r["generator"]
        self.assertLessEqual(g["amps_needed_with_growth"], .8 * g["smallest_size_a"])
        self.assertLessEqual(g["amps_if_every_load_doubles"], .8 * g["proposed_size_a"])
        self.assertGreaterEqual(r["emergency"]["minutes"]["one main battery, shed after 5 min"], 30)


class Drawings(unittest.TestCase):
    def test_every_load_appears_once_on_the_power_diagram(self):
        import re
        text = (HERE / "diagrams.py").read_text(); used = re.findall(r'"([A-Z]{2}\d\d)"', text)
        ids = [r["id"] for r in es.loads()]
        self.assertEqual(len(used), len(set(used)), "drawn twice")
        # Not drawn as loads: the beacon, engine start, battery charging, copilot outlets, wipers, anchor winch, rinse pump.
        self.assertEqual(set(ids) - set(used), {"AV25", "FU04", "FU05", "CB02", "IC06", "AC06", "WA07"})


class Wheels(unittest.TestCase):
    def test_every_surface_and_wheel_combination(self):
        for surface, gear in itertools.product((LAND, WATER, None), (UP, DOWN, MOVING, UNKNOWN)):
            i = Inputs(height_ft=300, climb_fpm=-500, surface=surface, gear_a=gear, gear_b=gear, flaps_down=True)
            safe = (surface, gear) in ((LAND, DOWN), (WATER, UP))
            self.assertEqual(top(i), 0 if safe else WARNING, (surface, gear))

    def test_water_with_wheels_down_steps_up_with_height(self):
        at = lambda h: top(Inputs(height_ft=h, climb_fpm=-500, surface=WATER, gear_a=DOWN, gear_b=DOWN))
        self.assertEqual([at(h) for h in (1500, 790, 490, 50)], [0, CAUTION, WARNING, WARNING])

    def test_glassy_water_slow_descent_still_warns(self):
        self.assertEqual(top(Inputs(height_ft=200, climb_fpm=-80, flaps_down=True, surface=WATER, gear_a=DOWN, gear_b=DOWN)), WARNING)

    def test_one_failed_wheel_sensor_is_never_called_safe(self):
        for surface in (LAND, WATER):
            i = Inputs(height_ft=300, climb_fpm=-500, surface=surface, gear_a=UP, gear_b=DOWN)
            self.assertIn("DISAGREE", texts(i)); self.assertEqual(top(i), WARNING)

    def test_height_failure_still_warns_when_slow(self):
        i = Inputs(height_ft=2000, height_ok=False, speed_kt=85, climb_fpm=-400, flaps_down=True, surface=WATER, gear_a=DOWN, gear_b=DOWN)
        self.assertIn("WHEELS ARE DOWN", texts(i)); self.assertIn("HEIGHT SENSOR LOST", texts(i))

    def test_silent_in_cruise_takeoff_and_on_the_ground(self):
        for i in (Inputs(), Inputs(height_ft=200, climb_fpm=900, takeoff_power=True, flaps_down=True, surface=LAND),
                  Inputs(height_ft=0, on_surface=True, surface=LAND, gear_a=DOWN, gear_b=DOWN)):
            self.assertEqual(alerts(i), [])


class RampHullPower(unittest.TestCase):
    def test_ramp_stops_takeoff(self):
        self.assertIn("STOP TAKEOFF", texts(Inputs(on_surface=True, takeoff_power=True, ramp_locked=(False, False))))
        self.assertIn("SENSORS DISAGREE", texts(Inputs(on_surface=True, takeoff_power=True, ramp_locked=(True, False))))
        self.assertIn("INNER DOOR", texts(Inputs(on_surface=True, takeoff_power=True, inner_door_closed=False)))
        self.assertEqual(top(Inputs(on_surface=True, ramp_locked=(False, False))), CAUTION)      # loading is normal

    def test_hull_detectors(self):
        wet = lambda *bays: tuple((n in bays, n in bays) for n in range(1, 7))
        self.assertIn("BAY 4. PUMP NOT RUNNING", texts(Inputs(wet=wet(4))))
        self.assertIn("PREPARE TO LEAVE", texts(Inputs(wet=wet(3, 4), pump_on=(True,) * 6)))
        self.assertEqual(top(Inputs(wet=((True, False),) + ((False, False),) * 5)), CAUTION)

    def system(self): return PowerSystem(es.loads(), main_wh=1742, survival_wh=871)

    def test_short_dropout_sheds_nothing(self):
        p = self.system()
        for _ in range(10): s = p.step(.1, (True, False), "cruise_day")
        for _ in range(50): s = p.step(.1, (True, True), "cruise_day")
        self.assertEqual(s["level"], 0)

    def test_total_loss_sheds_and_energy_adds_up(self):
        p = self.system()
        for _ in range(600): s = p.step(1, (False, False), "cruise_night_ice")
        used = p.main_wh - p.main_left + p.survival_wh - p.survival_left
        full = es.average_w(p.loads, "cruise_night_ice", es.after_shedding(0)); low = es.average_w(p.loads, "emergency_flight", es.after_shedding(2))
        self.assertAlmostEqual(used, (full * 1 + low * 599) / 3600, delta=1)    # loads are cut at the second step
        self.assertEqual(s["level"], 2); self.assertGreater(s["minutes"], 60)

    def test_generator_return_does_not_restore_loads_by_itself(self):
        p = self.system()
        for _ in range(5): p.step(1, (False, False), "cruise_day")
        for _ in range(60): s = p.step(1, (True, True), "cruise_day")
        self.assertEqual(s["level"], 2); p.reset(); self.assertEqual(p.step(1, (True, True), "cruise_day")["level"], 0)

    def test_survival_battery_outlives_main(self):
        p = self.system()
        for _ in range(4 * 3600): s = p.step(1, (False, False), "cruise_day")
        self.assertEqual(s["main_left"], 0); self.assertGreater(s["survival_left"], .5); self.assertFalse(s["powered"])


try: import jsbsim
except ImportError: jsbsim = None


@unittest.skipUnless(jsbsim, "needs JSBSim: source tools/setup/activate.sh")
class FlownInSimulation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import cockpit_sim; cls.runs = {k: make() for k, make in cockpit_sim.SCENARIOS.items()}

    def heights(self, name, text): return [h for t, (_, h, lv) in self.runs[name]["first_alert"].items() if text in t and lv == WARNING]

    def test_wheels_down_for_water_is_caught_and_fixed_in_time(self):
        self.assertAlmostEqual(self.heights("dark", "WHEELS ARE DOWN")[0], 500, delta=5)
        end = self.runs["dark"]["frames"][-1]; self.assertLess(end[1], 65); self.assertEqual(end[9], 0.0)
        self.assertFalse([t for _, t in end[23] if "WHEELS" in t])

    def test_normal_landing_is_silent_and_ends_on_the_wheels(self):
        self.assertEqual(self.runs["runway"]["first_alert"], {}); self.assertLess(self.runs["runway"]["frames"][-1][1], 10)

    def test_ramp_failure_stops_the_takeoff(self):
        self.assertTrue(self.heights("ramp", "STOP TAKEOFF")); self.assertLess(self.runs["ramp"]["frames"][-1][2], 1)


if __name__ == "__main__": unittest.main()
