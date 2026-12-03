"""Extract on-page SEO evidence from a saved Nstdata HTML capture, without network access."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlsplit


def origin(url):
    try:
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname or parts.username is not None:
            return None
        port = parts.port if parts.port is not None else {"http": 80, "https": 443}[parts.scheme]
        return parts.scheme, parts.hostname, port
    except ValueError:
        return None


def resolve(base, href):
    try:
        url = urljoin(base, href.strip())
        return url if origin(url) else None
    except ValueError:
        return None


class Page(HTMLParser):
    ignored = {"script", "style", "template", "noscript", "svg", "math"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = []
        self.in_head = self.head_open = self.head_closed = self.body_closed = False
        self.base = None
        self.titles, self.descriptions, self.canonicals, self.headings, self.links = [], [], [], [], []
        self.ids = set()
        self.active = {}

    def handle_starttag(self, tag, attrs):
        if tag in self.ignored:
            self.skip.append(tag)
        if self.skip:
            return
        attrs = dict(attrs)
        if tag == "head":
            self.in_head = self.head_open = True
        elif tag == "body":
            self.in_head = False
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        entry = {"line": self.getpos()[0], "tag": self.get_starttag_text()}
        if self.in_head:
            if tag == "base" and self.base is None and attrs.get("href") is not None:
                self.base = attrs["href"]
            elif tag == "meta" and (attrs.get("name") or "").strip().lower() == "description":
                self.descriptions.append(dict(entry, value=attrs.get("content") or ""))
            elif tag == "link" and "canonical" in (attrs.get("rel") or "").lower().split():
                self.canonicals.append(dict(entry, href=attrs.get("href") or ""))
            elif tag == "title":
                self.start_text(tag, entry, self.titles)
        elif tag == "h1":
            self.start_text(tag, entry, self.headings)
        elif tag == "a" and "href" in attrs:
            self.start_text(tag, dict(entry, href=attrs.get("href") or ""), self.links)
        elif tag == "img" and "a" in self.active and attrs.get("alt"):
            self.active["a"]["parts"].append(attrs["alt"])

    def start_text(self, tag, entry, destination):
        entry["parts"] = []
        self.active[tag] = entry
        destination.append(entry)

    def handle_data(self, data):
        if not self.skip:
            for entry in self.active.values():
                entry["parts"].append(data)

    def handle_endtag(self, tag):
        if self.skip:
            if self.skip[-1] == tag:
                self.skip.pop()
            return
        self.active.pop(tag, None)
        if tag == "head":
            self.head_closed = self.in_head
            self.in_head = False
        elif tag == "body":
            self.body_closed = True


def inspect(html, url):
    if not origin(url):
        raise ValueError("Expected an HTTP(S) page URL")
    page = Page()
    page.feed(html)
    page.close()
    for entry in page.titles + page.headings + page.links:
        entry["text"] = " ".join("".join(entry.pop("parts")).split())
    base = resolve(url, page.base) if page.base is not None else url
    for item in page.canonicals:
        item["resolved"] = resolve(base, item["href"]) if base and item["href"].strip() else None
    internal = []
    for item in page.links:
        target = resolve(base, item["href"]) if base else None
        if target and origin(url) == origin(target):
            destination, fragment = urldefrag(target)
            internal.append(dict(item, destination=destination, fragment=fragment))
    return {"page_url": url, "explicit_head": page.head_open and page.head_closed,
            "body_closed": page.body_closed, "base_href": page.base, "titles": page.titles,
            "descriptions": page.descriptions, "h1": page.headings, "canonicals": page.canonicals,
            "internal_links": internal, "fragment_targets": sorted(page.ids)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--url", required=True, help="Observed final URL, or the documented input URL fallback")
    args = parser.parse_args()
    print(json.dumps(inspect(args.capture.read_text(encoding="utf-8"), args.url),
                     ensure_ascii=False, indent=2))
