---
name: nstdata-read-docs
description: Answer setup, configuration and API compatibility questions from version-matched official developer documentation using Nstdata Crawl MCP. Use for requests like configuring a parameter in a specific version, a minimal code example for a specific SDK, or what to change when upgrading. Return the version, the setting and the official section that supports it.
license: MIT
---

# Answer from versioned developer documentation

Identify the product, language or SDK, API symbol and the behavior the user wants. Use the version supplied by the user or established by the project's lockfile or runtime. A dependency range may cover several releases. If the answer changes across that range, give the applicable variants or ask for the installed version.

## Read the matching reference

1. Use only the connected Nstdata Crawl MCP for live documentation. Start at the supplied official URL, a known official documentation site or its version selector. Follow the publisher's archive, API reference or release-note links to the requested release. Confirm the version from the returned page title, version banner or release label, especially if an old link redirects to “stable”. If the archived page cannot be verified, qualify the answer.
2. Use `nstdata_crawl_scrape` for the relevant pages. Request Markdown for the signature, parameter prose and example. For a long page, locate the API section, then inspect its heading, signature, parameter description and any “added”, “changed” or “deprecated” notes up to the next symbol. If Markdown flattens signatures or loses meaningful table columns, read the relevant HTML through Crawl MCP. With an async scrape, resume the returned ID via `nstdata_crawl_scrape_result`. With a deferred result, use `nstdata_crawl_read_result` in the matching format and follow its actual `nextOffset` until the needed section is complete.
3. For a version boundary, check both releases. Record the full parameter spelling, default, accepted value and invocation style relevant to the question. A newer version's example can fail on an older signature. Cite the archived method section or an explicit change note for each claim. Keep an observed fragment identifier on the citation when available.

## Show the configuration

Lead with the version and the exact option or configuration key. Give a minimal runnable example with the required imports and state its expected effect. If the older release needs a workaround, show that separately and explain its scope. Keep the publisher's documented behavior distinct from the example written for the user.

When testing is requested, run the example in a matching local runtime with small, controlled inputs. Record the actual runtime version, inputs and observed output, and check a contrasting input or setting when it demonstrates the difference. If a matching runtime is unavailable, label the example as documentation-verified only. A code example appearing in a fetched page does not establish that it ran locally.
