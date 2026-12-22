import json
from pathlib import Path
import unittest

import coverage as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_overlap(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["unique_m2"],9200)
        self.assertEqual(r["overlap_m2"],1600)

    def test_no_coverage(self):
        self.sample["max_gsd_m"] = 0.5
        self.assertEqual(model.analyze(self.sample)["gap_boxes"],[[0,0,100,100]])


if __name__ == "__main__":
    unittest.main()
