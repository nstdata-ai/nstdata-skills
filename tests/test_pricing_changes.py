"""Regression tests for evidence checks and comparable SaaS pricing snapshots."""
from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "nstdata-pricing-changes/scripts/price_watch.py"
spec = spec_from_file_location("price_watch", SCRIPT)
watch = module_from_spec(spec)
spec.loader.exec_module(watch)


class PricingChangesTests(unittest.TestCase):
    def setUp(self):
        quote = "Pro costs $20 per month and includes 50,000 emails."
        self.first = {
            "source_url": "https://example.org/pricing", "scope": "monthly US direct",
            "observed_at": "2026-12-01T08:00:00Z", "task_id": "one",
            "checks": [
                {"offer": "Pro", "field": "price", "value": "20", "unit": "USD/month", "quote": quote},
                {"offer": "Pro", "field": "emails", "value": "50000", "unit": "emails/month", "quote": quote},
            ],
        }
        self.second = deepcopy(self.first)
        self.second.update(task_id="two", observed_at="2026-12-02T08:00:00Z")

    def result(self):
        return {row["field"]: row for row in watch.compare(self.first, self.second)}

    def test_price_rise_and_stable_allowance(self):
        self.second["checks"][0].update(value="24.99", quote="Pro costs $24.99 per month.")
        fields = self.result()
        self.assertEqual((fields["price"]["status"], fields["price"]["delta"]), ("changed", "4.99"))
        self.assertEqual(fields["emails"]["status"], "unchanged")

    def test_quota_cut_at_the_same_price(self):
        self.second["checks"][0]["value"] = "20.00"
        self.second["checks"][1].update(value="40000", quote="Pro includes 40,000 emails.")
        fields = self.result()
        self.assertEqual(fields["price"]["status"], "unchanged")
        self.assertEqual(fields["emails"]["delta"], "-10000")
        self.assertIn("40,000 emails", fields["emails"]["after"]["quote"])
        report = watch.markdown_brief(self.first, self.second, list(fields.values()))
        self.assertIn("1 changed · 1 unchanged", report)
        self.assertLess(report.index("| emails |"), report.index("| price |"))

    def test_missing_new_and_unit_changes(self):
        self.second["checks"].pop()
        self.second["checks"][0]["unit"] = "EUR/month"
        self.second["checks"].append(dict(self.first["checks"][1], field="contacts"))
        fields = self.result()
        self.assertEqual(fields["price"]["status"], "unverified")
        self.assertEqual(fields["emails"]["status"], "unverified")
        self.assertEqual(fields["contacts"]["status"], "newly_observed")

    def test_duplicate_stale_or_incompatible_input(self):
        for patch in ({"scope": "annual"}, {"task_id": "one"},
                      {"observed_at": self.first["observed_at"]},
                      {"observed_at": "2026-12-02T12:00:00"},
                      {"checks": [self.second["checks"][0]] * 2}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                watch.compare(self.first, dict(self.second, **patch))

    def test_baseline_requires_evidence_and_preserves_existing_file(self):
        with TemporaryDirectory() as folder:
            capture, target = (Path(folder) / f for f in ("page.md", "baseline.json"))
            capture.write_text("Other offer", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Evidence missing"):
                watch.snapshot(self.first, capture, target)
            self.assertFalse(target.exists())
            capture.write_text(self.first["checks"][0]["quote"], encoding="utf-8")
            watch.snapshot(self.first, capture, target)
            baseline = target.read_bytes()
            self.assertEqual(len(json.loads(baseline)["capture_sha256"]), 64)
            with self.assertRaises(FileExistsError):
                watch.snapshot(self.second, capture, target)
            self.assertEqual(target.read_bytes(), baseline)
