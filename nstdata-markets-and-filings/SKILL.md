---
name: nstdata-markets-and-filings
description: Use Nstdata Crawl MCP to read official public-company filings and compare reported results. Use for questions such as comparing two industry peers’ revenue, net income and year-over-year changes for the same quarter, finding the source of a reported number, or checking a dated market figure against an issuer or exchange page. Return the period, units, calculation basis and direct source links.
license: MIT
---

# Read public-company filings

Use only the connected Nstdata Crawl MCP for web collection. For a peer comparison, establish the legal issuers, tickers and industry, then select the requested period. If the user leaves the period open, prefer the most recent quarter with comparable statements for both companies.

## Locate the official report

- Start with the issuer's investor-relations filing archive or its regulator or exchange. For US companies, SEC submissions associate a form, report date, filing date, accession number and primary document with each filing. Match these fields within the same entry. Check relevant amendments for changes to the statements. Cite the primary report. Label any earnings release used in place of a statutory filing and identify missing evidence.
- Read the statement with `nstdata_crawl_scrape`. For an asynchronous task, resume its ID with `nstdata_crawl_scrape_result`. If text comes back by reference, use `nstdata_crawl_read_result` with the matching format and returned `nextOffset` until the heading, column periods, units and relevant rows are complete. If the regulator's copy cannot be read, follow the issuer's link to the same filing and match its accession. If Markdown flattens the table, recover its headers and column spans from HTML or cross-check the figures against the filing's tagged facts. Match each fact's issuer, accession, concept, currency and exact start and end dates. Preserve the statement heading, page number or observed anchor.

## Compare like periods and measures

1. Match the actual duration and ending dates. US 10-Q income statements often place three-month and nine-month totals side by side. Select the single quarter and the same quarter one year earlier. Read the comparative as presented in the same filing, including any restatement. Disclose different fiscal calendars, 13/14-week quarters or other differences that affect comparability.
2. Check the entity name immediately above the statement. A joint filing can include separate statements for the listed parent and its operating subsidiary. Take total consolidated revenue and identify the precise earnings line. For example, net income, net income attributable to the parent and net income available to common shareholders can differ. Use the same basis for both issuers, record each original label and flag any mismatch. Keep GAAP/IFRS figures, adjusted metrics, segments and guidance distinct.
3. Preserve currency, scale, signs and accounting parentheses. A dash or blank may have a specific meaning in the filing. Compare percentage growth in each company's reporting currency. For absolute amounts in different currencies, label each one and document any requested conversion.
4. For a positive prior-year base, compute YoY as `(current − prior) / prior × 100` from the reported amounts, rounding only the displayed percentage. Label calculations separately from issuer-reported percentages. For a zero base, give the absolute change. For a prior loss, describe a narrowing loss, widening loss or return to profit and give the amounts. If the issuer supplies a percentage on another convention, attribute it explicitly.

Return a table with the period, currency and scale, both years' amounts, YoY changes and a direct original link for each company. State the accounting basis. Leave unverifiable values marked as unavailable and explain which evidence was missing.

## Other market disclosures

For a requested dividend, earnings date or historical price, read the dated issuer announcement or exchange record through Crawl. Distinguish declaration, ex-dividend, record and payment dates, scheduled earnings from reported results, and adjusted from unadjusted prices. For a quote, state the market timestamp, currency and any published delay. A page retrieval time alone does not establish a live price.
