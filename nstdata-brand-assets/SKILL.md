---
name: nstdata-brand-assets
description: Collect an existing company's logo, brand colors and typography from its official website using Nstdata MCP. Use when the user needs a sourced brand asset list, a downloadable logo, or wants a pitch deck or proposal to match a company's site. Deliver original assets, color values with observed roles, and font declarations with sources.
license: MIT
---

# Collect a company's website brand assets

Give the user materials they can reuse: a verified logo, a small role-labelled palette and the font families and weights for headings and body text. Include clickable first-party sources. A single homepage can support a website style observation; published brand standards require a source that explicitly identifies them as such.

## Retrieve evidence through Nstdata MCP

1. Start with the known official domain or a company URL supplied by the user. If the identity is ambiguous, ask for the domain. Read the homepage with Nstdata Crawl MCP, requesting HTML with `onlyMainContent: false` to retain the head, navigation and footer. For async results, resume the submitted ID; read returned refs in the matching format using the actual continuation offsets. Follow a linked official brand or press page when relevant.
2. Identify the displayed header or footer logo from the home link, image alt text, SVG title, CSS background or inline SVG. Resolve relative URLs against the document/base URL. Compare with favicon, social preview and customer logos so the exported asset matches the correct company and variant. Follow a source site's documented CDN when it hosts the actual asset. For inline-only artwork preserve its viewBox, gradients and referenced definitions, and cite the page and selector.
3. For a requested asset file, use the returned Crawl raw bytes or a configured Nstdata Proxy MCP `nstdata_proxy_fetch` with `format: "base64"` for the public asset URL. Decode binary chunks individually before joining them. Verify the actual HTTP status, media signature or SVG root and viewBox, and open the image to check the variant before handing it over. An HTML wrapper containing an image is page evidence; label a URL-only result as linked when the bytes could not be retrieved. Use only Nstdata MCP for live collection; offline parsing and rendering operate on saved responses.
4. Inspect the visible page elements and their linked stylesheets. For the primary site accent, check repeated branded uses such as the hero highlight and primary button. Resolve variables and opacity; preserve distinct gradient stops. A frequent neutral, an unused CSS token, or a logo paint alone cannot establish the site's primary action color.
5. For typography, record the applicable font-family stack and weights on the hero, body copy and a representative control. An unused font-face or preload is insufficient. When CSS inheritance, theme or responsive styling is unclear, use supported Crawl render actions to read `getComputedStyle` for selectors grounded in the retrieved HTML. Return only those readings from the temporary render. Computed font-family gives the intended stack; the physical typeface selected by the device can vary. If there is no supported way to confirm a field, label its evidence level or leave it unverified.

## Deliver the asset list

Use the reader's language. For each item give the asset or value, its observed role, and its source. Include the observation time and inspected page or theme. Distinguish official style-guide values, homepage observations and any inferred roles. Give the native logo link and verified local file when available. Preserve its aspect ratio and original artwork.

For a shareable offline visual card, use the bundled [card renderer](scripts/render_card.py). Pass a UTF-8 JSON manifest and a verified logo file:

```sh
python3 <skill-dir>/scripts/render_card.py manifest.json verified-logo.svg brand-card.html
```

The manifest takes `company`, `website`, `observed_at`, optional `language` (en or zh), and:
- `logo`: `url` (asset URL, or page for inline art) and `note` (observed placement and variant).
- `colors`: one object per confirmed color with `hex`, `role`, `evidence` and `source`.
- `typography`: one object per distinct family/stack with `family`, `usage` (roles and weights) and `source`.

The renderer embeds the supplied artwork as an image and draws the supplied color swatches. It displays the font declaration as text. Deliver incomplete results directly with source links when a verified logo is unavailable. Open the finished card and check its logo, swatches and source links against the evidence.
