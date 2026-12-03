"""Exercise the offline docs-export writer without making Crawl requests."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


WRITER = Path(__file__).resolve().parents[1] / "nstdata-docs-export/scripts/write_export.py"


class DocsExportTests(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.folder = Path(scratch.name)
        self.bundle = self.folder / "docs"
        self.input_file = self.folder / "input.json"
        self.seed = "https://docs.example.org/manual/"
        self.body = "## 安装\n\n```sh\nexample --help\n```\n\n| a | b |\n|---|---|\n| 1 | 2 |\n"
        self.pages = [
            {"url": self.seed + "en", "title": "Guide [CLI]", "status": "saved", "markdown": self.body},
            {"url": self.seed + "de", "title": "Guide [CLI]", "status": "partial",
             "markdown": "## Beispiel", "reason": "Body reference interrupted"},
            {"url": self.seed + "old", "status": "failed", "reason": "HTTP 404"},
            {"url": self.seed + "nav", "status": "skipped", "reason": "Navigation only"},
        ]

    def run_writer(self):
        self.input_file.write_text(json.dumps({"seed": self.seed, "max_pages": 4,
                                               "coverage": "Sample", "pages": self.pages}), encoding="utf-8")
        return subprocess.run([sys.executable, str(WRITER), str(self.input_file), str(self.bundle)],
                              capture_output=True, text=True)

    def test_mixed_outcomes_and_existing_bundle(self):
        run = self.run_writer()
        self.assertEqual(run.returncode, 0, run.stderr)
        manifest_path = self.bundle / "manifest.json"
        original = manifest_path.read_bytes()
        manifest = json.loads(original)
        self.assertEqual(manifest["counts"], {"saved": 1, "partial": 1, "failed": 1, "skipped": 1})
        saved, partial, failed, skipped = manifest["pages"]
        self.assertNotEqual(saved["file"], partial["file"])
        index = (self.bundle / "index.md").read_text(encoding="utf-8")
        for entry in [saved, partial]:
            self.assertIn(f"({entry['file']})", index)
            article = (self.bundle / entry["file"]).read_text(encoding="utf-8")
            self.assertIn(entry["url"], article)
        self.assertTrue((self.bundle / saved["file"]).read_text(encoding="utf-8").endswith(self.body))
        self.assertIn("Partial export: Body reference interrupted", (self.bundle / partial["file"]).read_text())
        self.assertIsNone(failed["file"])
        self.assertIsNone(skipped["file"])
        self.assertNotEqual(self.run_writer().returncode, 0)
        self.assertEqual(manifest_path.read_bytes(), original)

    def test_duplicate_fragment_and_invalid_body_leave_no_partial_bundle(self):
        self.pages.append(dict(self.pages[0], url=self.pages[0]["url"] + "#intro"))
        self.assertNotEqual(self.run_writer().returncode, 0)
        self.assertFalse(self.bundle.exists())
        self.pages.pop()
        self.pages[1]["markdown"] = ""
        self.assertNotEqual(self.run_writer().returncode, 0)
        self.assertFalse(self.bundle.exists())
