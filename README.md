# Nstdata Skills

[中文](README_zh.md)

Use Nstdata Crawl MCP to scrape a page, crawl a site section, render dynamic content, and export Markdown, HTML, screenshots or PDFs. The 17 independently installable skills use these capabilities for tasks such as exporting documentation, comparing regional prices and auditing SEO.

[Capabilities](#capabilities) · [Connect hosted MCP](#connect-hosted-mcp-with-a-prompt) · [17 skills](#skill-catalog) · [Install skills](#install-skills)

## Capabilities

### Available now

| Capability | What the agent can do |
| --- | --- |
| Single-page scrape | Fetch one URL synchronously or submit it asynchronously and retrieve the result by task ID. For several known URLs, submit one job per URL and run them concurrently within the service limits. |
| Site-wide crawl | Follow internal links from a seed URL. Bound the crawl with `maxDepth`, `maxPages`, `includeUrls` and `excludeUrls`, then check progress and page through the results using the returned cursor. |
| In-site link discovery | Request the `links` format to extract links from a known page. To discover pages within a site, start a bounded crawl from its entry URL and read the crawled page URLs with `nstdata_crawl_pages`. |
| Request settings | Set the proxy exit country or region, supply custom request headers and pass cookies for content the session is authorized to access. |
| Page interactions | Run actions in order before extraction. Click to expand product specifications, fill a field or scroll to load more items. |
| Content extraction and cleanup | Use `onlyMainContent` for the main text, `includeTags` and `excludeTags` to filter HTML tags, `targetSelector` to select a region and `removeSelectors` to remove elements such as ads or navigation. |
| Output formats | Request Markdown, HTML, raw data, links, a screenshot or a PDF. Read large results from their returned references in chunks. Page metadata can include the title, language and HTTP status. |
| Dynamic rendering | Use `jsRender` to run page JavaScript and wait for a duration or a matching element before extracting dynamically loaded content. |
| Task scheduling and retries | The Crawl platform schedules concurrent tasks by priority, controls request rates and can retry transient network failures. Set the scrape timeout with `timeout`. Once you have a task ID, use it to check progress instead of submitting the job again. |

**Hosted MCP tool availability.** The hosted Crawl MCP currently has no standalone Map tool for listing URLs without crawling pages, or Search tool for finding pages across the web by keyword.

## Connect hosted MCP with a prompt

Paste this into your agent to set up the hosted connection in its current client:

```text
Connect Nstdata Crawl MCP in this client using the instructions at
https://raw.githubusercontent.com/nstdata-ai/nstdata-skills/main/nstdata-mcp-onboarding/SKILL.md
```

The [onboarding skill](nstdata-mcp-onboarding/SKILL.md) helps the agent register the hosted endpoint and check tool availability. When the browser opens, sign in to Nstdata if prompted, confirm your **Billing workspace**, then select **Authorize and return**. Account sign-in requires no API key. To connect with a key you already have, choose **Use an existing API Key** on the same page.

You can also read the setup instructions in a terminal.

```sh
curl -fsSL https://github.com/nstdata-ai/nstdata-skills/raw/main/nstdata-mcp-onboarding/SKILL.md
```

The terminal command displays the instructions. After connecting, use [`nstdata-web-scraping`](nstdata-web-scraping/SKILL.md) for everyday Crawl workflows.

<a id="workflow-catalog"></a>

## Skill catalog

### Web pages and developer docs

| Skill | What you can ask for |
| --- | --- |
| [nstdata-web-scraping](nstdata-web-scraping/SKILL.md) | Read a page as Markdown or crawl a section. Resume an existing task by ID. |
| [nstdata-build-crawl](nstdata-build-crawl/SKILL.md) | Add URL-to-Markdown to an application with async task recovery. |
| [nstdata-read-docs](nstdata-read-docs/SKILL.md) | Find the setting and a code example for a specific library version. |
| [nstdata-docs-export](nstdata-docs-export/SKILL.md) | Save a documentation section as Markdown files with a source manifest. |

### Website and product comparisons

| Skill | What you can ask for |
| --- | --- |
| [nstdata-seo-audit](nstdata-seo-audit/SKILL.md) | Check titles, descriptions, H1s, canonicals and internal links. Get fixes tied to individual pages. |
| [nstdata-brand-assets](nstdata-brand-assets/SKILL.md) | Collect a company’s logo, colors and fonts from its official site. |
| [nstdata-regional-page-check](nstdata-regional-page-check/SKILL.md) | Compare the language, currency and offers shown by the same URL in different markets. |
| [nstdata-pricing-changes](nstdata-pricing-changes/SKILL.md) | Save a SaaS pricing baseline and compare plan fees and allowances on a later visit. |
| [nstdata-product-scout](nstdata-product-scout/SKILL.md) | Compare product editions or regional store prices and download an HTML report. |

### News, releases and financials

| Skill | What you can ask for |
| --- | --- |
| [nstdata-news-coverage](nstdata-news-coverage/SKILL.md) | Collect dated stories for a period, deduplicate them and link to the originals. |
| [nstdata-changelog-digest](nstdata-changelog-digest/SKILL.md) | Summarize releases in a date range from official changelogs. |
| [nstdata-markets-and-filings](nstdata-markets-and-filings/SKILL.md) | Compare revenue, net income and year-over-year changes from official filings for the same quarter. |
| [nstdata-video-transcripts](nstdata-video-transcripts/SKILL.md) | Find a passage in a published transcript and cite the timestamp when available. |

### Companies, jobs and places

| Skill | What you can ask for |
| --- | --- |
| [nstdata-find-leads](nstdata-find-leads/SKILL.md) | Find named decision-makers at target companies, with published business contact routes where available. |
| [nstdata-business-contacts](nstdata-business-contacts/SKILL.md) | Find the official sales, partnerships or press inbox, phone number or contact form. |
| [nstdata-job-postings](nstdata-job-postings/SKILL.md) | Shortlist openings by role and location and verify remote-work terms in the listing. |
| [nstdata-store-locations](nstdata-store-locations/SKILL.md) | List a brand’s branches in a city with addresses, opening hours and published holiday exceptions. |

## Install skills

### Already connected to hosted MCP? Install all 17 skills with one prompt

If you can already fetch a page with Nstdata Crawl MCP, paste this into a Cursor, Claude Code or Codex chat that can run terminal commands. A global install makes the skills available across projects for your user account.

```text
I already use Nstdata Crawl MCP. Follow the “Install all 17 workflows without prompts” section in
https://github.com/nstdata-ai/nstdata-skills/blob/main/README.md
Set --agent to my current client and run the global install. Skip the connection helper and reuse
my existing connection and authorization. List this client’s global skills and check all 17 names.
```

After installation, open a new chat and try this SEO check.

```text
Use Nstdata to audit the Sphinx tutorial at https://www.sphinx-doc.org/en/master/tutorial/.
Check the title, meta description, H1 and canonical, and follow one internal link.
Show the page evidence and suggest any edits worth making.
```

If this is your first time using hosted MCP, start with the [connection guide](#connect-hosted-mcp-with-a-prompt).

For command-line installation, use Git and Node.js **22.20.0 or later**. We recommend Node.js 24. The examples target Cursor. For Codex or Claude Code, replace `--agent cursor` with `--agent codex` or `--agent claude-code` in each command. [Installer requirements](https://github.com/vercel-labs/skills)

### Choose skills yourself in a terminal

Run the picker in an interactive terminal. The command below installs for your user account across projects. To install in one project, open its root directory, omit `--global` and choose **Project** if prompted.

```sh
npx skills add nstdata-ai/nstdata-skills --agent cursor --global
```

Use the arrow keys to highlight a workflow, Space to select it and Enter to confirm. The picker lists the **17 workflows** plus one connection helper (18 entries in total), `nstdata-mcp-onboarding`. If you already use hosted MCP, you can skip the helper. If the installer also offers the optional `find-skills` skill, choose **No** to keep just your selections.

### Have your AI install a skill directly

Paste this request into an agent that can run shell commands. Give it the skill name, client and installation scope.

> Install `nstdata-web-scraping` from `nstdata-ai/nstdata-skills` for Cursor in this project. Run the install with `--skill` and `--yes`, then list project skills and confirm the name appears. Reuse my hosted MCP connection.

**Current project** · Run both commands from the project root. The second command should list `nstdata-web-scraping`.

```sh
npx -y skills add nstdata-ai/nstdata-skills --agent cursor --skill nstdata-web-scraping -y
npx -y skills list --agent cursor
```

**Global** · To use the skill across projects for this user, install and verify with `--global` on both commands.

```sh
npx -y skills add nstdata-ai/nstdata-skills --agent cursor --global --skill nstdata-web-scraping -y
npx -y skills list --agent cursor --global
```

To install another workflow, replace `nstdata-web-scraping` with its name from the catalog. The first `-y` lets `npx` fetch the installer. The final `-y` (also spelled `--yes`) confirms the named skill installation. These commands also work when an agent has no interactive terminal.

<details>
<summary>Install all 17 workflows without prompts</summary>

This shell command installs globally for Cursor. For a project install, run it in the project root and omit `--global`. Use the matching list command above to verify the names.

```sh
npx -y skills add nstdata-ai/nstdata-skills --agent cursor --global --yes \
  --skill nstdata-web-scraping nstdata-build-crawl nstdata-read-docs \
  nstdata-docs-export nstdata-seo-audit nstdata-brand-assets \
  nstdata-regional-page-check nstdata-pricing-changes nstdata-product-scout \
  nstdata-news-coverage nstdata-changelog-digest nstdata-markets-and-filings \
  nstdata-video-transcripts nstdata-find-leads nstdata-business-contacts \
  nstdata-job-postings nstdata-store-locations
```

</details>

**Install from a ZIP** · This method requires neither Node.js nor Git. On GitHub choose **Code → Download ZIP**. Extract it, then copy each entire workflow folder, including scripts and assets, into your project’s `.agents/skills/` (Codex or Cursor) or `.claude/skills/` (Claude Code). Verify the file exists, for example `.agents/skills/nstdata-web-scraping/SKILL.md`.

Open a new chat and try “Use Nstdata to read https://example.com/ as Markdown.” To remove a skill later, use the [command for its installation scope](#update-or-remove).

## Compare product prices

Use Product Scout to check regional listings, compare editions in local currency and download an English HTML report with store evidence. [Installation and example prompt](nstdata-product-scout/README.md) · [Black Friday walkthrough](examples/black-friday/Black-Friday-Price-Watch.md)

## Get started

### 1. Install the skill

Use the [installation instructions](#install-skills) to select `nstdata-web-scraping` for your client and verify it appears in the installed list.

### 2. Connect Nstdata MCP

If Crawl MCP is already configured, keep that configuration. For hosted Crawl, connect to `https://mcp.nstdata.io/crawl` over Streamable HTTP and authorize through OAuth; follow the [Remote setup guide](https://github.com/nstdata-ai/nstdata-mcp-server/blob/main/docs/remote.md). Remote use does not require a local MCP process.

For a local server, add this entry to the Cursor project's `.cursor/mcp.json`, preserving other entries:

```json
{
  "mcpServers": {
    "nstdata": {
      "command": "npx",
      "args": ["--yes", "@nstdata-ai/mcp-server@1.0.5"],
      "env": {
        "NSTDATA_MODULES": "crawl",
        "NSTDATA_API_TOKEN": "YOUR_CRAWL_API_TOKEN"
      }
    }
  }
}
```

For this local MCP server (`1.0.5`), the client needs `npx` and either Node.js 22.18+ in the 22.x series or Node.js 24.x. Keep the real token in protected local client configuration outside version control. For Claude Code, register the same stdio server using its [MCP configuration](https://code.claude.com/docs/en/mcp).

### 3. Use the skill

Start a new chat and ask in plain language. In Codex CLI or its IDE extension, you can also type `$nstdata-web-scraping` or pick the skill from `/skills`. [Codex skill invocation](https://developers.openai.com/codex/skills/)

> Retrieve https://example.com/ as Markdown. Submit once; if only a Markdown reference is returned, read it using the result-reading tool.

The agent follows the registered tool schemas, preserves source URLs and partial results, and continues authorized reads within a bounded workflow without asking again at each checkpoint. Installing the skill does not update the MCP server or its reading limits. Actual requests use your Nstdata account's quota.

## Update or remove

To update a skill, rerun its named install command for the same client and scope. For a manual ZIP install, replace the folder with the newer copy. Keep custom edits separately. [Manual install migration](CONTRIBUTING.md#local-checkout)

**Remove from the current project** · Run from the project root, then verify the skill name is gone from that project’s list.

```sh
npx -y skills remove nstdata-web-scraping --agent cursor --yes
npx -y skills list --agent cursor
```

**Remove a global installation** · Use the global list to verify removal.

```sh
npx -y skills remove nstdata-web-scraping --agent cursor --global --yes
npx -y skills list --agent cursor --global
```

## Client compatibility

Cursor has been verified for standard installation and a single-page scrape/content-reading workflow. Claude Code installation has been verified; its actual agent workflow remains unverified. Other Agent Skills clients need their own MCP configuration and verification.

## Claude Remote plugin

The [Nstdata Crawl plugin](plugins/nstdata-crawl/README.md) bundles the `nstdata-web-scraping` skill with the
hosted OAuth connection for Claude chat, Cowork and Claude Code. It uses the same
instructions as the standalone skill and requires a Nstdata account with available credits.
See [local plugin setup](CONTRIBUTING.md#claude-remote-plugin) for checkout-based testing.
Choose either the plugin or a separately configured Crawl connection to avoid duplicate tools.

[Cursor skills](https://cursor.com/docs/skills) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
