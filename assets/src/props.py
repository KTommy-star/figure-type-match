"""Props for the figure-type-match README illustrations.

Every prop is drawn in scene coordinates (px on the 1200-wide canvas) and
takes its colours from the active token palette, so the same call renders the
light and dark pair.  Values printed on props come from the repository:
examples/layout.json (1200x600, placedWidthPt 240, bodyPt 10, three labels),
the role multipliers in scripts/type.cjs (1 / 0.9 / 1.16 / 1.35) and the CLI
commands from README.md.
"""
from __future__ import annotations

import math

from artlib import Art, n
from motifs import outlined


# ---------------------------------------------------------------------------
# Generic typographic helpers
# ---------------------------------------------------------------------------

def text_w(a: Art, font: str, text: str, size: float, tracking: float = 0.0) -> float:
    return a.fonts[font].width(text, size, tracking)


def label(a: Art, p: dict, x: float, y: float, text: str, font: str = "text", size: float = 22,
          fill: str = "ink", *, anchor: str = "start", tracking: float = 0.0, skew: float = 0.0,
          stroke: str | None = None, sw: float = 0.0, shadow: str | None = None,
          off: tuple[float, float] = (5, 5), opacity: float | None = None) -> float:
    """Outlined text label; returns its advance width."""
    f = a.fonts[font]
    d, w = f.path(text, size, x, y, tracking, anchor, skew)
    if shadow:
        a.path(d, shadow, None, transform=f"translate({n(off[0])} {n(off[1])})", opacity=opacity)
    if stroke and sw > 0:
        a.path(d, stroke, stroke, sw * 2, opacity=opacity)
    a.path(d, fill, None, opacity=opacity)
    return w


def chrome_star(a: Art, p: dict, cx: float, cy: float, r: float, rot: float = 0) -> None:
    """Four-point Y2K chrome star: ink contour, white-hot core, hard shadow."""
    a.sparkle(cx + r * 0.14, cy + r * 0.18, r * 1.02, "violet", None, rot=rot)
    a.sparkle(cx, cy, r, "white", "ink", max(3.0, r * 0.13), rot=rot)
    a.sparkle(cx - r * 0.08, cy - r * 0.1, r * 0.52, "cyan_soft", None, rot=rot, waist=0.3)
    a.sparkle(cx - r * 0.2, cy - r * 0.24, r * 0.2, "white", None, rot=rot, waist=0.3)


def tape(a: Art, p: dict, cx: float, cy: float, w: float = 62, tilt: float = -32,
         fill: str = "cyan") -> None:
    """A strip of washi tape with two little notch stripes."""
    h = 20
    with a.g(f"translate({n(cx)} {n(cy)}) rotate({n(tilt)})"):
        a.rect(-w / 2, -h / 2, w, h, 5, fill, "ink", 3.4, opacity=0.95)
        a.line(-w / 2 + 8, -h / 2 + 5, -w / 2 + 8, h / 2 - 5, "paper", 2.4, opacity=0.8)
        a.line(w / 2 - 8, -h / 2 + 5, w / 2 - 8, h / 2 - 5, "paper", 2.4, opacity=0.8)


def pill(a: Art, p: dict, x: float, y: float, text: str, fill: str = "yellow", text_fill: str = "ink",
         *, font: str = "mono", size: float = 20, h: float = 40, pad: float = 16, tracking: float = 0.02,
         tilt: float = 0, anchor: str = "start", shadow: str | None = "shadow",
         shadow2: str | None = None, sw: float = 3.8) -> float:
    """Rounded tag; (x, y) is the top-left corner (or top-centre/right if anchored).
    Returns the pill width."""
    w = text_w(a, font, text, size, tracking) + pad * 2
    if anchor == "middle":
        x -= w / 2
    elif anchor == "end":
        x -= w
    tr = f"rotate({n(tilt)} {n(x + w / 2)} {n(y + h / 2)})" if tilt else None
    with a.g(tr):
        if shadow2:
            a.rect(x + 10, y + 10, w, h, h / 2, shadow2, None)
        if shadow:
            a.rect(x + 5, y + 5, w, h, h / 2, shadow, None)
        a.rect(x, y, w, h, h / 2, fill, "ink", sw)
        # pill gloss
        a.path(f"M {n(x + h * 0.42)} {n(y + h * 0.26)} L {n(x + w - h * 0.5)} {n(y + h * 0.26)}",
               "none", "white", 3.4, opacity=0.55)
        label(a, p, x + w / 2, y + h / 2 + size * 0.36, text, font, size, text_fill, anchor="middle",
              tracking=tracking)
    return w


