"""Scenes for the figure-type-match README (transparent, dual-theme).

Four pairs are generated from one geometry:  hero  +  three step spots
(measure / plan / render).  Every printed value comes from the repository:
examples/layout.json (1200x600 canvas, placedWidthPt 240, bodyPt 10), the
role multipliers in scripts/type.cjs (1 / 0.9 / 1.16 / 1.35), the worked
example in README.md (10 pt → 50 units; 2400 px export → 100 px label) and
the refusal conditions in scripts/type.cjs.
"""
from __future__ import annotations

from artlib import Art, n
import motifs
from props import (label, pill, cmd_strip, figure_card, pdf_page, loupe, type_plan_card,
                   eq_sticker, guard_card, chrome_star, seal_badge, text_w)

FONTS: dict = {}


def _art(p: dict, name: str, h: int, aria: str) -> Art:
    a = Art(1200, h, p, aria, prefix=f"{name}-{p['name']}")
    a.fonts = FONTS
    a.font_mono = FONTS["mono"]
    return a


# ---------------------------------------------------------------------------
# Shared pieces
# ---------------------------------------------------------------------------

def wordmark(a: Art, p: dict) -> None:
    # kicker pill
    pill(a, p, 56, 26, "AGENT SKILL × LOCAL CLI", "yellow", "plum", font="mono", size=19, h=40,
         pad=18, tracking=0.04, shadow="violet", shadow2="pink")

    # line 1: "figure-type" — solid ink with a violet hard shadow
    d1, _ = a.fonts["display"].path("figure-type", 92, 46, 180, -0.02)
    a.path(d1, "violet", None, transform="translate(7 8)")
    a.path(d1, "ink", None)

    # line 2: "match" — sticker outline, rose shadow, theme-dependent fill
    d2, _ = a.fonts["display"].path("match", 168, 44, 348, -0.01)
    a.path(d2, "pink", None, transform="translate(9 9)")
    a.path(d2, "ink", "ink", 14)
    a.path(d2, p["mark"], None)

    # tagline — exact sentence from README.md, two lines
    label(a, p, 54, 396, "Match figure labels to the surrounding text", "text", 25.5, "ink2")
    label(a, p, 54, 427, "at publication size.", "text", 25.5, "ink2")


def step_title(a: Art, p: dict, num: str, verb: str, desc: tuple[str, str],
               cmd: list[str], cmd_shadow: str, accent: str, cmd_y: float = 242,
               cmd_size: float = 17.5) -> None:
    # number sticker: 01 / 02 / 03
    d, wnum = a.fonts["display"].path(num, 78, 48, 122, -0.02)
    a.path(d, "pink", None, transform="translate(7 8)")
    a.path(d, "ink", "ink", 13)
    a.path(d, "yellow", None)
    # verb + slanted accent swash under it
    vx = 48 + wnum + 28
    vw = text_w(a, "display", verb, 58, -0.01)
    a.path(f"M {n(vx + 4)} 131 L {n(vx + vw - 4)} 127", "none", accent, 9.0, opacity=0.95)
    label(a, p, vx, 114, verb, "display", 58, "ink", tracking=-0.01)
    # short descriptor (two lines)
    label(a, p, 54, 178, desc[0], "text", 23.5, "ink2")
    label(a, p, 54, 209, desc[1], "text", 23.5, "ink2")
    # command strip
    cmd_strip(a, p, 54, cmd_y, cmd, size=cmd_size, shadow=cmd_shadow)


def dots(a: Art, p: dict, x: float, y: float, cols: int, rows: int, *, fill: str = "violet",
         step: float = 12.5, r: float = 2.5, opacity: float = 0.42) -> None:
    a.halftone(x, y, cols, rows, step, r, fill, opacity=opacity, taper=0.55)


def sparks(a: Art, p: dict, pts: list[tuple[float, float, float, str]]) -> None:
    for x, y, r, col in pts:
        a.sparkle(x, y, r, col, "ink", max(2.6, r * 0.17))


# ---------------------------------------------------------------------------
# 1 · Hero (1200 x 440)
# ---------------------------------------------------------------------------

