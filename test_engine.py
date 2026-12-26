import tempfile
import unittest
from pathlib import Path

from engine import CEILING, FLOOR, ROOMS, rate, usual_share
from make_data import build

FRIDAY, MONDAY, THURSDAY = "2026-05-08", "2026-05-11", "2026-05-07"


class Rates(unittest.TestCase):
    def test_never_below_the_floor_or_above_the_ceiling(self):
        for kind, total in ROOMS.items():
            for night in (FRIDAY, MONDAY, THURSDAY):
                for sold in range(total + 1):
                    for days_left in range(0, 61):
                        self.assertTrue(FLOOR[kind] <= rate(kind, night, sold, days_left)[0] <= CEILING[kind])

    def test_says_when_it_was_held_at_the_floor(self):
        price, reasons = rate("double", MONDAY, 0, 1)
        self.assertEqual((price, reasons[-1]), (110, "held at the floor of 110 euros"))

    def test_weekday_reason(self):
        self.assertIn("Friday: +12%", rate("double", FRIDAY, 4, 10)[1])

    def test_selling_faster_costs_more(self):
        self.assertGreater(rate("double", THURSDAY, 8, 14)[0], rate("double", THURSDAY, 2, 14)[0])
        self.assertIn("8 of 10 doubles sold, far ahead of usual: +15%", rate("double", THURSDAY, 8, 14)[1])

    def test_late_discount_only_when_behind(self):
        self.assertIn("2 days left and behind usual: -7%", rate("family", THURSDAY, 1, 2)[1])
        self.assertNotIn("days left", " ".join(rate("family", THURSDAY, 3, 2)[1]))

    def test_usual_pace_grows_as_arrival_gets_close(self):
        shares = [usual_share(d) for d in range(31, 0, -1)]
        self.assertEqual(shares, sorted(shares))

    def test_refuses_impossible_numbers(self):
        for sold, days_left in ((11, 5), (-1, 5), (5, -1)):
            with self.assertRaises(ValueError):
                rate("double", FRIDAY, sold, days_left)

    def test_thirty_days_of_data(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "books.csv"
            build(path)
            self.assertEqual(len(path.read_text().splitlines()), 31)


if __name__ == "__main__":
    unittest.main()