def seal_badge(a: Art, p: dict, cx: float, cy: float, r: float, lines: list[str], *,
               fill: str = "pink", text_fill: str = "white", tilt: float = -10,
               shadow: str = "yellow", size: float = 15.5) -> None:
    """Starburst seal sticker with two short stacked lines of text."""
    with a.g(f"translate({n(cx)} {n(cy)}) rotate({n(tilt)})"):
        pts = []
        for i in range(32):
            rad = r if i % 2 == 0 else r * 0.84
            ang = math.pi * i / 16
            pts.append((rad * math.cos(ang), rad * math.sin(ang)))
        d = "M " + " L ".join(f"{n(x)} {n(y)}" for x, y in pts) + " Z"
        a.path(d, shadow, None, transform="translate(5 6)")
        a.path(d, fill, "ink", 4.2)
        a.circle(0, 0, r * 0.66, "none", "ink", 2.4, opacity=0.5)
        lh = size * 1.12
        y0 = -(len(lines) - 1) * lh / 2 + size * 0.36
        for i, t in enumerate(lines):
            label(a, p, 0, y0 + i * lh, t, "mono", size, text_fill, anchor="middle", tracking=0.04)


def cmd_strip(a: Art, p: dict, x: float, y: float, lines: list[str], *, size: float = 18,
              lead: float = 1.5, shadow: str = "cyan", shadow2: str | None = "pink",
              tilt: float = 0) -> tuple[float, float]:
    """White command strip with a hot-pink caret and mono commands."""
    lh = size * lead
    w = max(text_w(a, "mono", t, size) for t in lines) + 66
    h = lh * len(lines) + 20
    tr = f"rotate({n(tilt)} {n(x + w / 2)} {n(y + h / 2)})" if tilt else None
    with a.g(tr):
        if shadow2:
            a.rect(x + 11, y + 11, w, h, 16, shadow2, None, opacity=0.9)
        a.rect(x + 6, y + 6, w, h, 16, shadow, None)
        a.rect(x, y, w, h, 16, "paper", "ink", 4.4)
        # cyan top gloss line
        a.line(x + 22, y + 8, x + w - 22, y + 8, "cyan", 3.2, opacity=0.75)
        # pink caret block
        a.poly([(x + 17, y + 19), (x + 33, y + 19 + lh / 2), (x + 17, y + 19 + lh)], "pink", "ink", 3.2)
        for i, t in enumerate(lines):
            label(a, p, x + 43, y + 10 + lh * (i + 0.72), t, "mono", size, "paper_ink")
    return w, h


# ---------------------------------------------------------------------------
# The floating figure card ("Calibration / Input / Output")
# ---------------------------------------------------------------------------

