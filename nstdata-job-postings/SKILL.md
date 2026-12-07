---
name: nstdata-job-postings
description: Find and screen vacancies from company careers pages and public job boards using Nstdata Crawl MCP. Use for requests like “Which Python jobs allow remote work from anywhere?” or “which listed roles match my location and contract type?” Return a shortlist with role-specific evidence and application or detail links.
license: MIT
---

# Screen job postings

Start from the named board, employer or careers page. Translate the user's must-haves into separate checks (for example, fully remote, eligible from Spain, permanent contract). Use preferences to rank confirmed matches. If the user only asks what is listed, return the observed listings without inventing filters.

## Read the board

- Use only Nstdata Crawl MCP to collect pages. Call `nstdata_crawl_scrape` on the index with Markdown and links and `onlyMainContent: false` to retain navigation. For async scrapes, save the returned ID and use `nstdata_crawl_scrape_result`. If a result is deferred, read the actual `markdownRef` or `htmlRef` with `nstdata_crawl_read_result` using the matching format and each returned `nextOffset`.
- Identify job cards and their detail links. Ignore location, saved-job, category and adjacent-job navigation links when counting jobs. Preserve the posting ID, including meaningful query parameters or hash routes. A repeated detail URL counts once. Identical titles can belong to different postings.
- Follow the observed next-page link. If Markdown omits it, inspect the MCP-returned links or HTML. Compare posting IDs between pages. Stop on the requested limit, end of results, repeated cursor or a page adding no new IDs. Record which happened. Keep filtered views separate from numbered pages. If the board offers a remote filter, cross-check the main list when the user's scope or page budget permits.

## Check a role

- Fetch the individual description for shortlisted roles. Check HTTP status, page identity, and any explicit closing date, closure notice or redirect. Record the observation date separately from the posted date. Flag a listed role whose current application status could not be verified. Preserve the published pay range with currency and period when relevant.
- Read the job's description, work arrangement and restrictions together. “Remote” alone leaves country eligibility open. Distinguish required residence or work authorization from working-hour overlap. Flexible working can include on-site days. Do not borrow requirements or benefits from another card or from the page footer.
- When the board contradicts itself, follow a linked employer or ATS page for the **same requisition** if available. Match the employer and role, retain both sources, and explain which evidence resolves the specific conflict. If it persists, mark the criterion unknown. A generic careers homepage cannot settle a particular role's eligibility.
- For each must-have record **yes**, **no**, or **unknown**. Attach short verbatim evidence from the relevant posting for each yes or no. Include both excerpts for a contradiction. One no excludes a role; otherwise any unknown keeps it under “needs verification”. Explicitly closed postings are excluded from an open-role shortlist.

## Deliver

Show confirmed matches first with employer, role, the decisive condition, and a job-detail or observed application link. Include unresolved cases when they matter to the user. State how many unique listings were discovered, how many details were reviewed, the pages covered and the date checked. A sampled shortlist should name its sample size. Do not contact employers or submit applications as part of screening.

For a repeatable local audit use the bundled [shortlist helper](scripts/shortlist.py). It takes a JSON observation file and writes the reconciled results to standard output:

```sh
python3 <skill-dir>/scripts/shortlist.py observations.json > shortlist.json
```

Supply `sources` keyed by local labels, each with its actual `url` and relative `file` containing a captured excerpt. For each list give its source and the observed job URLs. Give one review per checked posting. A check can cite multiple sources. The helper verifies quoted text and counts coverage; the agent judges what each excerpt means for the specific role.

```json
{
  "criteria": ["worldwide_remote"],
  "sources": {
    "board": {"url": "https://example.org/jobs", "file": "list.md"},
    "detail": {"url": "https://example.org/jobs/123", "file": "role.md"}
  },
  "lists": [{"source": "board", "jobs": ["https://example.org/jobs/123"]}],
  "reviews": [{
    "url": "https://example.org/jobs/123",
    "title": "Python Engineer",
    "employer": "Example",
    "checks": {
      "worldwide_remote": {
        "verdict": "yes",
        "reason": "The role accepts applicants in any country.",
        "evidence": [{"source": "detail", "quote": "Fully remote, any country"}]
      }
    }
  }]
}
```

Omit an unverified check or mark it unknown with a reason. For an explicit closure, supply `closed_evidence` as a list of source and quote pairs. For a user-supplied job URL with no index, leave `lists` empty and include the reviewed URL in `sources`.
