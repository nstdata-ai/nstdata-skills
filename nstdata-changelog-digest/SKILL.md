---
name: nstdata-changelog-digest
description: Summarize published product updates from official changelogs and release notes using Nstdata Crawl MCP. Use for requests like recent changes to a product, release roundups for a date range, or a competitor’s latest launches. Return dated highlights, affected users when evident, and source links.
license: MIT
---

# Product changelog digest

Give the reader a dated list of shipped changes they can trace to the publisher. Start with the changes that matter to the requested audience. Keep the publisher’s qualifiers, including beta, platform and rollout scope. A release mentioning an upcoming feature is evidence of an announcement only.

## Find the releases

- Use only Nstdata Crawl MCP for live collection. Start with the official changelog, release archive or a repository linked by the publisher. Read the archive with `nstdata_crawl_scrape`, requesting Markdown. Follow observed release-detail or previous-page links when the index provides only titles or the requested period continues. For an archive spanning many pages, use a bounded `nstdata_crawl_start`, then `nstdata_crawl_status` and `nstdata_crawl_pages` with returned cursors.
- Keep the task ID and resume async single-page reads with `nstdata_crawl_scrape_result`. With a `markdownRef`, call `nstdata_crawl_read_result` starting at zero. Advance using each returned `nextOffset`. Record the actual URLs, HTTP status when available and how far the archive was read. When the release index is in descending date order, check pinned entries and read through the first older dated release past the requested interval. A partial archive can support a bounded digest when both interval boundaries are established.
- Use the publisher’s release date. Distinguish it from the fetch time, commit date and page modification date. Retain missing dates or conflicting dates for review. For “latest” without a period, choose a modest count of confirmed releases and state it. For a period, use inclusive dates and record the chosen bounds. Preserve separate components, channels and prerelease tags when grouping.

## Group the evidence

Save the exact Markdown section for each observation, starting at its release heading and ending before the next release. A header alone suffices for an index observation if a detail page supplies the changes. Keep the section URL or an observed release permalink. Use the archive URL and the exact heading when the capture exposes no deep link. Record one short verbatim passage per highlight and check that it supports both the claim and its version.

The [offline helper](scripts/digest.py) accepts UTF-8 JSON with a `product`, optional ISO dates `from` and `through`, and a list of `observations`. Example input for one captured section:

```json
{
  "product": "Example",
  "from": "2025-02-01",
  "through": "2025-02-28",
  "observations": [{
    "source": "https://example.org/releases/2.1",
    "file": "evidence/2.1.md",
    "heading": "## 2.1 — February 5, 2025",
    "version": "2.1",
    "date_text": "February 5, 2025",
    "highlights": [{"text": "Exports support CSV.", "quote": "Added CSV export."}]
  }]
}
```

- Provide a heading copied from the capture and the publisher’s original date text. The helper reads ISO, English month-name and Chinese calendar dates. Leave an absent date empty. Unrecognized dates are reported for review. For a versionless update, supply its observed official `permalink` and omit `version`. Without a distinct entry URL, the helper retains the dated heading as a single observation. Review any possible overlap manually before reporting the release count.
- Use `component` and `channel` on observations when they distinguish different releases. Entries with the same identity across an index and a detail page count once. Use a consistent summary for the same change across sources. Attach distinct quotations to that summary or leave index-only highlights empty. Keep distinct updates that happen to share a publication date.
- Run the helper locally. It checks evidence strings against the captured text, resolves dates, merges observations and applies the date window. Its JSON output includes excluded and unresolved entries.

```sh
python3 <skill-dir>/scripts/digest.py observations.json > digest.json
```

## Deliver the digest

Write in the user’s language. For each release give its date, version or official title, the material change and its source. Include user impact only where the evidence supports it. Report the period or release count, pages used, duplicates merged and any gap that affects coverage. If the window is empty, distinguish a fully inspected interval from an interrupted capture. Keep only local files unless the user asks for publication or recurring delivery.
