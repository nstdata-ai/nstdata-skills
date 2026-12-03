"""Reconcile release observations extracted from local Crawl MCP captures."""

import argparse
from datetime import date, datetime
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


def public_url(value):
    parts = urlsplit(value)
    if parts.scheme not in {"http", "https"} or not parts.hostname or parts.username is not None:
        raise ValueError("Expected an HTTP(S) source URL without credentials")
    return value


def release_date(text):
    if not text:
        return None
    for fmt in ("%Y-%m-%d", "%B %d, %Y", "%b %d, %Y", "%d %B %Y", "%d %b %Y", "%Y年%m月%d日"):
        try:
            return datetime.strptime(text, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def require_excerpt(value, section):
    if not isinstance(value, str) or not value.strip() or value not in section:
        raise ValueError(f"Missing or unmatched evidence: {value!r}")
    return value


def digest(data, root):
    product = data["product"]
    since, through = (date.fromisoformat(data[k]).isoformat() if data.get(k) else None
                      for k in ("from", "through"))
    if since and through and since > through:
        raise ValueError("The start date follows the end date")
    groups = {}
    unresolved = []
    for row_number, obs in enumerate(data["observations"]):
        url = public_url(obs["source"])
        path = (root / obs["file"]).resolve()
        path.relative_to(root.resolve())
        section = path.read_text(encoding="utf-8")
        heading = require_excerpt(obs["heading"], section)
        original_date = obs.get("date_text") or ""
        if original_date:
            require_excerpt(original_date, section)
        version = obs.get("version") or ""
        component = obs.get("component") or product
        channel = obs.get("channel") or ""
        evidence = dict(source=url, file=obs["file"], heading=heading, date_text=original_date)
        if version:
            normalized = re.sub(r"^[vV](?=\d)", "", version)
            tag = (r"[vV]?" if normalized[0].isdigit() else "") + re.escape(normalized)
            if not re.search(r"(?<![A-Za-z0-9_.+-])" + tag + r"(?![A-Za-z0-9_.+-])", heading):
                raise ValueError(f"Release tag {version!r} does not match the captured heading")
            identity = ("tag", normalized)
        elif obs.get("permalink"):
            identity = ("entry", public_url(obs["permalink"]))
        else:
            # Two entries can share a date and a generic heading such as "Improvements".
            identity = ("single observation", row_number)
        key = (component, channel, identity)
        if key not in groups:
            groups[key] = dict(component=component, channel=channel, release=version or heading.lstrip("# "),
                               matched_by=identity[0], evidence=[], dates=set(), highlights={})
            if identity[0] == "entry":
                groups[key]["permalink"] = identity[1]
        group = groups[key]
        group["evidence"].append(evidence)
        observed_date = release_date(original_date)
        if observed_date:
            group["dates"].add(observed_date)
        for item in obs.get("highlights", []):
            quote = require_excerpt(item["quote"], section)
            summary = item["text"].strip()
            if not summary:
                raise ValueError("Empty highlight")
            sources = group["highlights"].setdefault(summary, [])
            support = dict(source=url, file=obs["file"], quote=quote)
            if support not in sources:
                sources.append(support)

    releases = []
    outside = []
    merged = 0
    for group in groups.values():
        merged += len(group["evidence"]) - 1
        dates = sorted(group.pop("dates"))
        group["highlights"] = [dict(text=text, evidence=support)
                               for text, support in group["highlights"].items()]
        # A source with no printed date may corroborate a dated detail page.
        unreadable = any(e["date_text"] and not release_date(e["date_text"]) for e in group["evidence"])
        if len(dates) != 1 or unreadable:
            group["reason"] = ("Conflicting release dates" if len(dates) > 1
                               else "Missing or unrecognized release date")
            unresolved.append(group)
            continue
        published = group["date"] = dates[0]
        if (since and published < since) or (through and published > through):
            outside.append(group)
        else:
            releases.append(group)
    releases.sort(key=lambda entry: entry["date"], reverse=True)
    return dict(product=product, window={"from": since, "through": through},
                observations=len(data["observations"]), duplicates_merged=merged,
                releases=releases, outside_window=outside, unresolved=unresolved)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.observations.read_text(encoding="utf-8"))
        result = digest(data, args.observations.resolve().parent)
    except (KeyError, OSError, ValueError, TypeError) as exc:
        parser.exit(1, f"{parser.prog}: {exc}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
