---
name: nstdata-business-contacts
description: Find published departmental email addresses, business phone numbers and contact forms on organizations’ official websites using Nstdata Crawl MCP. Use for requests such as “How can I contact this company about press or partnerships?” or “which of these vendors publishes a sales contact?” Return a source link for each contact and preserve the order of supplied website lists.
license: MIT
---

# Find the right team to contact

Answer the practical question “Where does this organization ask people with my inquiry to go?” Treat media, sales, partnerships, donations and customer support as distinct purposes. Follow any country, brand or product scope in the request.

## Read the official pages

1. Start from the supplied website or an identifiable official domain. If only an ambiguous name is available, ask for its website. Use the connected Nstdata Crawl MCP for every live read. On a homepage request Markdown and links with `nstdata_crawl_scrape` and `onlyMainContent: false` to keep footer channels. When a contact or department page is already known, go there directly.
2. Follow observed Contact, Press, Partnerships, Support or other links relevant to the inquiry. A hosted form on another domain can be official when the organization's page explicitly directs the reader there. Retain that referring page. Stop once there is sufficient evidence for each requested purpose, or report which relevant pages could be checked.
3. Resume an async scrape with its actual task ID in `nstdata_crawl_scrape_result`. For a `markdownRef` or `htmlRef`, use `nstdata_crawl_read_result` with the matching format and each returned `nextOffset`. Check the page identity, HTTP status and body. If a contact label lost its destination in Markdown, inspect the same page's links or HTML through Crawl MCP. Record an interrupted or blocked read separately from a readable page with no matching public channel.

## Verify the route

- Capture a short excerpt that connects the **purpose** to the **destination**. If a heading provides the purpose, keep it with the neighboring contact line. An address repeated in every footer establishes a central contact only if it is labelled that way.
- Copy a shared mailbox displayed in the text or in a relevant `mailto:` link. Strip subject and body parameters from the address. Report shared business phone numbers with published dialing details. Never infer an address from the domain, a naming pattern or an employee's name.
- Label the channel as email, phone, form or contact page. Verify a form from visible fields or its HTML. If only the official referral is readable, describe it as a linked contact page and state the verification limit. A donation checkout or a newsletter signup cannot establish a support or partnerships channel. Reading a form requires no submission.
- Keep qualifications attached to the result. A mailbox for matching gifts applies to matching gifts. If no purpose-specific channel is published on the pages checked, leave that field empty. A published general channel may be offered separately with its actual label.

## Return the contacts

Use the user's language. For a single organization, give one row per requested purpose with the channel, destination and the official page that supports the association. Say when the pages were checked. Limit results to published organizational channels. This skill ends with the contact information.

For a supplied list, preserve each input row, its order and duplicates. Reuse the capture for a repeated website. Record the outcome per purpose as `found`, `not_published_on_checked_pages`, or `incomplete` when a failed read leaves the answer open. Leave unavailable destination fields empty and include checked URLs or the fetch error so the user can distinguish those outcomes.
