"""Save evidence-backed pricing snapshots and compare two independent observations offline."""
import argparse
from datetime import datetime
from decimal import Decimal
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit


NUMBER = re.compile(r"(?:0|[1-9][0-9]*)(?:\.[0-9]+)?\Z")


def required(record, key):
    value = record[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Expected nonempty text for {key}")
    return value


def timestamp(data):
    value = datetime.fromisoformat(required(data, "observed_at").replace("Z", "+00:00"))
    if value.utcoffset() is None:
        raise ValueError("observed_at needs a time zone")
    return value


def index(data, body=None):
    timestamp(data)
    url = urlsplit(required(data, "source_url"))
    if url.scheme not in ("http", "https") or not url.hostname or url.username is not None:
        raise ValueError("Expected a public source URL")
    required(data, "scope")
    required(data, "task_id")
    rows = {}
    if not isinstance(data["checks"], list) or not data["checks"]:
        raise ValueError("No verified pricing fields to save")
    for row in data["checks"]:
        key = (required(row, "offer"), required(row, "field"))
        if key in rows:
            raise ValueError(f"Duplicate offer/field: {key}")
        required(row, "value")
        required(row, "unit")
        quote = required(row, "quote")
        if body is not None and quote not in body:
            raise ValueError(f"Evidence missing from capture: {key}")
        rows[key] = row
    return rows


def snapshot(data, capture, dest):
    raw = capture.read_bytes()
    index(data, raw.decode("utf-8"))
    result = dict(data, capture_sha256=hashlib.sha256(raw).hexdigest())
    with TemporaryDirectory(dir=dest.parent) as temporary:
        staged = Path(temporary) / "snapshot.json"
        staged.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.link(staged, dest)


def value(row):
    raw = row["value"]
    return Decimal(raw) if NUMBER.fullmatch(raw) else raw


def compare(before, after):
    old, new = index(before), index(after)
    if (before["source_url"], before["scope"]) != (after["source_url"], after["scope"]):
        raise ValueError("Different source or billing/market scope")
    if before["task_id"] == after["task_id"] or timestamp(after) <= timestamp(before):
        raise ValueError("Expected a newer observation from a separate task")
    findings = []
    for key in sorted(old.keys() | new.keys()):
        left, right = old.get(key), new.get(key)
        row = {"offer": key[0], "field": key[1], "before": left, "after": right}
        if left is None:
            status = "newly_observed"
        elif right is None or left["unit"] != right["unit"]:
            status = "unverified"
        elif value(left) == value(right):
            status = "unchanged"
        else:
            status = "changed"
            a, b = value(left), value(right)
            if isinstance(a, Decimal) and isinstance(b, Decimal):
                row["delta"] = format(b - a, "f")
        findings.append(dict(row, status=status))
    return findings


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def markdown_brief(before, after, findings):
    def cell(text):
        return " ".join(text.splitlines()).replace("|", "\\|")

    def shown(check):
        return cell(check["value"] + " " + check["unit"]) if check else "—"

    counts = Counter(row["status"] for row in findings)
    lines = [
        "# Pricing change report", "",
        f"{before['observed_at']} → {after['observed_at']}", "",
        cell(after["scope"]), "", f"Source: <{after['source_url']}>", "",
        f"{counts['changed']} changed · {counts['unchanged']} unchanged · "
        f"{counts['newly_observed']} newly observed · {counts['unverified']} unverified", "",
        "| Offer | Field | Before | After | Result |", "|---|---|---:|---:|---|",
    ]
    order = ("changed", "unverified", "newly_observed", "unchanged")
    for row in sorted(findings, key=lambda item: order.index(item["status"])):
        status = row["status"].replace("_", " ")
        if "delta" in row:
            sign = "+" if Decimal(row["delta"]) > 0 else ""
            status += f" ({sign}{row['delta']} {cell(row['after']['unit'])})"
        lines.append(f"| {cell(row['offer'])} | {cell(row['field'])} | {shown(row['before'])} "
                     f"| {shown(row['after'])} | {status} |")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    save = commands.add_parser("snapshot", help="Save a new evidence-checked snapshot")
    for arg in ("observation", "capture", "destination"):
        save.add_argument(arg, type=Path)
    diff = commands.add_parser("compare", help="Print field-by-field results as JSON")
    for arg in ("before", "after"):
        diff.add_argument(arg, type=Path)
    diff.add_argument("--format", choices=["json", "markdown"], default="json")
    args = parser.parse_args()
    if args.action == "snapshot":
        snapshot(load(args.observation), args.capture, args.destination)
    else:
        before, after = load(args.before), load(args.after)
        findings = compare(before, after)
        if args.format == "markdown":
            print(markdown_brief(before, after, findings))
        else:
            print(json.dumps(findings, indent=2, ensure_ascii=False))