def figure_card(a: Art, p: dict, cx: float, cy: float, w: float = 280, h: float = 200, *,
                tilt: float = -5, shadow: str = "violet", shadow2: str | None = "pink",
                curve: bool = True, labels: bool = True, highlight: str | None = None,
                tapes: bool = True) -> None:
    x, y = cx - w / 2, cy - h / 2
    with a.g(f"rotate({n(tilt)} {n(cx)} {n(cy)})"):
        # stacked hard shadows (sticker depth) + paper card + inner keyline
        if shadow2:
            a.rect(x + 16, y + 17, w, h, 24, shadow2, None, opacity=0.85)
        a.rect(x + 9, y + 10, w, h, 24, shadow, None)
        a.rect(x, y, w, h, 24, "paper", "ink", 6.0)
        a.rect(x + 10, y + 10, w - 20, h - 20, 16, "none", "paper_line", 2.6)
        # top gloss
        a.line(x + 34, y + 8, x + w - 44, y + 8, "white", 4.0, opacity=0.0)

        # header label — the heading role from examples/layout.json
        if labels:
            label(a, p, cx, y + 48, "Calibration", "display", 24.5, "paper_ink", anchor="middle", tracking=-0.01)

        # plot area
        gx0, gx1 = x + 44, x + w - 44
        gy0, gy1 = y + 66, y + h - 62
        a.line(gx0, gy1, gx1, gy1, "paper_ink", 4.2, cap="round")
        a.line(gx0, gy1, gx0, gy0, "paper_ink", 4.2, cap="round")
        if curve:
            d = (f"M {n(gx0 + 8)} {n(gy1 - 10)} C {n(gx0 + 52)} {n(gy1 - 12)} {n(gx0 + 64)} {n(gy0 + 30)} {n(gx0 + 104)} {n(gy0 + 34)} "
                 f"C {n(gx0 + 140)} {n(gy0 + 38)} {n(gx0 + 146)} {n(gy0 + 8)} {n(gx1 - 4)} {n(gy0 + 12)}")
            a.path(d, "none", "paper_ink", 9.4)
            a.path(d, "none", "pink_deep", 5.6)
            a.path(d, "none", "cyan", 3.0)
            # data point + drop line
            px, py = gx0 + 104, gy0 + 34
            a.line(px, py, px, gy1, "pink", 3.0, dash="4 7")
            a.circle(px, py, 9.5, "paper_ink")
            a.circle(px, py, 6.6, "yellow")
            a.circle(px - 2, py - 2, 2.0, "white", opacity=0.9)
            # tick marks
            for i in range(1, 5):
                tx = gx0 + (gx1 - gx0) * i / 5
                a.line(tx, gy1, tx, gy1 + 7, "paper_ink", 3.0, cap="round")
        if labels:
            # Input / Output — the two body labels from examples/layout.json
            label(a, p, x + 36, y + h - 24, "Input", "text_bold", 25, "paper_ink")
            if highlight == "Output":
                a.rect(x + w - 134, y + h - 50, 114, 34, 10, "yellow", "ink", 3.2,
                       transform=f"rotate(-3 {n(x + w - 77)} {n(y + h - 33)})")
            label(a, p, x + w - 36, y + h - 24, "Output", "text_bold", 25, "paper_ink", anchor="end")
        # corner check sticker
        a.circle(x + w - 22, y + 22, 13, "yellow", "ink", 3.8)
        a.path(f"M {n(x + w - 28)} {n(y + 22)} L {n(x + w - 23)} {n(y + 27)} L {n(x + w - 15)} {n(y + 17)}",
               "none", "ink", 3.6)
        if tapes:
            tape(a, p, x + 10, y + 26, 54, -58, "pink")
            tape(a, p, x + w - 8, y + h - 22, 54, -58, "cyan")


# ---------------------------------------------------------------------------
# Measure: a manuscript page with an embedded raster figure + loupe
# ---------------------------------------------------------------------------

