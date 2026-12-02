import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ai_data_analyst as m
class T(unittest.TestCase):
    def test_average(self):
        self.assertEqual(m.Table(["amount"], [["2"], ["4"]]).ask("average amount"), 3)
    def test_max(self):
        self.assertEqual(m.Table(["amount"], [["2"], ["9"]]).ask("max amount"), 9)
    def test_unknown(self):
        with self.assertRaises(ValueError):
            m.Table(["amount"], [["1"]]).ask("sum region")
