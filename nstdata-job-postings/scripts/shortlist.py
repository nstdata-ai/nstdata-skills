"""Reconcile saved Nstdata Crawl job listings and check quoted screening evidence."""

import argparse
from html import unescape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


def web_url(value):
    parts = urlsplit(value)
    if parts.scheme not in {"http", "https"} or not parts.hostname or parts.username is not None:
        raise ValueError("Expected an HTTP(S) job or source URL without credentials")
    return value


def evidence(items, sources):
    citations = []
    for item in items:
        source, text = sources[item["source"]]
        quote = item["quote"]
        if not isinstance(quote, str) or not quote.strip() or quote not in text:
            raise ValueError(f"Quote not found in {source['file']}: {quote!r}")
        citations.append(dict(url=source["url"], file=source["file"], quote=quote))
    return citations


def shortlist(data, root):
    criteria = data["criteria"]
    if not isinstance(criteria, list) or len(criteria) != len(set(criteria)):
        raise ValueError("Expected a list of distinct criteria")
    sources = {}
    for key, source in data["sources"].items():
        web_url(source["url"])
        path = (root / source["file"]).resolve()
        path.relative_to(root.resolve())
        sources[key] = source, path.read_text(encoding="utf-8")

    discovered = {}
    observations = 0
    for page in data["lists"]:
        source, text = sources[page["source"]]
        links_text = unescape(text)
        for url in page["jobs"]:
            web_url(url)
            if not re.search(r'''(?:^|[\s("'<=])''' + re.escape(url) + r'''(?=$|[\s)"'>])''', links_text):
                raise ValueError(f"Unobserved listing URL in {source['file']}: {url}")
            appearances = discovered.setdefault(url, [])
            if source["url"] not in appearances:
                appearances.append(source["url"])
            observations += 1
    listed = set(discovered)
    source_urls = {s["url"] for s, _ in sources.values()}
    reviewed = set()
    roles = []
    for row in data["reviews"]:
        url = web_url(row["url"])
        if url in reviewed:
            raise ValueError(f"Multiple reviews for {url}; reconcile the evidence in one review")
        if url not in listed and url not in source_urls:
            raise ValueError(f"Job URL has no listing or captured source: {url}")
        reviewed.add(url)
        discovered.setdefault(url, [])
        given = row.get("checks", {})
        if set(given) - set(criteria):
            raise ValueError("Review includes a criterion outside the requested scope")
        checks = {}
        for key in criteria:
            check = given.get(key, {})
            verdict = check.get("verdict", "unknown")
            quotes = evidence(check.get("evidence", []), sources)
            if verdict not in {"yes", "no", "unknown"} or (verdict != "unknown" and not quotes):
                raise ValueError(f"Invalid or unsupported verdict for {key}")
            checks[key] = dict(verdict=verdict, reason=check.get("reason", ""), evidence=quotes)
        closed = evidence(row.get("closed_evidence", []), sources)
        verdicts = {c["verdict"] for c in checks.values()}
        if closed:
            outcome = "closed"
        elif "no" in verdicts:
            outcome = "excluded"
        elif "unknown" in verdicts:
            outcome = "needs_verification"
        else:
            outcome = "match"
        roles.append(dict(url=url, title=row["title"], employer=row["employer"], outcome=outcome,
                          listed_on=discovered[url], checks=checks, closed_evidence=closed))
    unreviewed = [url for url in discovered if url not in reviewed]
    return dict(list_appearances=observations, duplicate_appearances=observations - len(listed),
                unique_jobs=len(discovered), reviewed=len(roles), roles=roles, unreviewed=unreviewed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path)
    path = parser.parse_args().observations.resolve()
    try:
        result = shortlist(json.loads(path.read_text(encoding="utf-8")), path.parent)
    except (KeyError, OSError, ValueError, TypeError) as exc:
        parser.exit(1, f"{parser.prog}: {exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
