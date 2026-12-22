"""Cute object mascots for figure-type-match — "Matchy" and friends.

No human characters: the README cast is a soft mochi-like label blob
("Matchy", wearing an "Aa" tag), a smiling pen, a star buddy and a ruler
buddy.  Shapes are simple kawaii geometry with a thick ink contour, one cel
shade, a white glint and dark plum faces (`paper_ink`), so the same drawing
works on GitHub's white and dark README backgrounds.

All geometry is drawn in a local coordinate system with the origin at the
body centre; scenes place each mascot with translate + rotate + scale.
"""
from __future__ import annotations

from artlib import Art, n

# ---------------------------------------------------------------------------
# Outline helper: hard shadow -> thick outer stroke -> crisp fill
# ---------------------------------------------------------------------------

def outlined(a: Art, d: str, fill: str = "white", stroke: str = "ink", sw: float = 5.5,
             shadow: str | None = None, off: tuple[float, float] = (7, 7),
             fill_opacity: float | None = None) -> None:
    if shadow:
        a.path(d, shadow, None, transform=f"translate({n(off[0])} {n(off[1])})")
    if sw > 0:
        a.path(d, stroke, stroke, sw * 2)
    a.path(d, fill, None, fill_opacity=fill_opacity)


# ---------------------------------------------------------------------------
# Kawaii face bits (always dark plum on white glints, in both themes)
# ---------------------------------------------------------------------------

def kawaii_eye(a: Art, p: dict, x: float, y: float, rx: float = 8.2, ry: float = 11.0,
               *, closed: bool = False, sparkle: bool = True) -> None:
    if closed:
        a.path(f"M {n(x - rx)} {n(y + 2)} Q {n(x)} {n(y + ry)} {n(x + rx)} {n(y + 2)}",
               "none", "paper_ink", 4.6)
        return
    a.ellipse(x, y, rx, ry, "paper_ink")
    if sparkle:
        a.circle(x - rx * 0.32, y - ry * 0.4, rx * 0.42, "white")
        a.circle(x + rx * 0.36, y + ry * 0.42, rx * 0.2, "white")


def kawaii_blush(a: Art, p: dict, x: float, y: float, rx: float = 11, ry: float = 5.6,
                 opacity: float = 0.55) -> None:
    a.ellipse(x, y, rx, ry, "pink", None, opacity=opacity)


def kawaii_face(a: Art, p: dict, *, expr: str = "smile", eye_y: float = 0, gap: float = 22,
                eye_rx: float = 8.2, eye_ry: float = 11.0, mouth_y: float = 17,
                blush_x: float = 40, blush_y: float = 13, wink: bool = False) -> None:
    kawaii_eye(a, p, -gap, eye_y, eye_rx, eye_ry)
    kawaii_eye(a, p, gap, eye_y, eye_rx, eye_ry, closed=wink)
    if expr == "smile":
        a.path(f"M {n(-9)} {n(mouth_y)} Q {n(-4.5)} {n(mouth_y + 6)} {n(0)} {n(mouth_y)} "
               f"Q {n(4.5)} {n(mouth_y + 6)} {n(9)} {n(mouth_y)}", "none", "paper_ink", 3.8)
    elif expr == "open":
        a.path(f"M {n(-10)} {n(mouth_y - 1)} Q {n(0)} {n(mouth_y - 4)} {n(10)} {n(mouth_y - 1)} "
               f"Q {n(6)} {n(mouth_y + 12)} {n(0)} {n(mouth_y + 12)} Q {n(-6)} {n(mouth_y + 12)} {n(-10)} {n(mouth_y - 1)} Z",
               "#7A1E46", "paper_ink", 3.2)
        a.ellipse(0, mouth_y + 7, 4.6, 3.0, "pink", None, opacity=0.9)
    elif expr == "o":
        a.ellipse(0, mouth_y + 3, 5.2, 6.4, "#7A1E46", "paper_ink", 3.0)
    elif expr == "cat":
        a.path(f"M {n(-11)} {n(mouth_y)} Q {n(-5.5)} {n(mouth_y + 7)} {n(0)} {n(mouth_y)} "
               f"Q {n(5.5)} {n(mouth_y + 7)} {n(11)} {n(mouth_y)}", "none", "paper_ink", 4.0)
    kawaii_blush(a, p, -blush_x, blush_y)
    kawaii_blush(a, p, blush_x, blush_y)


