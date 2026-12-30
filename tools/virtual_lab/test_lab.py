"""Checks the runner itself. Plain Python, 1 second:   python3 -m unittest discover tools/virtual_lab"""
import json, pathlib, shutil, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import lab


class Runner(unittest.TestCase):
    def setUp(s): s.d = pathlib.Path(tempfile.mkdtemp()); s.addCleanup(shutil.rmtree, str(s.d))

    def files(s, a, b, kind="csv"):
        p, q = s.d / f"a.{kind}", s.d / f"b.{kind}"; p.write_text(a); q.write_text(b); return p, q

    def test_time_stamps_do_not_count(s): s.assertEqual(lab.differ(*s.files("# saved at 1\nrun,x\nR1,2.50\n", "# saved at 2\nrun,x\nR1,2.51\n"))[1], [])
    def test_a_changed_number_is_found(s): s.assertEqual(len(lab.differ(*s.files("run,x\nR1,2.50\n", "run,x\nR1,2.53\n"))[1]), 1)
    def test_a_missing_row_is_found(s): s.assertTrue(lab.differ(*s.files("run,x\nR1,2.5\nR2,3.5\n", "run,x\nR1,2.5\n"))[1])
    def test_a_changed_word_is_found(s): s.assertTrue(lab.differ(*s.files('{"a": "web", "seconds": 1}', '{"a": "flange", "seconds": 9}', "json"))[1])
    def test_run_times_do_not_count(s): s.assertFalse(lab.differ(*s.files('{"a": 1.0, "seconds": 1}', '{"a": 1.0, "seconds": 9}', "json"))[1])

    def test_a_touched_prediction_breaks_its_seal(s):
        case = lab.CASES["V-10"]; path = next(iter(case["seals"])); small = {"seals": {path: case["seals"][path]}}
        for f in (path, case["seals"][path]["record"]): (s.d / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(lab.ROOT / f, s.d / f)
        s.assertTrue(lab.seals(small, s.d)[2]); (s.d / path).write_bytes((s.d / path).read_bytes().replace(b"1", b"2", 1)); s.assertFalse(lab.seals(small, s.d)[2])

    def test_every_saved_prediction_still_has_its_fingerprint(s):
        for n, c in lab.CASES.items(): s.assertTrue(lab.seals(c)[2], (n, lab.seals(c)[1]))

    def test_marks(s):
        (s.d / "r.json").write_text(json.dumps({"x": -10.1, "n": "3 of 4", "rows": [{"passed": True}, {"passed": False}]}))
        marks = [dict(what="a", file="r.json", at=["x"], max=10), dict(what="b", file="r.json", at=["n"], share=.75), dict(what="c", file="r.json", at=["rows"], share=1), dict(what="d", file="r.json", at=["x"])]
        s.assertEqual([m[3] for m in lab.judge({"marks": marks}, s.d)], [False, True, False, None])


if __name__ == "__main__": unittest.main()
