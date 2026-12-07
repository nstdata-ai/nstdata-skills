---
name: nstdata-store-locations
description: Find a brand's physical stores in a city or district using Nstdata Crawl MCP. Use for requests like listing Shanghai store addresses, Sunday hours and holiday exceptions. Return official branch links, opening hours for the requested day, and the scope and dates of any published exceptions.
license: MIT
---

# Find a brand's stores and opening hours

Start with the requested brand, city and day in local time. For a named holiday or date, answer for that date. For a general Sunday query, distinguish the recurring schedule from a page showing just one particular Sunday.

## Find the branches

- Use only the connected Nstdata Crawl MCP for live reads. Start at the brand's official store locator. Use the requested city's section, filter or linked city page. Some locators group nearby cities, counters and collection points together. Check each result against the city and branch type the user asked for.
- Request Markdown and links with `nstdata_crawl_scrape`. Use `onlyMainContent: false` for directories or branch pages when navigation, addresses or schedules are outside the article body. Follow the actual detail links, pagination or a bounded Crawl job when needed. Deduplicate by the brand's store ID or detail URL. State which directory and branch types define the list, and where coverage stopped.
- For an async scrape, resume its task ID with `nstdata_crawl_scrape_result`. When content is deferred, use `nstdata_crawl_read_result` with the actual reference, matching format and returned `nextOffset`. Check HTTP status, page identity and useful content. If Markdown drops table headers or address fields, request HTML and inspect the labelled rows, embedded store data or branch-specific structured data.

## Verify each field

| Field | Evidence to keep |
| --- | --- |
| Address | Match the store name to its street, number and floor or unit when published. Check another official language version or a brand-linked location page if the detail page gives only transit directions. Keep a partial address labelled as such. |
| Sunday hours | Prefer an explicit Sunday row or a day range that includes Sunday. If the branch publishes a single untitled daily range under store hours, quote it and label it as the general schedule. A dated seven-day calendar supports the Sunday actually displayed. Preserve split shifts, closures and any next-day closing time. |
| Holiday exception | Look for holiday text adjacent to hours and follow relevant official notices. Record the applicable store, facility, date or recurring holiday rule, and the adjusted hours or closure. A holiday sale alone gives no opening hours. Keep an advisory such as “hours may vary” as an advisory. |

A restaurant, children's area, pickup desk, parking garage or the host mall can run on a separate schedule. Attribute an exception to exactly the place named in the evidence. Apply a chain-wide notice to a branch only when its scope includes that location. Keep historical notices tied to their stated year. If the official pages give conflicting hours, retain both sources and check the publication or effective dates before selecting one.

## Return the list

Use one row per branch in the user's language: branch, address, Sunday hours, holiday exception and official source links. Cite each field's source when the information comes from different pages. Include the observation date and the timezone when useful. State “no store-wide exception shown on the pages checked” when the pages supply regular hours only. A failed read is an unverified field. Include the relevant excerpt or a structured evidence file when the user asks for verification.
