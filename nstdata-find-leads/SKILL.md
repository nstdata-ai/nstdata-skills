---
name: nstdata-find-leads
description: Find professionals at companies matching a target industry, geography and role using Nstdata Crawl MCP and official company websites. Use for requests such as finding partnership leads at five US ecommerce SaaS companies. Return names, exact titles, evidence of fit and any requested published business contact routes, with missing fields identified.
license: MIT
---

# Find people at target companies

Extract the required industry, geography, role, scope and count. Count companies separately from people. For a named-company list, preserve all requested accounts. For discovery, use candidate domains as starting points and qualify each company from its own pages. A request for a company mailbox alone fits `nstdata-business-contacts`.

## Qualify the company and the person

1. Collect web evidence exclusively through the connected Nstdata Crawl MCP. Read the company's product, about, legal or investor page for its business and location. Apply a country filter to the company or person as requested. Distinguish headquarters, incorporation and a regional sales office. A partner directory can identify candidates for further verification on their own sites.
2. Follow official links to leadership, partner programs, agency or technology alliances, staff biographies and recent appointments. An official sitemap can help locate these pages. Use `nstdata_crawl_scrape` with full-page Markdown for navigation and contact links. Resume an asynchronous scrape with `nstdata_crawl_scrape_result` using its returned task ID. For deferred text, use `nstdata_crawl_read_result` with the actual reference, format and successive `nextOffset` values. Check the status, page identity and substantive content before treating a read as evidence.
3. Find a passage that binds the full name, employer and exact role to the requested responsibility. Preserve distinctions such as global partnerships, agency partnerships or technology alliances. A customer quote on a vendor's website can name the customer's partnerships director. Check the employer attached to the quote. A sales title, byline or CEO title alone does not establish ownership of partnerships.
4. Prefer an active team page or partner-program contact block. An event bio or appointment proves the role as of the stated date. Seek a current source or label the role as dated and current tenure unconfirmed. Keep conflicting titles visible when the sources do not resolve them.

## Verify the public contact route

When requested, look for a business email, work phone, professional profile or meeting link that the company explicitly associates with the named person. Keep the published destination and the official page where the association appears. Label profiles as profiles. Check links or HTML through Crawl if Markdown loses a destination. Do not construct email addresses or profile URLs from names or patterns.

If the company instead publishes a partnerships mailbox, application form or partner portal, label it as a **team** route with its scope. Describe a signup as a signup and a referral as a referral. A general support address, press mailbox or customer testimonial supplies no direct route to the prospect. Complete the research without form submission or outreach.

## Deliver the shortlist

Deduplicate company aliases and repeated biographies. Rank verified matches by role fit and evidence, then include partial company rows with the missing fields marked. Give the checked date, company, name, exact title, relevant scope, public personal business contact and separate team route. Link the sources for role and channel independently whenever they differ. Distinguish a readable page with no matching field from a blocked or unreadable source. Report the number of qualified companies, verified people and direct channels. A team contact does not count as a verified person.