# ---------------------------------------------------------------------------
# Matchy — the soft label-blob mascot (wears an "Aa" tag, has stubby arms)
# ---------------------------------------------------------------------------

BODY_D = (
    "M -66 30 C -80 8 -78 -28 -54 -48 C -34 -66 34 -66 54 -48 "
    "C 78 -28 80 8 66 30 C 54 52 26 64 0 64 C -26 64 -54 52 -66 30 Z"
)


def _arm(a: Art, p: dict, side: int, mode: str, fill: str) -> None:
    """Tiny stub arm. side=-1 viewer-left, +1 viewer-right."""
    s = side
    if mode == "up":  # waving arm up
        d = (f"M {n(s * 54)} -14 C {n(s * 78)} -22 {n(s * 92)} -44 {n(s * 86)} -60 "
             f"C {n(s * 78)} -48 {n(s * 68)} -36 {n(s * 52)} -30 Z")
    elif mode == "point":  # arm stretched sideways
        d = (f"M {n(s * 58)} -4 C {n(s * 84)} -10 {n(s * 104)} -8 {n(s * 112)} 0 "
             f"C {n(s * 104)} 8 {n(s * 84)} 14 {n(s * 58)} 12 Z")
    elif mode == "front":  # arm curled in front of the belly
        d = (f"M {n(s * 54)} 8 C {n(s * 70)} 16 {n(s * 70)} 34 {n(s * 54)} 38 "
             f"C {n(s * 48)} 30 {n(s * 46)} 18 {n(s * 46)} 8 Z")
    else:  # down
        d = (f"M {n(s * 56)} 2 C {n(s * 74)} 8 {n(s * 82)} 24 {n(s * 76)} 38 "
             f"C {n(s * 68)} 30 {n(s * 60)} 22 {n(s * 50)} 18 Z")
    a.path(d, fill, "ink", 5.0)


def buddy(a: Art, p: dict, x: float, y: float, s: float = 1.0, *, tilt: float = 0,
          flip: bool = False, expr: str = "smile", wink: bool = False,
          arms: str = "wave", fill: str = "violet", tag: bool = True,
          legs: bool = True) -> None:
    """Draw Matchy.  (x, y) is the body centre.  arms: wave · point · hold · rest."""
    tr = f"translate({n(x)} {n(y)}) rotate({n(tilt)}) scale({n(-s if flip else s)} {n(s)})"
    with a.g(tr):
        # feet
        if legs:
            for fx in (-26, 26):
                a.ellipse(fx, 64, 15, 9.5, fill, "ink", 4.8)
        # arms
        if arms == "wave":
            _arm(a, p, 1, "down", fill)
            _arm(a, p, -1, "up", fill)
        elif arms == "point":
            _arm(a, p, -1, "down", fill)
            _arm(a, p, 1, "point", fill)
        elif arms == "point_left":
            _arm(a, p, -1, "point", fill)
            _arm(a, p, 1, "down", fill)
        elif arms == "hold":
            _arm(a, p, -1, "front", fill)
            _arm(a, p, 1, "front", fill)
        else:
            _arm(a, p, -1, "down", fill)
            _arm(a, p, 1, "down", fill)

        # body
        outlined(a, BODY_D, fill, "ink", 5.6)
        clip = a.clip("buddy", BODY_D)
        with a.g(extra=f'clip-path="{clip}"'):
            # cel shade crescent on the lower right
            a.path("M 30 -70 C 62 -56 84 -24 80 14 C 74 44 44 66 6 68 C 34 54 52 34 56 10 "
                   "C 60 -16 52 -44 30 -70 Z", "violet_deep", None, opacity=0.75)
            # belly patch
            a.ellipse(-2, 38, 34, 20, "paper", None, opacity=0.28)
            # big gloss glint
            a.path("M -54 -30 C -46 -44 -32 -52 -18 -54", "none", "white", 7.0, opacity=0.9)
            a.circle(-6, -46, 4.2, "white", opacity=0.9)
        # face
        kawaii_face(a, p, expr=expr, wink=wink)

        # "Aa" label tag worn like a little hat (string + tag)
        if tag:
            a.path("M -12 -62 C -16 -76 -10 -86 0 -88", "none", "ink", 4.0)
            with a.g("translate(4 -98) rotate(8)"):
                a.rect(-29, -20, 58, 40, 9, "paper", "ink", 4.8)
                a.circle(-20, 0, 3.6, "top", "ink", 2.4)
                d, _ = a.fonts["display"].path("Aa", 21, 5, 6.5, anchor="middle", tracking=-0.05)
                a.path(d, "paper_ink")