def hero(p: dict) -> str:
    a = _art(p, "hero", 440,
             "figure-type-match — match figure labels to manuscript text at print size: a floating figure card labelled Calibration, Input and Output, a waving violet label-blob mascot with an Aa tag, a smiling pen, a star buddy, a ruler buddy and a NO API KEY seal")

    # --- right side manga energy (behind) ---
    a.burst(822, 168, 150, 306, rays=22, fill="violet", opacity=0.13, rot=-6)
    a.burst(822, 168, 128, 238, rays=14, fill="pink", opacity=0.14, rot=8)
    for r, col, a0, a1 in ((196, "pink", -80, -22), (224, "cyan", -72, -14), (252, "violet_soft", -64, -6)):
        a.speed_arc(846, 246, r, a0, a1, col, 4.2, opacity=0.5)
    dots(a, p, 1126, 28, 5, 4, fill="violet", opacity=0.44)
    dots(a, p, 950, 374, 5, 3, fill="pink", opacity=0.5)

    # --- the float figure card ---
    figure_card(a, p, 824, 162, 284, 202, tilt=-5, shadow="violet", shadow2="pink")

    # --- mascot + friends ---
    motifs.buddy(a, p, 1064, 256, s=0.95, tilt=4, arms="wave", expr="open")
    motifs.pen_buddy(a, p, 1098, 374, s=0.95, angle=-26)
    motifs.star_buddy(a, p, 926, 68, r=28, rot=-10)
    motifs.ruler_buddy(a, p, 764, 330, w=176, tilt=-9)
    chrome_star(a, p, 628, 82, 20)
    sparks(a, p, [(1172, 190, 14, "yellow"), (700, 46, 10, "cyan"), (906, 322, 13, "pink"),
                  (1150, 336, 10, "white"), (676, 356, 11, "cyan")])
    seal_badge(a, p, 1134, 66, 46, ["NO API", "KEY"], fill="pink_deep", text_fill="white",
               tilt=10, shadow="yellow", size=15)

    # --- left wordmark ---
    wordmark(a, p)
    return a.render()


# ---------------------------------------------------------------------------
# 2 · Measure (1200 x 350)
# ---------------------------------------------------------------------------

def measure(p: dict) -> str:
    a = _art(p, "measure", 350,
             "Step 01 measure: a tilted manuscript page on page 3 holds an embedded figure, a big glossy magnifying glass reads its placed width of 240 pt, and the violet label-blob mascot points at the page")
    step_title(a, p, "01", "measure",
               ("Placed width and height of each embedded", "image, estimated from pdfimages PPI."),
               ["node scripts/type.cjs measure", "  manuscript.pdf 3"], "cyan", "cyan")

    # manga zoom burst behind the loupe
    a.burst(874, 130, 84, 244, rays=20, fill="pink", opacity=0.15, rot=4)
    dots(a, p, 1100, 300, 4, 3, fill="violet", opacity=0.42)

    # page card + loupe
    pdf_page(a, p, 690, 170, 236, 296, tilt=-6, shadow="cyan", shadow2="violet")
    loupe(a, p, 876, 124, 64, handle_angle=54, handle_len=104)

    # placed-width pill + caption + pointer
    pill(a, p, 846, 274, "240 pt", "yellow", "plum", size=22, h=42, pad=18, shadow="pink",
         shadow2="violet", tilt=-3)
    label(a, p, 852, 340, "placed width", "text_bold", 18.5, "ink2")
    a.path("M 838 288 C 822 282 810 274 800 262", "none", "ink", 4.0)
    a.poly([(798, 254), (811, 266), (794, 266)], "ink", "ink", 2.0)

    # mascot + friends
    motifs.buddy(a, p, 1056, 214, s=0.86, tilt=4, arms="point_left", expr="open")
    a.streaks(1004, 236, 26, 3, 9, 22, "pink", opacity=0.6, sw=4, taper=0.4)
    motifs.star_buddy(a, p, 1150, 84, r=24, rot=-8)
    chrome_star(a, p, 606, 38, 16)
    sparks(a, p, [(952, 54, 11, "cyan"), (1140, 190, 12, "pink"), (606, 312, 12, "yellow")])
    return a.render()


# ---------------------------------------------------------------------------
# 3 · Plan (1200 x 350)
# ---------------------------------------------------------------------------

