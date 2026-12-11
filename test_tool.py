# Created and owned by Shoukhin.
import unittest
from tool import summarize
class Tests(unittest.TestCase):
    def test_duration(self):
        r=summarize([{"time":0,"celsius":80},{"time":10,"celsius":70},{"time":20,"celsius":90}],80,15)
        self.assertEqual(r["above_or_equal_seconds"],10)
        self.assertEqual(r["observed_seconds"],20)
        self.assertEqual(r["median_celsius"],80)
    def test_gap(self):
        r=summarize([{"time":0,"celsius":80},{"time":100,"celsius":90}],80,30)
        self.assertEqual(r["excluded_gap_seconds"],100)
        self.assertEqual(r["observed_seconds"],0)
    def test_single(self):
        self.assertEqual(summarize([{"time":0,"celsius":80}],80,60)["above_or_equal_seconds"],0)
    def test_order(self):
        with self.assertRaises(ValueError): summarize([{"time":1,"celsius":1},{"time":1,"celsius":2}],80,60)
    def test_invalid(self):
        for x in (None,float("nan"),-300):
            with self.assertRaises(ValueError): summarize([{"time":0,"celsius":x}],80,60)
    def test_privacy(self):
        self.assertNotIn("private",str(summarize([{"time":0,"celsius":80,"host":"private"}],80,60)))