def pdf_page(a: Art, p: dict, cx: float, cy: float, w: float = 238, h: float = 300, *,
             tilt: float = -6, shadow: str = "cyan", shadow2: str | None = "violet") -> None:
    x, y = cx - w / 2, cy - h / 2
    with a.g(f"rotate({n(tilt)} {n(cx)} {n(cy)})"):
        if shadow2:
            a.rect(x + 14, y + 15, w, h, 18, shadow2, None, opacity=0.8)
        a.rect(x + 8, y + 9, w, h, 18, shadow, None)
        a.rect(x, y, w, h, 18, "paper", "ink", 6.0)
        # folded page corner (bottom-right)
        a.poly([(x + w - 30, y + h), (x + w, y + h - 30), (x + w, y + h)], "paper2", "ink", 3.6)
        # header chip + dots
        a.rect(x + 18, y + 16, 86, 28, 14, "yellow", "ink", 3.4)
        label(a, p, x + 61, y + 36, "PAGE 3", "mono", 16.5, "paper_ink", anchor="middle", tracking=0.05)
        for i, colr in enumerate(("pink", "cyan", "violet")):
            a.circle(x + w - 26 - i * 22, y + 30, 8, colr, "ink", 3.2)
        a.line(x + 20, y + 54, x + w - 20, y + 54, "paper_ink", 3.0, opacity=0.25)
        # text lines (double column)
        for col in (0, 1):
            lx = x + 22 + col * (w / 2 - 8)
            for i in range(5):
                ly = y + 72 + i * 14
                lw = (w / 2 - 46) * (1.0 if i < 4 else 0.55)
                a.line(lx, ly, lx + lw, ly, "ink2", 4.8, opacity=0.4)
        # embedded figure frame
        fx0, fy0, fx1, fy1 = x + 24, y + 152, x + w - 24, y + h - 56
        a.rect(fx0, fy0, fx1 - fx0, fy1 - fy0, 10, "paper2", "ink", 4.4)
        # halftone screen inside the frame corner
        clip = a.clip("pdfzoom", f"M {n(fx0 + 8)} {n(fy0)} L {n(fx0 + 62)} {n(fy0)} L {n(fx0 + 8)} {n(fy0 + 46)} Z")
        with a.g(extra=f'clip-path="{clip}"'):
            a.halftone(fx0 + 6, fy0 + 2, 4, 4, 11, 2.2, "violet", opacity=0.28)
        # mini plot inside the frame
        ax0, ay0, ax1, ay1 = fx0 + 18, fy0 + 14, fx1 - 12, fy1 - 12
        a.line(ax0, ay1, ax1, ay1, "paper_ink", 3.4)
        a.line(ax0, ay1, ax0, ay0, "paper_ink", 3.4)
        a.path(f"M {n(ax0 + 6)} {n(ay1 - 6)} C {n(ax0 + 30)} {n(ay1 - 10)} {n(ax0 + 34)} {n(ay0 + 16)} {n((ax0 + ax1) / 2)} {n(ay0 + 20)} "
               f"C {n(ax0 + 76)} {n(ay0 + 24)} {n(ax1 - 18)} {n(ay0 + 6)} {n(ax1 - 4)} {n(ay0 + 8)}",
               "none", "violet", 4.8)
        # selection handles at the four corners
        for hx, hy in ((fx0, fy0), (fx1, fy0), (fx0, fy1), (fx1, fy1)):
            a.rect(hx - 6, hy - 6, 12, 12, 3, "white", "ink", 3.2)


