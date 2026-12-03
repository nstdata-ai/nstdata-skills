import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "nstdata-job-postings/scripts/shortlist.py"
SPEC = importlib.util.spec_from_file_location("shortlist", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class ShortlistTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.one = "https://example.org/jobs?id=10"
        self.two = "https://example.org/jobs?id=11"
        listing = f"[Engineer]({self.one})\n[Engineer]({self.two})\n"
        (self.root / "index").write_text(listing, encoding="utf-8")
        (self.root / "detail").write_text("Remote worldwide\nThis vacancy is closed.", encoding="utf-8")
        self.source = {"list": {"url": "https://example.org/", "file": "index"},
                       "detail": {"url": self.one, "file": "detail"}}
        self.quote = {"source": "detail", "quote": "Remote worldwide"}
        self.review = dict(url=self.one, title="Engineer", employer="Example",
                           checks={"remote": {"verdict": "yes", "evidence": [self.quote]}})
        self.data = dict(criteria=["remote"], sources=self.source,
                         lists=[{"source": "list", "jobs": [self.one, self.two, self.one]}],
                         reviews=[self.review])

    def run_sample(self):
        return module.shortlist(self.data, self.root)

    def test_duplicate_and_unreviewed_same_title(self):
        result = self.run_sample()
        self.assertEqual((result["unique_jobs"], result["duplicate_appearances"]), (2, 1))
        self.assertEqual(result["unreviewed"], [self.two])
        self.assertEqual(result["roles"][0]["outcome"], "match")

    def test_missing_condition_negative_and_closure(self):
        self.data["criteria"].append("contract")
        self.assertEqual(self.run_sample()["roles"][0]["outcome"], "needs_verification")
        self.review["checks"]["remote"]["verdict"] = "no"
        self.assertEqual(self.run_sample()["roles"][0]["outcome"], "excluded")
        self.review["closed_evidence"] = [{"source": "detail", "quote": "This vacancy is closed."}]
        self.assertEqual(self.run_sample()["roles"][0]["outcome"], "closed")

    def test_evidence_and_url_must_exist(self):
        self.quote["quote"] = "Work from Mars"
        with self.assertRaises(ValueError):
            self.run_sample()
        self.quote["quote"] = "Remote worldwide"
        self.data["lists"][0]["jobs"].append(self.one[:-1])
        with self.assertRaises(ValueError):
            self.run_sample()

    def test_direct_job_and_path_boundary(self):
        self.data["lists"] = []
        self.assertEqual(self.run_sample()["unique_jobs"], 1)
        self.source["detail"]["file"] = "../outside"
        with self.assertRaises(ValueError):
            self.run_sample()
