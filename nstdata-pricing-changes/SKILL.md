---
name: nstdata-pricing-changes
description: Track changes to a competitor's SaaS pricing and included quotas with Nstdata Crawl MCP. Use for baselining pricing pages, comparing a new check with a previous snapshot, or finding price increases and allowance cuts even when the subscription price stays the same. Deliver an old-to-new brief with dated source evidence.
license: MIT
---

# Track SaaS pricing changes

Answer “Which plan got more expensive, and which plan gives us less for the same fee?” On the first check, deliver a current pricing table and save the baseline. On a recheck, lead with verified changes and link both dated snapshots.

## Capture comparable offers

- Use only the connected Nstdata Crawl MCP for live collection. Start from the official pricing URL. If the rendered page omits prices, follow an explicitly linked first-party pricing table or use supported render actions to select the requested billing period. Keep the successful evidence URL for subsequent checks.
- Use a new single-page scrape for each observation. Keep its task ID and the time you read its result, including time zone. Resume an async job via `nstdata_crawl_scrape_result`. Request Markdown; read a `markdownRef` using `nstdata_crawl_read_result` with the actual reference, format and returned offsets. Check target HTTP status, content and truncation. An error, consent screen or incomplete read cannot establish a price change.
- Record product, market, currency as displayed, billing interval and commitment, seat/unit basis, selected volume and promotion terms when relevant. Reuse the same scope on both runs. Keep recurring subscription fees, introductory discounts, overages and add-ons in separate fields. “$12/month billed annually” and a monthly subscription need separate comparisons. Use the observed symbol when the source leaves the ISO currency ambiguous.
- Within that scope, identify each offer by a stable plan and variant label. A plan can have multiple prices on the same page. Explicitly distinguish, for example, the lowest published band and the next band. Reconcile identities against the evidence on every run. If bands were reordered or added and identity is uncertain, mark the old offer unverified. Never match on page order alone or silently fold two bands into one.
- Extract the price and requested allowances, preserving the meter and period (emails/month, contacts, included seats, etc.). Record a short exact excerpt per field, including the offer row or surrounding plan context. Give zero, unlimited, custom pricing, and an undisclosed value distinct treatment. Omit a missing field from a partial observation and identify it in the report.

## Keep a baseline

Save the MCP-returned UTF-8 Markdown locally alongside a dated snapshot. Give the [offline helper](scripts/price_watch.py) a JSON observation containing `source_url`, `scope`, timezone-aware `observed_at`, `task_id` and `checks`. Each check has an `offer`, `field`, normalized string `value`, comparable `unit` and verbatim `quote`. Example check:

```json
{
  "offer": "Pro / entry",
  "field": "included emails",
  "value": "50000",
  "unit": "emails/month",
  "quote": "| Pro | $20/mo | 50,000 | $0.90 |"
}
```

Use plain decimal strings without separators for numbers; reuse the same normalized spelling for explicit text values such as `unlimited`. Confirm which table header and row each value belongs to. The helper verifies excerpt presence and stores the capture hash; the agent checks that the excerpt supports the normalized value.

```sh
python3 <skill-dir>/scripts/price_watch.py snapshot observation.json page.md baseline.json
python3 <skill-dir>/scripts/price_watch.py snapshot recheck.json recheck.md current.json
python3 <skill-dir>/scripts/price_watch.py compare baseline.json current.json
```

Add `--format markdown` to the comparison for a ready-to-share field table with changes first. The JSON view includes both supporting excerpts. In a localized brief, translate labels while retaining the vendor's names, amounts and units.

Write snapshots to new paths. Create the first baseline only after the requested fields have been verified, or explicitly narrow and label the scope. On later runs compare to the last verified baseline. Report gaps in a partial snapshot and keep the earlier baseline for the next run. Raw text, task IDs and observation timestamps describe the fetch; they do not establish when a vendor changed its prices.

## Report the decision

- For a baseline, give the observed price and allowances per offer, the time and source. For a comparison, show before → after, absolute delta in the same unit and the affected offer. Highlight an unchanged fee with a reduced allowance. If there are no verified changes, state the exact number of comparable fields and any gaps.
- A new observation of a plan or field means “newly observed.” A missing field or a unit change needs verification. Claim launch or retirement only with positive supporting evidence. Summarize only the tiers and fields inspected.
- Link the report to the two snapshots and the vendor source so the reader can inspect a difference. Use the user's language. A one-off comparison ends with the report. Recurring checks require a separate user request and a host that can keep state and run MCP unattended.
