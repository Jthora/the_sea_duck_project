"""Quick checks of the simulation runner that need no OpenFOAM:  python3 -m unittest discover compute"""
import json, os, pathlib, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flow


class Runner(unittest.TestCase):
    def setUp(self): self.d = tempfile.TemporaryDirectory(); flow.OUT = pathlib.Path(self.d.name)
    def tearDown(self): self.d.cleanup()

    def test_second_run_is_told_to_wait(self):
        held = flow.lock("simulation")
        with self.assertRaises(SystemExit) as e: flow.lock("simulation")
        self.assertEqual(e.exception.code, 75); held.close(); flow.lock("simulation").close()

    def test_lock_lasts_as_long_as_the_solver(self):
        held = flow.lock("simulation"); p = subprocess.Popen(["sleep", "30"], pass_fds=[held.fileno()]); held.close()
        with self.assertRaises(SystemExit): flow.lock("simulation")
        p.kill(); p.wait(); flow.lock("simulation").close()

    def test_programs_never_share_a_folder(self): self.assertNotEqual(flow.folder("dtc-coarse", "openfoam"), flow.folder("dtc-coarse", "fast"))

    def test_speed_uses_elapsed_time(self):
        self.assertEqual(flow.steps("Time = 1\nExecutionTime = 0.5 s  ClockTime = 4 s\nTime = 2\nExecutionTime = 1 s  ClockTime = 9 s\n"), [(1.0, 4.0), (2.0, 9.0)])

    def test_compare_catches_a_different_answer(self):
        for b, drag in (("openfoam", 30.0), ("fast", 31.0)):
            d = flow.folder("dtc-coarse", b); d.mkdir(); (d / "result.json").write_text(json.dumps(dict(drag_N=drag, cells=5, cores=2, sessions=[dict(seconds_per_step=1, steps=9)])))
        with self.assertRaises(SystemExit) as e: flow.compare("dtc-coarse")
        self.assertEqual(e.exception.code, 2)


if __name__ == "__main__": unittest.main()