def loupe(a: Art, p: dict, cx: float, cy: float, r: float = 64, *, handle_angle: float = 128,
          handle_len: float = 118) -> None:
    """Big glossy magnifying glass with a striped handle and an "A" specimen."""
    ha = math.radians(handle_angle)
    hx0, hy0 = cx + math.cos(ha) * (r + 4), cy + math.sin(ha) * (r + 4)
    hx1, hy1 = cx + math.cos(ha) * (r + handle_len), cy + math.sin(ha) * (r + handle_len)
    # handle: ink contour, violet body, cyan rings, rose knob
    a.line(hx0, hy0, hx1, hy1, "ink", 32)
    a.line(hx0, hy0, hx1, hy1, "violet", 19)
    for t in (0.3, 0.52, 0.74):
        sx, sy = hx0 + (hx1 - hx0) * t, hy0 + (hy1 - hy0) * t
        px, py = -math.sin(ha) * 10, math.cos(ha) * 10
        a.line(sx - px, sy - py, sx + px, sy + py, "cyan", 4.6)
    a.line(hx0 + (hx1 - hx0) * 0.16 - math.sin(ha) * 5, hy0 + (hy1 - hy0) * 0.16 + math.cos(ha) * 5,
           hx1 - math.cos(ha) * 22 - math.sin(ha) * 5, hy1 - math.sin(ha) * 22 + math.cos(ha) * 5,
           "violet_soft", 3.6, opacity=0.9)
    a.circle(hx1, hy1, 22, "pink", "ink", 5.2)
    a.circle(hx1 - 6, hy1 - 7, 5.5, "white", opacity=0.85)
    # ring body: yellow rim + white inner bezel
    a.circle(cx, cy, r, "yellow", "ink", 6.0)
    a.circle(cx, cy, r - 11, "paper", "ink", 4.4)
    # glass + specimen clipped inside the lens
    r_in = r - 14
    clip = a.clip("lens", f"M {n(cx - r_in)} {n(cy)} a {n(r_in)} {n(r_in)} 0 1 0 {n(2 * r_in)} 0 a {n(r_in)} {n(r_in)} 0 1 0 {n(-2 * r_in)} 0 Z")
    glass = a.linear("lensgrad", [(0, "cyan_soft", 0.95), (0.55, "cyan_soft", 0.5), (1, "violet_soft", 0.85)],
                     x1=cx - r_in, y1=cy - r_in, x2=cx + r_in, y2=cy + r_in)
    with a.g(extra=f'clip-path="{clip}"'):
        a.circle(cx, cy, r_in, glass, None, fill_opacity=0.72)
        # soft screen tone in the lower corner of the glass
        a.halftone(cx - r_in + 6, cy + r_in * 0.34, 5, 4, 10.5, 2.2, "violet", opacity=0.35, taper=0.4)
        label(a, p, cx + 2, cy + r * 0.42, "A", "display", r * 1.42, "paper_ink", anchor="middle", tracking=-0.02)
        # baseline + measure ticks
        a.line(cx - r, cy + r * 0.42 + 6, cx + r, cy + r * 0.42 + 6, "pink", 4.0)
        a.line(cx - r * 0.5, cy + r * 0.42 + 6, cx - r * 0.5, cy + r * 0.42 + 14, "pink", 3.2)
        a.line(cx + r * 0.5, cy + r * 0.42 + 6, cx + r * 0.5, cy + r * 0.42 + 14, "pink", 3.2)
    # glass gloss
    a.path(f"M {n(cx - r * 0.58)} {n(cy - r * 0.1)} A {n(r * 0.6)} {n(r * 0.6)} 0 0 1 {n(cx - r * 0.04)} {n(cy - r * 0.58)}",
           "none", "white", 7.5, opacity=0.92)
    a.path(f"M {n(cx + r * 0.32)} {n(cy + r * 0.44)} A {n(r * 0.56)} {n(r * 0.56)} 0 0 1 {n(cx + r * 0.54)} {n(cy + r * 0.14)}",
           "none", "white", 4.6, opacity=0.75)
    # tiny star glint on the rim
    a.sparkle(cx + r * 0.72, cy - r * 0.68, 14, "white", "ink", 3.0, rot=12)


# ---------------------------------------------------------------------------
# Plan: role bars + multiplier labels + the worked equation
# ---------------------------------------------------------------------------

def type_plan_card(a: Art, p: dict, x: float, y: float, w: float = 252, h: float = 226, *,
                   tilt: float = -2, shadow: str = "violet", shadow2: str | None = "pink",
                   tapes: bool = True) -> None:
    rows = [("compact", "0.9×", 0.9, "cyan"), ("body", "1.0×", 1.0, "violet"),
            ("heading", "1.16×", 1.16, "pink"), ("title", "1.35×", 1.35, "yellow")]
    with a.g(f"rotate({n(tilt)} {n(x + w / 2)} {n(y + h / 2)})"):
        if shadow2:
            a.rect(x + 15, y + 16, w, h, 20, shadow2, None, opacity=0.85)
        a.rect(x + 8, y + 9, w, h, 20, shadow, None)
        a.rect(x, y, w, h, 20, "paper", "ink", 5.6)
        label(a, p, x + 18, y + 33, "role × bodyPt", "mono", 16.5, "paper_ink", tracking=0.02, opacity=0.68)
        a.line(x + 16, y + 43, x + w - 16, y + 43, "paper_ink", 2.6, opacity=0.25)
        bar_x = x + 106
        max_len = 54
        for i, (name, mult_txt, mult, colr) in enumerate(rows):
            ry = y + 68 + i * 39
            label(a, p, x + 16, ry + 7, name, "text_bold", 20, "paper_ink")
            # track
            a.rect(bar_x, ry - 12, max_len * 1.38, 20, 10, "paper2", "paper_ink", 2.4)
            # gradient bar + gloss
            bw = max_len * mult / 1.35 * 1.16
            grad = a.linear(f"bar{i}", [(0, "paper", 0.0), (1, "white", 0.0)], x1=0, y1=0, x2=1, y2=0)
            grad = a.linear(f"bar{i}", [(0, p[colr], 1), (1, p[colr], 1)], x1=bar_x, y1=0, x2=bar_x + bw, y2=0,
                            user=True)
            a.rect(bar_x, ry - 12, bw, 20, 10, colr, "paper_ink", 3.2)
            a.line(bar_x + 10, ry - 6, bar_x + bw - 10, ry - 6, "white", 3.0, opacity=0.75)
            # multiplier
            label(a, p, x + w - 14, ry + 7, mult_txt, "mono", 19.5, "paper_ink", anchor="end")
        if tapes:
            tape(a, p, x + 12, y + 8, 54, -42, "pink")
            tape(a, p, x + w - 30, y + h - 6, 48, 46, "cyan")


