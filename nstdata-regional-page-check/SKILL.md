---
name: nstdata-regional-page-check
description: Check what the same landing page, storefront, or campaign URL shows in different countries using Nstdata Crawl country routing. Compare redirects, visible language, currency, offer copy, availability or calls to action against launch expectations, with page evidence and screenshots. Use for localization QA and country-specific rollout checks.
license: MIT
---

# Nstdata Regional Page Check

Give a launch owner a market-by-market answer to “What does a visitor see, and does it match our brief?” Compare the same entry URL across the requested countries. For shopping recommendations or a price watch across retailers, use a shopping workflow.

## Set up the comparison

Use the user's URL, countries and acceptance criteria. Ask for the URL or countries if missing. If the brief gives no expected behavior, run an observational comparison and state the differences. A common language, a shared URL or identical prices can be intentional.

Hold the URL including its query, device, render options, cookies and language headers constant so the requested country is the variable. Start with fresh, signed-out requests unless the brief specifies otherwise. Manually selecting a country, setting a locale cookie, or opening a different country URL tests a different journey; label it separately when requested. Use country codes accepted by the registered tool, e.g. US and GB.

## Capture each market

Use the connected [Nstdata Crawl MCP](https://docs.nstdata.io/docs/mcp-server/tools) for all live retrieval. If its tools are unavailable, identify the missing MCP connection and resume when connected. Local file tools can assemble the returned evidence into a report.

1. Find the registered Nstdata Crawl scrape, result and reference-reading tools in the current client. Submit one single-page scrape per (entry URL, country), binding the task ID to that pair immediately. Set `options.proxy.country` and usually `options.onlyMainContent: false` so headers, banners and footers are visible. Request Markdown and a screenshot; add HTML when the brief needs markup. Match render settings for every market. A targeted screenshot can make a below-the-fold price or CTA legible; identify the region of the page it covers.
2. With async mode, pass the submitted ID as `taskId` to `nstdata_crawl_scrape_result`. A processing task may temporarily return `success: false`; wait and recheck that ID until a terminal status or the run's time limit. A timeout or unreadable acknowledgement can represent work already submitted. Avoid duplicate submissions. Finish other markets even if one fails.
3. Inspect the target HTTP status, title and actual body. A consent screen, challenge, global country picker, or unexpected redirect may itself be the visitor experience. Record it. Use a final URL only when explicitly reported as such or observed in a browser; keep the input URL, canonical URL and regional links distinct. A requested proxy country records routing intent. Claim an independently verified exit location only with separate evidence for that request.
4. For a `markdownRef` or `screenshotRef`, pass the actual reference and matching format to `nstdata_crawl_read_result`. For text, follow returned `nextOffset` until the needed evidence is read. For an image, follow offsets to the end, base64-decode each chunk separately, join the bytes in order and check the resulting image opens. Detect repeated offsets, gaps and incomplete data. Keep usable text evidence if the screenshot is missing. Exclude opaque refs and credentials from the shared report.

Example MCP input for one route:

```json
{
  "url": "https://example.org/campaign",
  "mode": "async",
  "formats": ["markdown", "screenshot"],
  "options": {"proxy": {"country": "GB"}, "onlyMainContent": false}
}
```

Open every screenshot and label what it actually shows. A screenshot request for a selector can still yield a viewport above the requested element. Cite the returned text for fields visible only below the fold. When testing a simpler text-only fallback, apply the same settings to both markets and report screenshot availability separately.

## Decide and report

For each requested check, quote a short piece of visible evidence or point to a local screenshot. Distinguish visible copy from metadata: an HTML language tag alone cannot establish the language of a banner, and currency options in a picker do not establish the active currency. Preserve literal price/currency strings; a bare dollar sign can be ambiguous. Attribute values to the correct product, offer, or page section. Record the observation time with timezone.

| Field | Acceptance rule |
|---|---|
| Pass | The observed evidence satisfies an explicit expectation for that market. |
| Mismatch | Usable evidence directly contradicts that expectation. |
| Observed | The field was readable and no expectation was supplied for it. |
| Unverified | The response or evidence cannot establish this field. Give the reason. |

Return a compact table with one row per market and check, or one row per market for a small comparison. Include the input URL, requested routes, time, expected values where supplied, observed values, verdicts and evidence. Lead with mismatches and unverified required fields. If there were no expected values, describe the differences without a launch verdict. For an overall verdict with expectations, use mismatch if any required check mismatched, otherwise unverified if any required check was inconclusive, otherwise pass. Keep optional visual evidence separate from required checks.

Save a local report and openable country-labelled screenshots when the client supports files. Preserve the evidence language in excerpts and use the user's language for findings. A regional check is a point-in-time observation under the recorded settings.
