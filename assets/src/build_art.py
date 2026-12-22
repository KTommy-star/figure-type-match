#!/usr/bin/env python3
"""Build the figure-type-match README art (light + dark pairs).

    python3 assets/src/build_art.py [--fonts DIR] [--out DIR] [--check]

Fonts (SIL OFL 1.1, not committed):
    DelaGothicOne-Regular.ttf   display
    SpaceGrotesk-VF.ttf         labels
    JetBrainsMono-VF.ttf        code and numbers
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from artlib import DARK, LIGHT, Outliner  # noqa: E402
import scenes  # noqa: E402

FONT_FILES = {
    "display": ("DelaGothicOne-Regular.ttf", None),
    "text": ("SpaceGrotesk-VF.ttf", 500),
    "text_bold": ("SpaceGrotesk-VF.ttf", 700),
    "mono": ("JetBrainsMono-VF.ttf", 700),
}

# output file stem -> scene builder (assets/editorial/)
SCENES = {
    "hero": scenes.hero,
    "measure": scenes.measure,
    "plan": scenes.plan,
    "render": scenes.render,
}

def load_fonts(font_dir: Path) -> dict:
    fonts = {}
    for key, (fname, wght) in FONT_FILES.items():
        path = font_dir / fname
        if not path.exists():
            raise SystemExit(f"Missing font: {path}")
        fonts[key] = Outliner(path, wght)
    return fonts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonts", default=str(HERE / "fonts"))
    ap.add_argument("--out", default=str(HERE.parent / "editorial"))
    ap.add_argument("--check", action="store_true", help="verify outputs match a rebuild, write nothing")
    args = ap.parse_args()

    fonts = load_fonts(Path(args.fonts))
    scenes.FONTS.clear()
    scenes.FONTS.update(fonts)

    report = []
    jobs = [(Path(args.out), SCENES, (("light", LIGHT), ("dark", DARK)))]
    for out, builders, themes in jobs:
        out.mkdir(parents=True, exist_ok=True)
        for stem, spec in builders.items():
            if themes is None:
                build, theme_names = spec
                theme_iter = ((t, LIGHT if t == "light" else DARK) for t in theme_names)
            else:
                build, theme_iter = spec, themes
            for theme_name, palette in theme_iter:
                svg = build(palette)
                fname = f"{stem}.svg" if theme_name == "light" else f"{stem}-dark.svg"
                target = out / fname
                digest = hashlib.md5(svg.encode("utf-8")).hexdigest()[:10]
                size_kb = len(svg.encode("utf-8")) / 1024
                if args.check:
                    if not target.exists() or target.read_text(encoding="utf-8") != svg:
                        print(f"DRIFT  {fname}")
                        return 1
                else:
                    target.write_text(svg, encoding="utf-8")
                report.append((fname, size_kb, digest))

    for fname, size_kb, digest in report:
        print(f"{fname:18s} {size_kb:6.1f} KB  md5 {digest}")
    if args.check:
        print("ART CHECK OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
