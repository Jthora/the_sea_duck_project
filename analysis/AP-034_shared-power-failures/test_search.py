"""AP-034: answers worked out by hand. python3 analysis/AP-034_shared-power-failures/test_search.py"""
import unittest
from search import Layout, ONE, BOTH, CHAIN, MOTOR


class Hand(unittest.TestCase):
    def setUp(s): s.L = Layout("t", ["left", "right", "hull"], [769.5] * 3)
    def test_nothing_failed(s): l, r = s.L.power_left([]); s.assertAlmostEqual(l + r, 3 * 769.5 * CHAIN, 3)
    def test_one_stack(s): s.assertAlmostEqual(s.L.climbs(["stack 1"])[0], 2 * 769.5 * CHAIN - BOTH, 3)
    def test_motor_stops_and_power_moves_over(s): s.assertEqual(s.L.power_left(["motor left"]), (0, min(MOTOR, 3 * 769.5 * CHAIN)))
    def test_one_outlet_is_not_missed(s): s.assertEqual(s.L.climbs(["outlet A"])[1], s.L.climbs([])[1])
    def test_both_outlets_stop_everything(s): s.assertEqual(s.L.climbs(["outlet A", "outlet B"])[1], 0)
    def test_tank_stops_everything(s): s.assertEqual(s.L.climbs(["tank"])[1], 0)
    def test_short_with_good_switch_costs_one_section(s): s.assertAlmostEqual(s.L.climbs(["converter 2"])[1], 2 * 769.5 * CHAIN, 3)
    def test_diode_short_with_stuck_fuse_takes_its_bus(s): s.assertIn("bus 3", s.L.dead(["diode left1-3"], ["fuse left1-3"])); s.assertNotIn("bus 3", s.L.dead(["diode left1-3"]))
    def test_one_inverter_halves_that_motor(s): l, r = s.L.power_left(["inverter left1"]); s.assertAlmostEqual(l, MOTOR / 2, 3); s.assertAlmostEqual(l + r, min(3 * 769.5 * CHAIN, 1.5 * MOTOR), 3)
    def test_uneven_power_needs_the_one_stopped_figure(s): m, t = s.L.climbs(["motor right"]); s.assertAlmostEqual(m, t - ONE, 3)


if __name__ == "__main__": unittest.main()
