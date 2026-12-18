import csv
import unittest
from decimal import Decimal as D

import reproduce as study


class TransmissionTest(unittest.TestCase):
    def setUp(self):
        self.data = study.read_observations()
        self.paths = list(study.response_paths(self.data))

    def test_components_and_initial_condition(self):
        self.assertEqual(len(self.paths), 30)
        for row in self.paths:
            self.assertAlmostEqual(row["total_pp"], row["direct_pp"] + row["indirect_pp"], delta=D(".000001"))
            if row["month"] == "2026-02":
                self.assertEqual(row["total_pp"], 0)

    def test_peak_and_june_gap(self):
        for protection in (25, 50, 75):
            paths = [r for r in self.paths if r["protection_pct"] == protection]
            for window, peak in [(1, "2026-04"), (3, "2026-05")]:
                series = [r for r in paths if r["window_months"] == window]
                self.assertEqual(max(series, key=lambda r: r["total_pp"])["month"], peak)
            self.assertEqual(paths[-1]["total_pp"] - paths[4]["total_pp"], D(".302610"))

    def test_permanent_step_matches_static_response(self):
        data = [dict(row, brent_usd_per_barrel="100" if i < 2 else "140")
                for i, row in enumerate(self.data)]
        for row in study.response_paths(data):
            if row["month"] >= "2026-05" and row["protection_pct"] == 50:
                self.assertEqual(row["total_pp"], D(".84"))

    def test_no_shock(self):
        data = [dict(row, brent_usd_per_barrel="100") for row in self.data]
        self.assertTrue(all(r["total_pp"] == 0 for r in study.response_paths(data)))

    def test_grid(self):
        with (study.DATA / "pass_through_scenarios.csv").open(encoding="utf8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 27)
        for r in rows:
            self.assertEqual(D(r["direct_cpi_level_pp"]) + D(r["indirect_cpi_level_pp"]), D(r["total_cpi_level_pp"]))
