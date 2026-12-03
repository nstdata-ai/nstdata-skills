"""Exercise the offline asset-card output without fetching any remote resources."""
import base64
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "nstdata-brand-assets/scripts/render_card.py"
SVG = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><path d="M0 0h10v10z"/></svg>'


class Elements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.nodes = []

    def handle_starttag(self, tag, attrs):
        self.nodes.append((tag, dict(attrs)))


class BrandAssetsTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)
        self.logo = self.folder / "logo.svg"
        self.logo.write_bytes(SVG)
        self.output = self.folder / "card.html"
        self.website = "https://example.org/"
        self.sheet = self.website + "main.css"
        self.data = {
            "company": "A & B", "website": self.website, "observed_at": "2026-12-03", "language": "zh",
            "logo": {"url": self.website + "logo.svg", "note": "导航图标"},
            "colors": [{"hex": "#aa0099", "role": "CTA", "evidence": "<button>", "source": self.sheet}],
            "typography": [{"family": "system-ui", "usage": "正文 400", "source": self.sheet}],
        }

    def run_card(self):
        manifest = self.folder / "manifest.json"
        manifest.write_text(json.dumps(self.data), encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), str(manifest), str(self.logo), str(self.output)],
                              capture_output=True, text=True)

    def test_embedded_bytes_labels_and_sources(self):
        result = self.run_card()
        self.assertEqual(result.returncode, 0, result.stderr)
        html = self.output.read_text(encoding="utf-8")
        parser = Elements()
        parser.feed(html)
        image, = [a["src"] for t,a in parser.nodes if t=="img"]
        self.assertTrue(image.startswith("data:image/svg+xml;base64,"))
        self.assertEqual(base64.b64decode(image.split(",")[1], validate=True), SVG)
        self.assertEqual([a["href"] for t,a in parser.nodes if t=="a"],
                         [self.website,self.data["logo"]["url"],self.sheet,self.sheet])
        self.assertIn("background:#AA0099", html)
        self.assertIn("A &amp; B", html)
        self.assertIn("&lt;button&gt;", html)

    def test_invalid_inputs_and_existing_output(self):
        self.data["colors"][0]["hex"] = "transparent;display:none"
        self.assertNotEqual(self.run_card().returncode, 0)
        self.assertFalse(self.output.exists())
        self.data["colors"][0]["hex"] = "#AA0099"
        self.data["logo"]["url"] = "javascript:bad"
        self.assertNotEqual(self.run_card().returncode, 0)
        self.data["logo"]["url"] = self.website + "logo.svg"
        self.logo.write_text("<html>Challenge</html>")
        self.assertNotEqual(self.run_card().returncode, 0)
        self.logo.write_bytes(SVG)
        self.output.write_bytes(b"keep")
        self.assertNotEqual(self.run_card().returncode, 0)
        self.assertEqual(self.output.read_bytes(), b"keep")
