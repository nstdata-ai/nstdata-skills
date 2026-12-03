# Nstdata Skills

[中文](README_zh.md)

Use Nstdata Crawl MCP to read websites, track competitor pricing, compare financial filings or audit a site’s SEO. Install any of the 17 workflows below in an agent that supports skills.

## Already connected to hosted MCP? Install the skills

If your agent can already fetch pages through `https://mcp.nstdata.io/crawl`, you can install skills using that connection and its existing authorization. Each skill teaches the agent how to use the Crawl tools for a particular task.

With Node.js 24 and Git installed, run this command to **choose workflows** for your Codex user account. If you already have MCP connected, skip `nstdata-mcp-onboarding` in the picker.

```sh
npx skills add nstdata-ai/nstdata-skills --agent codex --global
```

For Cursor, replace `--agent codex` with `--agent cursor`. For Claude Code, use `--agent claude-code`. To install for a single project, run the command there and omit `--global`.

**To install a single skill**, select it by name. For example, to add SEO auditing, run

```sh
npx skills add nstdata-ai/nstdata-skills --agent codex --global --skill nstdata-seo-audit --yes
```

<details>
<summary>Install all 17 workflows in one command</summary>

```sh
npx skills add nstdata-ai/nstdata-skills --agent codex --global --yes \
  --skill nstdata-web-scraping nstdata-build-crawl nstdata-read-docs \
  nstdata-docs-export nstdata-seo-audit nstdata-brand-assets \
  nstdata-regional-page-check nstdata-pricing-changes nstdata-product-scout \
  nstdata-news-coverage nstdata-changelog-digest nstdata-markets-and-filings \
  nstdata-video-transcripts nstdata-find-leads nstdata-business-contacts \
  nstdata-job-postings nstdata-store-locations
```

</details>

For a file-only install, choose **Code → Download ZIP** on GitHub. Extract the archive and copy each entire workflow folder (including `SKILL.md` and any scripts or assets) into your project. Use `.agents/skills/` for Codex or Cursor and `.claude/skills/` for Claude Code.

Open a new chat and try “Use Nstdata to check the title, meta description and H1 on https://example.com/ and show the evidence.” Run the picker again when you want to add newly published workflows.

## Workflow catalog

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

## Compare product prices

Use Product Scout to check regional listings, compare editions in local currency and download an English HTML report with store evidence. [Installation and example prompt](nstdata-product-scout/README.md) · [Black Friday walkthrough](examples/black-friday/Black-Friday-Price-Watch.md)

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

## Capabilities

| Workflow | Behavior |
|---|---|
| Single page | Submit once and retrieve the requested content, including Markdown. |
| Async task | Resume an existing task by ID without submitting it again. |
| Bounded site crawl | Collect pages within the authorized scope and follow real pagination cursors. |
| Referenced content | Read returned references in chunks and report partial or truncated content. |

The skill supplies instructions. It uses your configured Nstdata MCP server and existing authorization; it does not install a server or provide API credentials.

## Get started

The installer below requires Node.js 24 and Git. Using the skill requires an Agent Skills client and an authorized Nstdata Crawl MCP connection.

### 1. Install the skill

Run from the project where you want to use it:

```sh
npx skills add nstdata-ai/nstdata-skills --skill nstdata-web-scraping --agent cursor --yes
```

For Claude Code, replace `--agent cursor` with `--agent claude-code`. The standard [skills CLI](https://github.com/vercel-labs/skills) installs the selected skill in the current project: Cursor discovers `.agents/skills/`; Claude Code uses `.claude/skills/`.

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

The client must be able to find Node.js 24 and `npx`. Keep the real token in protected local client configuration outside version control. For Claude Code, register the same stdio server using its [MCP configuration](https://code.claude.com/docs/en/mcp).

### 3. Use the skill

Start a new client conversation and select `/nstdata-web-scraping`. For example:

> Retrieve https://example.com/ as Markdown. Submit once; if only a Markdown reference is returned, read it using the result-reading tool.

The agent follows the registered tool schemas, preserves source URLs and partial results, and continues authorized reads within a bounded workflow without asking again at each checkpoint. Installing the skill does not update the MCP server or its reading limits. Actual requests use your Nstdata account's quota.

## Update or remove

Rerun the install command to update the skill. Keep local customizations outside its directory. For a previous manual installation, see [migration](CONTRIBUTING.md#local-checkout).

Remove this skill's installations from the current project:

```sh
npx skills remove nstdata-web-scraping --yes
```

Other skills and MCP configuration are preserved.

## Client compatibility

Cursor has been verified for standard installation and a single-page scrape/content-reading workflow. Claude Code installation has been verified; its actual agent workflow remains unverified. Other Agent Skills clients need their own MCP configuration and verification.

## Claude Remote plugin

The [Nstdata Crawl plugin](plugins/nstdata-crawl/README.md) bundles the `nstdata-web-scraping` skill with the
hosted OAuth connection for Claude chat, Cowork and Claude Code. It uses the same
instructions as the standalone skill and requires a Nstdata account with available credits.
See [local plugin setup](CONTRIBUTING.md#claude-remote-plugin) for checkout-based testing.
Choose either the plugin or a separately configured Crawl connection to avoid duplicate tools.

[Cursor skills](https://cursor.com/docs/skills) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
