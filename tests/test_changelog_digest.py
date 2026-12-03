import importlib.util
from pathlib import Path
import tempfile
import unittest


HELPER = Path(__file__).resolve().parents[1] / "nstdata-changelog-digest/scripts/digest.py"
SPEC = importlib.util.spec_from_file_location("digest", HELPER)
helper = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(helper)


class ChangelogTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.rows = []

    def add(self, tag="2.1", printed="2025-02-01", **extra):
        path = f"{len(self.rows)}.md"
        heading = f"## {tag or 'API update'} {printed}"
        (self.root / path).write_text(heading + "\nAdded CSV export.\n", encoding="utf-8")
        row = dict(source="https://example.org/releases/" + path, file=path, heading=heading,
                   date_text=printed, version=tag, highlights=[dict(text="CSV", quote="Added CSV export.")])
        self.rows.append(dict(row, **extra))

    def digest(self):
        return helper.digest({"product": "Demo", "from": "2025-02-01", "through": "2025-02-28",
                              "observations": self.rows}, self.root)

    def test_inclusive_window_and_merge_across_sources(self):
        self.add("v2.1", "February 1, 2025")
        self.add()
        self.add("2.2", "2025年2月28日")
        self.add("2.0", "2025-01-31")
        self.add("2.3", "2025-03-01")
        result = self.digest()
        self.assertEqual([r["release"] for r in result["releases"]], ["2.2", "v2.1"])
        self.assertEqual(len(result["outside_window"]), 2)
        self.assertEqual(result["duplicates_merged"], 1)
        self.assertEqual(len(result["releases"][1]["highlights"][0]["evidence"]), 2)

    def test_channels_prereleases_components_and_unversioned_posts(self):
        self.add()
        self.add(channel="canary")
        self.add(component="Mobile")
        self.add("2.1-rc.1")
        self.add("", permalink="https://example.org/a")
        self.add("", permalink="https://example.org/b")
        self.add("", permalink="https://example.org/a")
        self.add("")
        self.add("")
        result = self.digest()
        self.assertEqual(len(result["releases"]), 8)
        self.assertEqual(result["duplicates_merged"], 1)
        self.assertEqual(sum(r["matched_by"] == "single observation" for r in result["releases"]), 2)

    def test_missing_conflicting_and_unrecognized_dates(self):
        self.add()
        self.add(printed="2025-02-02")
        self.add("2.2", "")
        self.add("2.3", "next Tuesday")
        result = self.digest()
        self.assertEqual(len(result["unresolved"]), 3)
        self.assertFalse(result["releases"])

    def test_mismatched_evidence_version_and_path(self):
        self.add("2.10")
        row = self.rows[0]
        for field, value in [("highlights", [dict(text="CSV", quote="Invented")]),
                             ("version", "2.1"), ("date_text", "2025-03-01"), ("file", "../outside.md")]:
            with self.subTest(field=field):
                old = row[field]
                row[field] = value
                with self.assertRaises(ValueError):
                    self.digest()
                row[field] = old
