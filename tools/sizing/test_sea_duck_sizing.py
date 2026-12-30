"""Run: python3 -m unittest discover tools/sizing"""
import math
import unittest
from dataclasses import replace

import sea_duck_sizing as s


class SizingTest(unittest.TestCase):
    m = s.Mission()
    d = s.Design(12)

    def test_distance_one_degree_of_latitude_is_about_60_nm(self):
        s.PLACES["a"], s.PLACES["b"] = (0, 0), (1, 0)
        self.addCleanup(lambda: [s.PLACES.pop(k) for k in "ab"])
        self.assertAlmostEqual(s.distance("a", "b"), 60, delta=0.1)

    def test_floreana_does_not_reset_fuel(self):
        names, miles, takeoffs = s.stretches(s.ROUTES["Via Guayaquil"])[-1]
        self.assertEqual(names, ["Guayaquil", "Floreana", "San Cristobal"])
        self.assertEqual(takeoffs, 2)
        self.assertGreater(miles, s.distance("Guayaquil", "Floreana"))

    def test_route_cannot_end_without_fuel(self):
        with self.assertRaises(ValueError):
            s.stretches(["Guayaquil", "Floreana"])

    def test_implied_lift_drag_reproduces_published_range(self):
        r = s.ALBATROSS
        k = s.range_constant(r.engine, s.implied_lift_drag(r))
        self.assertAlmostEqual(k * math.log(r.gross / (r.gross - r.fuel)),
                               r.range_nm)

    def test_solution_weights_add_up(self):
        stops = s.ROUTES["Via Guayaquil"]
        w = s.size(stops, self.m, self.d)
        ff = s.hardest(stops, self.m, self.d)[0]
        parts = (w * s.empty_fraction(w, self.d) + w * ff
                 + self.m.cargo + self.m.people)
        self.assertAlmostEqual(parts, w, delta=1)

    def test_more_cargo_or_wind_means_heavier(self):
        stops = s.ROUTES["Via Guayaquil"]
        base = s.size(stops, self.m, self.d)
        for harder in (replace(self.m, cargo=1500), replace(self.m, headwind=30)):
            self.assertGreater(s.size(stops, harder, self.d), base)

    def test_impossible_mission_returns_none(self):
        self.assertIsNone(s.size(s.ROUTES["Nonstop"], self.m, s.Design(7)))


if __name__ == "__main__":
    unittest.main()
