# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_weighted(self):
        self.assertEqual([x["frames"] for x in run(E)["assignments"]],[9,3])
    def test_coverage(self):
        r=run(E);self.assertEqual(r["assignments"][0]["start"],1);self.assertEqual(r["assignments"][-1]["end"],12)
    def test_offline(self):
        d=copy.deepcopy(E);d["workers"][0]["available"]=False;self.assertEqual(run(d)["assignments"][0]["worker"],"worker-b")
    def test_capacity(self):
        d=copy.deepcopy(E);d["workers"][0]["max_frames"]=1;d["workers"][1]["max_frames"]=2;self.assertEqual(run(d)["unassigned_frames"],9)
    def test_deterministic(self):
        self.assertEqual(run(E),run(dict(E,workers=E["workers"][::-1])))
    def test_empty(self):
        self.assertEqual(run(dict(E,workers=[]))["unassigned_frames"],12)
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(E,workers=E["workers"]*2))
    def test_bad_range(self):
        self.assertRaises(ValueError,run,dict(E,end=0))
