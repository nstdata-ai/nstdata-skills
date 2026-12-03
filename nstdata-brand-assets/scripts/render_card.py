"""Build an offline visual brand card from verified evidence; no network access."""
import argparse
import base64
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from xml.etree import ElementTree


def link(url, label):
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname or parts.username is not None:
        raise ValueError("Expected an HTTP(S) source URL without credentials")
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def image_type(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if data.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return "image/webp"
    try:
        root = ElementTree.fromstring(data)
    except ElementTree.ParseError as exc:
        raise ValueError("Expected a verified SVG, PNG, JPEG or WebP logo") from exc
    if root.tag not in ("svg", "{http://www.w3.org/2000/svg}svg"):
        raise ValueError("Expected an SVG image")
    return "image/svg+xml"


STYLE = """
*{box-sizing:border-box}body{margin:0;background:#f5f6f7;color:#202428;
font:16px/1.55 system-ui,sans-serif}main{max-width:980px;margin:auto;padding:36px 24px 48px}
header{display:flex;align-items:baseline;justify-content:space-between;flex-wrap:wrap;gap:6px 20px}
h1{font-size:clamp(24px,4vw,38px);margin:0;letter-spacing:-.04em}
h2{font-size:20px;margin:25px 0 10px}a{color:#274778;text-underline-offset:3px}
p{margin:7px 0}small{color:#53606b}.logo,article,.fonts{background:white;border:1px solid #dce1e5;
border-radius:10px;padding:16px 20px}.logo{margin-top:16px}.logo img{display:block;
width:auto;height:auto;max-width:min(100%,320px);max-height:100px;margin:10px 0 18px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px}
article{padding:0 0 12px;overflow:hidden}article p,article small{display:block;margin:6px 13px}
.swatch{height:40px;border-bottom:1px solid #0001}code{font:14px/1.5 ui-monospace,monospace;
overflow-wrap:anywhere}.fonts+.fonts{margin-top:8px}@media print{body{background:white}
main{padding:0}article,.logo,.fonts{break-inside:avoid}.swatch{print-color-adjust:exact}}
"""


def render(manifest, logo):
    zh = manifest.get("language") == "zh"
    labels = (("品牌素材清单", "官网", "原始 Logo", "色板", "字体声明", "来源") if zh else
              ("Brand assets", "Website", "Original logo", "Palette", "Typography", "Source"))
    title, website, original, palette, typography, source = labels
    company = escape(manifest["company"])
    encoded = base64.b64encode(logo).decode("ascii")
    colors = []
    for color in manifest["colors"]:
        hex_value = color["hex"].upper()
        if not re.fullmatch(r"#[0-9A-F]{6}(?:[0-9A-F]{2})?", hex_value):
            raise ValueError("Expected a six- or eight-digit hex color")
        colors.append(f'<article><div class="swatch" style="background:{hex_value}"></div>'
                      f'<p><b>{escape(color["role"])}</b></p><p><code>{hex_value}</code></p>'
                      f'<small>{escape(color["evidence"])}</small>'
                      f'<small>{link(color["source"], source)}</small></article>')
    fonts = []
    for font in manifest["typography"]:
        fonts.append(f'<div class="fonts"><code>{escape(font["family"])}</code>'
                     f'<p>{escape(font["usage"])}</p>{link(font["source"], source)}</div>')
    return f"""<!doctype html><html lang="{'zh-CN' if zh else 'en'}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'">
<title>{company} · {title}</title><style>{STYLE}</style></head><body><main>
<header><h1>{company} · {title}</h1>{link(manifest['website'], website)}</header>
<small>{escape(manifest['observed_at'])}</small><section class="logo">
<img src="data:{image_type(logo)};base64,{encoded}" alt="{company} logo">
<p>{escape(manifest['logo']['note'])}</p>{link(manifest['logo']['url'], original)}</section>
<h2>{palette}</h2><section class="grid">{''.join(colors)}</section>
<h2>{typography}</h2>{''.join(fonts)}</main></body></html>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("manifest", "logo", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    html = render(json.loads(args.manifest.read_text(encoding="utf-8")), args.logo.read_bytes())
    with args.output.open("x", encoding="utf-8") as out:
        out.write(html)
