#!/usr/bin/env python3
"""Build the self-contained figure-type-match project page.

    python3 site/src/build_site.py            # write site/index.html
    python3 site/src/build_site.py --check    # verify site/index.html matches a rebuild

Inputs
    site/src/style.css   page CSS (light / dark tokens, sticker components)
    site/src/body.html   page markup with {{ART:name}} placeholders
    site/src/app.js      theme toggle, motion pause, copy buttons, calculator
    assets/editorial/*   inline SVG pairs (light + dark) for hero / measure / plan / render
    assets/logo/*        raster PNG pair for the Tomphie mark, favicon data URI

Everything is inlined: the built page makes no external requests except links.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent
ROOT = SITE.parent

SITE_URL = "https://ktommy-star.github.io/figure-type-match/"
OG_IMAGE = SITE_URL + "og-cover.png"
TITLE = "figure-type-match — 图内标签按正文实际字号重排 · Agent Skill + 本地 CLI"
DESCRIPTION = ("Match figure labels to the surrounding text at publication size. "
               "可移植的 Agent Skill 与本地 CLI，macOS / Windows / Linux 通用：probe 从任意页面尺寸的 PDF 读出正文主字号，"
               "measure 量出放置宽度，fit / plan 按角色倍率换算画布字号，render 把矢量标签画到无字底图上。无需 API key 或上传文件。")

# placeholder -> (light svg, dark svg) relative to repo root
ART = {
    "hero": ("assets/editorial/hero.svg", "assets/editorial/hero-dark.svg"),
    "measure": ("assets/editorial/measure.svg", "assets/editorial/measure-dark.svg"),
    "plan": ("assets/editorial/plan.svg", "assets/editorial/plan-dark.svg"),
    "render": ("assets/editorial/render.svg", "assets/editorial/render-dark.svg"),
    "logo": ("assets/logo/tomphie-logo.png", "assets/logo/tomphie-logo-dark.png"),
}


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def strip_xml_decl(svg: str) -> str:
    return re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", svg).strip()


def art_block(name: str) -> str:
    light, dark = ART[name]
    if light.endswith(".png"):
        l_b64 = base64.b64encode((ROOT / light).read_bytes()).decode("ascii")
        d_b64 = base64.b64encode((ROOT / dark).read_bytes()).decode("ascii")
        img = '<img src="data:image/png;base64,{}" alt="Tomphie" style="display:block;width:100%;height:auto">'
        return (f'<span class="art only-light">{img.format(l_b64)}</span>'
                f'<span class="art only-dark">{img.format(d_b64)}</span>')
    l_svg = strip_xml_decl(read(ROOT / light))
    d_svg = strip_xml_decl(read(ROOT / dark))
    return (f'<span class="art only-light">{l_svg}</span>'
            f'<span class="art only-dark">{d_svg}</span>')


def build() -> str:
    body = read(HERE / "body.html")
    css = read(HERE / "style.css")
    js = read(HERE / "app.js")

    def repl(m: re.Match) -> str:
        name = m.group(1)
        if name not in ART:
            raise SystemExit(f"unknown art placeholder: {name}")
        return art_block(name)

    body = re.sub(r"\{\{ART:([a-z]+)\}\}", repl, body)
    if "{{ART:" in body:
        raise SystemExit("unresolved art placeholder")

    favicon = base64.b64encode((ROOT / "assets/logo/tomphie-icon-512.png").read_bytes()).decode("ascii")
    head = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESCRIPTION}">
<link rel="canonical" href="{SITE_URL}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0d1117" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/png" href="data:image/png;base64,{favicon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="figure-type-match">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta property="og:locale" content="zh_CN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESCRIPTION}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="citation_title" content="figure-type-match: match figure labels to manuscript text at publication size">
<meta name="citation_author" content="KTommy-star">
<meta name="citation_publication_date" content="2026/12/20">
<meta name="citation_abstract_html_url" content="{SITE_URL}">
<meta name="citation_keywords" content="agent skill; figure typography; manuscript figures; typesetting; PDF; Node.js">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"figure-type-match","applicationCategory":"DeveloperApplication","operatingSystem":"macOS, Linux, Windows","softwareVersion":"1.1.0","license":"https://opensource.org/licenses/MIT","codeRepository":"https://github.com/KTommy-star/figure-type-match","url":"{SITE_URL}","description":"{DESCRIPTION}","author":{{"@type":"Person","name":"KTommy-star","url":"https://github.com/KTommy-star"}}}}
</script>
<script>(function(){{try{{var t=localStorage.getItem('ftm-theme');if(t==='light'||t==='dark')document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}}})();</script>
<style>
{css}
</style>
</head>
<body>
{body}
<script>
{js}
</script>
</body>
</html>
"""
    return head


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="verify site/index.html matches a rebuild")
    args = ap.parse_args()
    out = build()
    target = SITE / "index.html"
    size_kb = len(out.encode("utf-8")) / 1024
    digest = hashlib.md5(out.encode("utf-8")).hexdigest()[:10]
    if args.check:
        if not target.exists() or target.read_text(encoding="utf-8") != out:
            print("DRIFT  site/index.html")
            return 1
        print(f"site/index.html  {size_kb:.1f} KB  md5 {digest}  SITE CHECK OK")
        return 0
    target.write_text(out, encoding="utf-8")
    print(f"site/index.html  {size_kb:.1f} KB  md5 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