def star_buddy(a: Art, p: dict, x: float, y: float, r: float = 34, *, rot: float = 0,
               fill: str = "yellow", expr: str = "smile", shadow: str = "pink") -> None:
    """A chubby five-point star with a tiny face and a hard shadow."""
    with a.g(f"translate({n(x)} {n(y)}) rotate({n(rot)})"):
        a.star(6, 7, r, shadow, None, rot=0, inner=0.62)
        a.star(0, 0, r, fill, "ink", max(4.4, r * 0.14), inner=0.62)
        with a.g(f"translate(0 2) scale({n(r / 32)})"):
            kawaii_face(a, p, expr=expr, eye_y=-2, gap=11, eye_rx=4.8, eye_ry=6.6,
                        mouth_y=8, blush_x=19, blush_y=6)


def ruler_buddy(a: Art, p: dict, x: float, y: float, w: float = 150, tilt: float = -8,
                fill: str = "yellow", shadow: str = "cyan") -> None:
    """A cute little ruler strip with a face."""
    h = 40
    with a.g(f"translate({n(x)} {n(y)}) rotate({n(tilt)})"):
        a.rect(-w / 2 + 5, -h / 2 + 5, w, h, 12, shadow, None)
        a.rect(-w / 2, -h / 2, w, h, 12, fill, "ink", 5.0)
        # ticks along the top edge
        n_ticks = int((w - 34) / 12)
        for i in range(n_ticks):
            tx = -w / 2 + 14 + i * 12
            th = 12 if i % 4 == 0 else 7
            a.line(tx, -h / 2 + 1, tx, -h / 2 + 1 + th, "paper_ink", 2.8, cap="round")
        # face at the right end
        with a.g(f"translate({n(w / 2 - 24)} 4)"):
            kawaii_eye(a, p, -8, -2, 3.8, 5.2)
            kawaii_eye(a, p, 8, -2, 3.8, 5.2)
            a.path("M -5 6 Q 0 11 5 6", "none", "paper_ink", 3.0)
            kawaii_blush(a, p, -15, 7, 5, 2.8, 0.5)
            kawaii_blush(a, p, 15, 7, 5, 2.8, 0.5)


def pen_buddy(a: Art, p: dict, x: float, y: float, s: float = 1.0, angle: float = -30,
              *, expr: str = "smile") -> None:
    """A chubby smiling pen with a gold nib and a rose grip.  (x, y) = grip centre."""
    with a.g(f"translate({n(x)} {n(y)}) rotate({n(angle)}) scale({n(s)})"):
        # nib (points +x)
        a.path("M 56 -12 L 108 0 L 56 12 Z", "yellow", "ink", 4.8)
        a.path("M 74 -5.5 L 104 0 L 74 5.5 Z", "paper", "ink", 3.0)
        a.circle(97, 0, 3.2, "paper_ink")
        # barrel
        a.rect(-28, -17, 86, 34, 12, "paper", "ink", 5.0)
        # cyan band
        a.rect(26, -17, 16, 34, 3, "cyan", "ink", 4.4)
        # rose grip
        a.rect(-46, -19, 30, 38, 12, "pink", "ink", 5.0)
        a.line(-36, -10, -36, 10, "pink_deep", 2.6, opacity=0.8)
        a.line(-26, -10, -26, 10, "pink_deep", 2.6, opacity=0.8)
        # face on the barrel
        with a.g("translate(2 0)"):
            kawaii_eye(a, p, -9, -3, 4.4, 6.0)
            kawaii_eye(a, p, 9, -3, 4.4, 6.0)
            kawaii_blush(a, p, -17, 6, 5.4, 3.0, 0.55)
            kawaii_blush(a, p, 17, 6, 5.4, 3.0, 0.55)
            if expr == "smile":
                a.path("M -5 6 Q 0 11 5 6", "none", "paper_ink", 3.2)
            else:
                a.ellipse(0, 8, 4.2, 4.8, "#7A1E46", "paper_ink", 2.8)


def sparkle_cluster(a: Art, p: dict, pts: list[tuple[float, float, float]], fill: str = "yellow") -> None:
    for x, y, r in pts:
        a.sparkle(x, y, r, fill, "ink", max(2.6, r * 0.16))
