---
name: nstdata-news-coverage
description: Build a dated news digest from official company newsrooms using Nstdata Crawl MCP. Use for requests such as a roundup of last month’s news from two competitors, weekly announcement roundups, or a list of product and company news with original links. Verify publication dates, merge duplicate coverage and sort newest first.
license: MIT
---

# Compile news from official company sources

Resolve the companies, requested sources and reporting window. Interpret “last month” as the previous calendar month in the user's time zone. Record the inclusive dates. For an article with only a calendar date, retain the publisher's displayed date. For a timestamp with an explicit offset, convert it to the reporting time zone before filtering.

## Find the announcements

1. Collect all web evidence through the connected Nstdata Crawl MCP. Start from each company's official newsroom or its homepage. Follow links to its press releases, company news or product announcements. If the press room only offers contact details, a brand kit or external coverage, follow the official site's dated news category and identify that category in the report. For a supplied article, read the original directly.
2. Read archives with `nstdata_crawl_scrape`, Markdown and `options.onlyMainContent: false`. Main-content extraction can silently omit entire news cards. Use links or HTML when archive navigation is missing. For an async scrape, poll the returned task ID with `nstdata_crawl_scrape_result`. For deferred text, pass the actual reference to `nstdata_crawl_read_result` with its matching format and continue from each returned `nextOffset` until the relevant section is complete.
3. Follow archive pages, date filters or an official feed until the chronological listing passes the start date or runs out. Check featured cards separately from the regular list. One old pinned item does not establish coverage of the whole window. Record which archives and pages were covered, including the boundary item or other stopping evidence. If navigation, retrieval or date verification fails, identify the gap.

## Verify and merge

- Open each distinct candidate on the publisher's site. Capture its headline, original URL, first publication date and a fact from the article body. If the displayed date is missing, ambiguous or labeled as an update, inspect the article HTML for `datePublished`, `article:published_time` or a CMS first-publication field on the matching article record. Check the record's URL or slug to avoid using an author profile's date. Keep an event date, award year, archive sorting date and `dateModified` separate from first publication. If the date is still unresolved, show the candidate separately from the dated results.
- Retain each discovery page for provenance. Group repeated archive sightings by publisher and verified canonical article URL. Resolve relative links, drop fragments and known tracking parameters, and preserve parameters that identify the article. Merge translations, mirrors or syndicated copies when the article itself establishes the same announcement. Keep independently issued announcements and distinct same-day stories separate.
- Include only the agreed types of news. A tutorial on a company blog or a third-party headline linked from a press room may be outside that scope. Attribute company claims to the publisher and keep the summary to what the original supports.

## Return the digest

Give the reporting window, time zone, official sections checked and verified count per company. Sort by publication date descending, then by publisher and headline for ties. Each row needs a date, publisher, headline or faithful translation, one-sentence summary and a direct link to the original. Report how many in-scope sightings merged into unique stories and give an example when duplicates occurred. Distinguish a verified empty window from an archive that could only be checked in part.
