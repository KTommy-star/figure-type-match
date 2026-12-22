# README art · the sticker crew

The README is illustrated by four transparent, dual-theme SVG pairs drawn for this project. They borrow the C06 cel-shaded anime line (thick ink contour, flat fills, one hard shadow, big glints) and the E04 Y2K sticker layer (stacked chromatic shadows, starbursts, halftone screens, gloss highlights). No human characters and no stock art: everything is SVG geometry generated from `assets/src/`.

Every pair is swapped by `<picture>` + `prefers-color-scheme`, so GitHub serves the light file on white and the dark file on `#0d1117`. Both files carry the **same geometry** and only swap palette tokens. The canvas is transparent in both themes — there is no background plate; only cards and stickers have surfaces of their own.

## Files

| Pair | Role | Canvas | Background | Size (1 file) |
| --- | --- | --- | --- | ---: |
| `hero.svg` / `hero-dark.svg` | Masthead: wordmark, tagline, figure card, Matchy, pen, ruler, star, NO API KEY seal | 1200 × 440 | Transparent | 69.9 KB |
| `measure.svg` / `measure-dark.svg` | `01` measure: page 3 with an embedded figure, glossy loupe, `240 pt` placed-width pill | 1200 × 350 | Transparent | 75.7 KB |
| `plan.svg` / `plan-dark.svg` | `02` plan: role multipliers (`0.9× / 1.0× / 1.16× / 1.35×`), worked equation `10 pt × 1200 / 240 = 50 u` | 1200 × 350 | Transparent | 84.3 KB |
| `render.svg` / `render-dark.svg` | `03` render: pen writing the highlighted `Output` label, `refuses` card, `clean.png → labeled.png` | 1200 × 350 | Transparent | 105.8 KB |

All eight files together are about 670 KB (hero 140 KB, three spots 530 KB). That is above the 60 KB-per-spot guideline of `readme-refit` because the lettering is fully outlined and the scenes carry more decoration; every file is still far below GitHub's 1.2 MB image budget.

## Cast

- **Matchy** — a mochi-like violet blob wearing an `Aa` label tag; points, waves and smiles across the three steps.
- **Pen** — a smiling pen with a gold nib, cyan band and rose grip; writes `Output` in `render`.
- **Star buddies** — five-point stars with tiny faces; used as pops of yellow / cyan.
- **Ruler buddy** — a ruled strip with a face, a nod to measuring type sizes.
- **Figure card** — bright paper with a plot and the three labels from `examples/layout.json`: `Calibration` (heading), `Input` and `Output` (body).

## Palette

One meaning per colour. The dark palette is its own set of values, not an inversion.

| Token | Light | Dark | Used for |
| --- | --- | --- | --- |
| `ink` | `#1B1238` | `#F7F1FF` | outer contours, wordmark, hard shadows |
| `ink2` | `#45367A` | `#C3B6EC` | descriptors and secondary text |
| `paper` | `#FFFDF8` | `#FFFDF8` | figure cards, command strips, labels |
| `paper_ink` | `#1B1238` | `#1B1238` | ink printed on paper; faces of the mascots |
| `violet` | `#6A45FF` | `#9A82FF` | primary fills, mascot body, wordmark shadow |
| `violet_deep` | `#4124C8` | `#6F55F0` | cel shade on violet fills |
| `pink` | `#FF3D9A` | `#FF6FBD` | rose accents, sticker shadows, cursor |
| `cyan` | `#0FBFD9` | `#43E4F8` | plot curve, loupe glass, underline swashes |
| `yellow` | `#FFD43B` | `#FFE066` | number stickers, equation sticker, seals |
| `mark` | `#FFFFFF` | `#FFE066` | fill of the outlined wordmark `match` |

`plum` (`#1B1238`) is a fixed token for text that sits on bright yellow / pink fills in both themes.

## Typography

All lettering is converted to outlined paths — the exported SVGs have zero `<text>` nodes, zero `font-family` and zero external requests. Three fonts are used, all SIL OFL 1.1 and not committed:

| Role | Font | Source |
| --- | --- | --- |
| Display: wordmark, step numbers, `Calibration`, the loupe `A` | Dela Gothic One Regular | `google/fonts` → `ofl/delagothicone/DelaGothicOne-Regular.ttf` |
| Labels, descriptors, card rows | Space Grotesk (wght 500 / 700) | `google/fonts` → `ofl/spacegrotesk/SpaceGrotesk[wght].ttf` |
| Commands, numbers, badges | JetBrains Mono Bold | `JetBrainsMono-VF.ttf` |

Put the three files in `assets/src/fonts/` (git-ignored) before rebuilding:

```text
DelaGothicOne-Regular.ttf
SpaceGrotesk-VF.ttf
JetBrainsMono-VF.ttf
```

## What the drawings say — and where the values come from

Every number and string on the art is traceable to the repository:

| On the art | Source |
| --- | --- |
| `Calibration`, `Input`, `Output` | `examples/layout.json` labels |
| `1200 × 600`, `placedWidthPt 240`, `bodyPt 10` | `examples/layout.json` |
| `compact 0.9×`, `body 1.0×`, `heading 1.16×`, `title 1.35×` | role multipliers in `scripts/type.cjs` |
| `10 pt × 1200 / 240 = 50 u` | worked-example arithmetic, README `Worked example` |
| `measure` / `plan` / `render` commands | README `CLI` |
| `overlap`, `clipped`, `missing glyph`, `overwrite` | refusal conditions in `scripts/type.cjs` |
| `clean.png → labeled.png` | `render` arguments in README `CLI` |
| `NO API KEY` | README intro: "No API key or document upload needed." |

The illustrations are editorial schematics (L2): they explain the workflow and are not experimental results or screenshots of real UI.

## Regenerate

The generator is pure Python 3 + `fontTools`:

```bash
python3 assets/src/build_art.py             # rebuild all 8 SVGs into assets/editorial/ and 3 into assets/logo/
python3 assets/src/build_art.py --check     # fail if the committed files drifted
```

- `artlib.py` — palettes, path/typography helpers (`Outliner`), gradients, clip paths, burst/streak/halftone motifs, and the `Art` writer.
- `motifs.py` — the kawaii cast: `buddy` (Matchy), `pen_buddy`, `star_buddy`, `ruler_buddy`, face helpers.
- `props.py` — figure card, manuscript page, loupe, type-plan card, equation sticker, guard card, pill, command strip, seal badge, tape.
- `scenes.py` — the four compositions (`hero`, `measure`, `plan`, `render`), with the ARIA labels.
- `build_art.py` — loads the fonts, renders each scene, prints size and md5. (`assets/logo/` contains raster PNG exports only; the vector source/generator is not included.)

Output is deterministic: the same input yields byte-identical files.

## Checks

```bash
python3 ../readme-refit/scripts/svg_check.py assets/editorial   # 0 errors (size warnings expected)
grep -c '<text\|font-family' assets/editorial/*.svg             # 0 in every file
```

Verified: valid XML, unique ids, no scripts / foreignObject / remote images, no `<text>` or `font-family`, no full-canvas background rectangle, light/dark pairs share canvas size, generated md5 reproducible.

## Brand mark

`assets/logo/` holds the Tomphie signature mark in the same style: the original handwritten signature strokes (unchanged shapes) drawn as a glossy yellow sticker tube with rose + violet hard shadows and recoloured speed dashes (transparent, light/dark pair), plus a violet squircle icon using the original `T o ≡` strokes. Full notes and PNG exports: [`logo/README.md`](logo/README.md).

## License

Illustration assets: CC BY 4.0 (attribution: figure-type-match · KTommy-star). Generator source: MIT. The Tomphie mark PNGs in `assets/logo/` are the author's brand assets, all rights reserved, and are not covered by CC BY 4.0 or MIT; vector sources are not included.