def eq_sticker(a: Art, p: dict, x: float, y: float, *, text: str = "10 pt × 1200 / 240 = 50 u",
               size: float = 21, tilt: float = -2.5, shadow: str = "pink",
               shadow2: str | None = "cyan", fill: str = "yellow", hi: str | None = "50 u") -> float:
    """Yellow worked-equation sticker; the result token gets a white knock-out."""
    w = text_w(a, "mono", text, size, 0.01)
    h = size * 2.05
    tr = f"rotate({n(tilt)} {n(x + w / 2 + 22)} {n(y + h / 2)})" if tilt else None
    with a.g(tr):
        if shadow2:
            a.rect(x + 12, y + 12, w + 44, h, 14, shadow2, None, opacity=0.85)
        a.rect(x + 6, y + 7, w + 44, h, 14, shadow, None)
        a.rect(x, y, w + 44, h, 14, fill, "ink", 4.4)
        base_y = y + h / 2 + size * 0.36
        label(a, p, x + 22, base_y, text, "mono", size, "paper_ink", tracking=0.01)
        if hi and hi in text:
            pre = text.split(hi, 1)[0]
            hw = text_w(a, "mono", hi, size, 0.01)
            hx = x + 22 + text_w(a, "mono", pre, size, 0.01)
            a.rect(hx - 8, y + 9, hw + 16, h - 18, 9, "white", "ink", 3.4)
            label(a, p, hx, base_y, hi, "mono", size, "pink_deep", tracking=0.01)
    return w + 44


# ---------------------------------------------------------------------------
# Render: guard checklist card (the four refusal conditions in type.cjs)
# ---------------------------------------------------------------------------

def guard_card(a: Art, p: dict, x: float, y: float, w: float = 250, h: float = 196, *,
               tilt: float = 3, shadow: str = "cyan", shadow2: str | None = "pink",
               tapes: bool = True) -> None:
    rows = ["overlap", "clipped", "missing glyph", "overwrite"]
    with a.g(f"rotate({n(tilt)} {n(x + w / 2)} {n(y + h / 2)})"):
        if shadow2:
            a.rect(x + 15, y + 16, w, h, 20, shadow2, None, opacity=0.85)
        a.rect(x + 8, y + 9, w, h, 20, shadow, None)
        a.rect(x, y, w, h, 20, "paper", "ink", 5.6)
        label(a, p, x + 18, y + 34, "refuses", "mono", 17.5, "paper_ink", tracking=0.04, opacity=0.68)
        # little shield sticker next to the title
        with a.g(f"translate({n(x + w - 34)} {n(y + 28)})"):
            a.path("M 0 -14 L 13 -9 L 13 3 C 13 11 6 16 0 19 C -6 16 -13 11 -13 3 L -13 -9 Z",
                   "pink", "ink", 3.4)
            a.path("M -5 1 L -1 6 L 6 -3", "none", "white", 3.2)
        a.line(x + 16, y + 45, x + w - 16, y + 45, "paper_ink", 2.6, opacity=0.25)
        for i, t in enumerate(rows):
            ry = y + 68 + i * 32
            a.circle(x + 30, ry, 11, "pink", "paper_ink", 3.2)
            a.path(f"M {n(x + 25.5)} {n(ry - 4.5)} L {n(x + 34.5)} {n(ry + 4.5)} M {n(x + 34.5)} {n(ry - 4.5)} L {n(x + 25.5)} {n(ry + 4.5)}",
                   "none", "paper", 3.4)
            label(a, p, x + 50, ry + 7, t, "text_bold", 20, "paper_ink")
        if tapes:
            tape(a, p, x + 18, y + 8, 50, -36, "cyan")
