---
name: nstdata-seo-audit
description: Audit a public page or a bounded sample of a site for title, meta description, H1, declared canonical and internal links using Nstdata Crawl MCP. Use when the user wants concrete on-page SEO fixes, source evidence or a check of links before launch. Deliver affected URLs, prioritized edits and a way to verify each fix.
license: MIT
---

# Nstdata on-page SEO audit

Give a site owner an actionable answer to “What should I change on this page, and where is the evidence?” Report in the user's language and draft replacements in the page's language. Keep confirmed defects, editorial opportunities and unverified checks distinguishable.

## Capture the page

Use only Nstdata Crawl MCP for all live retrieval, including destination checks. With the registered single-page scrape tool request HTML with full-page content (`onlyMainContent: false`). If the HTML starts at an article or omits the head, a returned raw source may help: request/read the raw format supported by the connection and verify that it is actually HTML. Use Markdown only as supporting text. Capture the requested URL, observation time, target HTTP status if supplied and task ID. Record a final URL only when reported.

Resume async scrapes by ID. For an `htmlRef`, read the actual reference using `nstdata_crawl_read_result` with `format: "html"`; append each chunk once using the returned `nextOffset`. Check for truncation, gaps, login/challenge content or generic error pages. For binary raw references, decode each base64 chunk before joining bytes. Redact private refs and credentials from shared artifacts. Save HTML evidence as inert text (e.g. `page.html.txt`).

## Inspect five things

Use the bundled [offline inspector](scripts/inspect_page.py) or an equivalent HTML parser. The helper takes the actual document URL for resolving links. If a redirect leaves that URL unknown, disclose use of the input URL and verify relative destinations before judging them.

```sh
python3 <skill-dir>/scripts/inspect_page.py page.html.txt --url https://example.org/docs/
```

| Check | Evidence and decision |
|---|---|
| Title | Inspect actual head title elements. Quote the text; flag empty, conflicting or misleading titles. Compare similar pages when alleging duplication. SVG icon titles do not count. |
| Description | Inspect head meta elements named description. Quote the content or show that the explicitly bounded head contains zero matches. A social preview description is a separate field. Suggest page-specific copy grounded in the article. |
| H1 | Record H1 text and count, including nested inline text. Assess whether it identifies the page and matches its purpose. Multiple headings need context before assigning a defect. |
| Canonical | Inspect HTML head links whose rel includes canonical; record the literal href and resolved URL. Compare the target's HTTP status, page identity and its own declaration where feasible. A slash/index alias or deliberate cross-domain canonical can be valid. HTTP Link headers require separate evidence; the declaration alone cannot confirm search-engine selection. |
| Internal links | Inspect actual anchors, label text, base URL and destinations. For a default sample stay on the same origin. Remove fragments only for HTTP fetching, preserving them for optional target ID/name checks. Exclude assets, search/forms and state-changing links from routine sampling. |

The inspector reports literal tags and line numbers, headings, same-origin anchors and fragment IDs. It does not fetch links or decide if a missing tag is a defect. Keep evidence tied to the returned representation. An absent tag in a partial or cleaned document stays unverified; with a well-bounded full head, describe its absence in that inspected HTML.

## Check destinations and recommend changes

Pick representative content, navigation and canonical targets within the agreed page budget. Reuse each fetched document for status, identity, metadata and fragment checks. Preserve meaningful queries. A successful MCP task can contain an HTTP error. A timeout, rate limit or blocked fetch alone is inconclusive. Look for soft error pages even when HTTP is 200. Before calling a fragment broken, account for dynamically inserted anchors and any partial HTML.

Lead with the highest-priority concrete edit. For each finding give the URL, literal evidence or local capture line, a proposed change and an acceptance check. For a clean check, record the verified result and why it can be retained. Include sample size, source links, linked-page HTTP results and limits of coverage. Avoid invented SEO scores, traffic forecasts or ranking claims. The requested deliverable is the report; editing the audited website is a separate action.
