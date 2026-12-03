"""Check extraction on offline HTML, including ambiguous head and link cases."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "nstdata-seo-audit/scripts/inspect_page.py"
spec = spec_from_file_location("nstdata_seo_inspect", SCRIPT)
inspector = module_from_spec(spec)
spec.loader.exec_module(inspector)
URL = "https://example.org/docs/"


class SeoAuditTests(unittest.TestCase):
    def test_document_elements_and_literal_evidence(self):
        doc = """<html><head>
<title>A &amp; B</title><meta property="og:description" content="social only">
<meta NAME="Description" content="Public summary">
<link rel="alternate CANONICAL" href="./index.html">
</head><body><svg><title>Icon</title></svg>
<template><h1>Hidden template</h1></template>
<h1>Install <em>the SDK</em><a href="#install">¶</a></h1></body></html>"""
        page = inspector.inspect(doc, URL)
        self.assertTrue(page["explicit_head"] and page["body_closed"])
        self.assertEqual([item["text"] for item in page["titles"]], ["A & B"])
        self.assertEqual([item["text"] for item in page["h1"]], ["Install the SDK¶"])
        description, = page["descriptions"]
        self.assertEqual((description["line"], description["value"]), (3, "Public summary"))
        self.assertIn('NAME="Description"', description["tag"])
        self.assertEqual(page["canonicals"][0]["resolved"], URL + "index.html")

    def test_base_links_same_origin_and_fragments(self):
        doc = """<head><base href="/guide/"><base href="https://other.org/"></head><body>
<a href="start?q=2#part"><img src="/logo" alt="Start guide"></a>
<a href="https://example.org:443/guide/start">Alternate</a>
<a href="https://example.org:444/other">Different port</a>
<a href="http://example.org/s">Different scheme</a>
<a href="https://elsewhere.org">Elsewhere</a><a href="mailto:x@example.org">Mail</a>
<a href="https://[bad">Malformed</a><a name="legacy"></a><h2 id="part">Part</h2></body>"""
        page = inspector.inspect(doc, URL)
        self.assertEqual(len(page["internal_links"]), 2)
        first = page["internal_links"][0]
        self.assertEqual((first["text"], first["destination"], first["fragment"]),
                         ("Start guide", "https://example.org/guide/start?q=2", "part"))
        self.assertEqual(page["fragment_targets"], ["legacy", "part"])

    def test_missing_head_and_duplicate_or_empty_fields(self):
        partial = inspector.inspect('<article><h1>Title</h1></article>', URL)
        self.assertFalse(partial["explicit_head"])
        self.assertFalse(partial["body_closed"])
        doc = """<head><title></title><title>Second</title>
<meta name="description" content=""><link rel="canonical" href="">
<link rel="canonical" href="https://other.example/"></head><body>
<meta name="description" content="Outside the head"></body>"""
        page = inspector.inspect(doc, URL)
        self.assertEqual([t["text"] for t in page["titles"]], ["", "Second"])
        self.assertEqual([d["value"] for d in page["descriptions"]], [""])
        self.assertEqual([c["resolved"] for c in page["canonicals"]], [None, "https://other.example/"])
