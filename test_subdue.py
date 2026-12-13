import unittest
from datetime import date
from subdue import summarize_subs

class TestSubDue(unittest.TestCase):
    def test_summary(self):
        subs = [
            {"name": "Cloud", "cycle": "monthly", "price": 10.0, "date": "2026-12-20"},
            {"name": "Suite", "cycle": "yearly", "price": 120.0, "date": "2027-03-01"},
        ]
        res = summarize_subs(subs, within_days=14, today=date(2026, 12, 13))
        self.assertEqual(res["monthly_total"], 20.0)
        self.assertEqual(res["annual_total"], 240.0)
        self.assertEqual(len(res["due_soon"]), 1)
        self.assertEqual(res["due_soon"][0]["name"], "Cloud")

if __name__ == "__main__":
    unittest.main()