def plan(p: dict) -> str:
    a = _art(p, "plan", 350,
             "Step 02 plan: a type-plan card lists role multipliers compact 0.9x, body 1.0x, heading 1.16x and title 1.35x, a yellow sticker reads 10 pt x 1200 / 240 = 50 u with 50 u highlighted, and the violet label-blob mascot points at the card")
    step_title(a, p, "02", "plan",
               ("Target size for every label, in canvas", "units, from body size and role."),
               ["node scripts/type.cjs plan", "  examples/layout.json"], "pink", "pink")

    a.burst(724, 148, 90, 276, rays=20, fill="cyan", opacity=0.15, rot=-4)
    a.burst(724, 148, 80, 216, rays=12, fill="violet", opacity=0.12, rot=10)
    dots(a, p, 1090, 178, 4, 3, fill="violet", opacity=0.42)

    type_plan_card(a, p, 594, 34, 266, 226, tilt=-2.5, shadow="violet", shadow2="pink")
    eq_sticker(a, p, 594, 274, size=20.5, tilt=-2, shadow="pink", shadow2="cyan")

    motifs.buddy(a, p, 1020, 158, s=0.95, tilt=-4, arms="point_left", expr="open")
    a.streaks(936, 150, 28, 3, 10, 172, "pink", opacity=0.62, sw=4, taper=0.4)
    motifs.star_buddy(a, p, 992, 306, r=24, rot=9)
    motifs.star_buddy(a, p, 1136, 74, r=21, rot=-10, fill="cyan", shadow="pink")
    chrome_star(a, p, 1126, 300, 20)
    sparks(a, p, [(572, 22, 12, "yellow"), (952, 46, 11, "pink"), (1104, 252, 10, "cyan")])
    return a.render()


# ---------------------------------------------------------------------------
# 4 · Render (1200 x 350)
# ---------------------------------------------------------------------------

def render(p: dict) -> str:
    a = _art(p, "render", 350,
             "Step 03 render: the smiling pen draws a highlighted Output label onto the clean figure card; a checklist card lists what the renderer refuses — overlap, clipped, missing glyph and overwrite — while tablets read clean.png to labeled.png and the violet label-blob mascot waves")
    step_title(a, p, "03", "render",
               ("Vector labels drawn onto a clean PNG;", "unsafe layouts are refused, not written."),
               ["node scripts/type.cjs render", "  examples/layout.json clean.png", "  labeled.png"],
               "violet", "violet", cmd_y=238, cmd_size=17)

    a.burst(700, 150, 88, 266, rays=20, fill="violet", opacity=0.14, rot=2)
    a.burst(700, 150, 78, 208, rays=12, fill="pink", opacity=0.12, rot=12)
    dots(a, p, 1150, 250, 3, 3, fill="violet", opacity=0.42)

    figure_card(a, p, 702, 148, 262, 196, tilt=-4, shadow="violet", shadow2="pink", highlight="Output")
    motifs.pen_buddy(a, p, 872, 244, s=0.9, angle=195)
    # pen sparkle: little action ticks where the nib touches the paper
    a.streaks(766, 206, 15, 3, 7, 205, "pink", opacity=0.8, sw=3.6, taper=0.3)
    a.sparkle(776, 222, 13, "yellow", "ink", 3.0, rot=14)

    guard_card(a, p, 918, 40, 228, 192, tilt=4, shadow="cyan", shadow2="pink")

    # flow pills: clean.png -> labeled.png
    w1 = pill(a, p, 578, 304, "clean.png", "paper", "paper_ink", size=18.5, h=40, pad=16,
              shadow="violet", shadow2="cyan", tilt=-2)
    ax = 578 + w1 + 10
    a.path(f"M {n(ax)} 324 L {n(ax + 32)} 324", "none", "ink", 4.6)
    a.poly([(ax + 42, 324), (ax + 26, 315), (ax + 26, 333)], "ink", "ink", 2.0)
    pill(a, p, ax + 52, 304, "labeled.png", "pink_deep", "white", size=18.5, h=40, pad=16,
         shadow="cyan", shadow2="violet", tilt=2)

    motifs.buddy(a, p, 1084, 294, s=0.62, tilt=3, arms="wave", expr="smile")
    motifs.star_buddy(a, p, 886, 70, r=22, rot=-8)
    chrome_star(a, p, 588, 66, 18)
    sparks(a, p, [(862, 180, 11, "yellow"), (1160, 104, 12, "pink"), (632, 26, 10, "cyan")])
    return a.render()
