# Illustration brief — figure-type-match README art

> Visual tier: **V1** — the user supplied the direction (cool, eye-catching, fashionable anime illustration) and approved the palette and wordmark typography; no style-library shortlist or `style-brief` was needed. The direction is recorded here because readme-refit adds an editorial illustration layer.

## Direction (one sentence)

**C06 cel-shaded anime × E04 Y2K sticker** — thick deep-plum ink contours (light: `#1B1238`, dark: `#F7F1FF`), flat fills with one hard cel shadow and big white glints, stacked chromatic hard shadows (violet + pink + cyan), manga focus bursts and halftone screens, gloss highlights and starburst seals — all on a transparent canvas so the art sits directly on the README's own background (`#FFFFFF` / `#0d1117`).

No human characters (a first character pass was rejected by the user; the cute object cast was approved: "诶，不错，就这样，继续"). Typography and palette from the first pass were kept: Dela Gothic One wordmark with hard shadows, rose/white `match` sticker, violet / pink / cyan / yellow tokens.

## Cast & props

- **Matchy** — mochi-like violet blob with an `Aa` label tag and stub arms; waves in the hero and `render`, points in `measure` and `plan`.
- **Pen** — smiling pen with gold nib, cyan band and rose grip; writes the highlighted `Output` label in `render`.
- **Star buddies** — five-point stars with faces (yellow / cyan) used as colour pops and arcs across all scenes.
- **Ruler buddy** — ruled strip with a face in the hero, tying to "measure".
- **Figure card** — the bright paper panel with `Calibration / Input / Output` and the plot, shared by the hero and `render` (where `Output` gets a yellow highlight).
- **Props** — manuscript page (PAGE 3, folded corner, selection handles), glossy loupe with the specimen `A`, role-multiplier plan card, equation sticker, `refuses` checklist card, command strips, `clean.png → labeled.png` pills, `NO API KEY` seal.

## Assets (all in `assets/editorial/`, transparent canvas)

| Asset | Size | Canvas | Alt text (as in README) |
| --- | --- | --- | --- |
| `hero.svg` / `hero-dark.svg` | 69.9 KB | 1200 × 440 | 编辑插画：figure-type-match 字标旁漂浮着图表卡片（Calibration / Input / Output）、戴着 Aa 标签的紫色小团子、微笑钢笔、星星与尺子，右上角是 NO API KEY 贴纸 |
| `measure.svg` / `measure-dark.svg` | 75.7 KB | 1200 × 350 | 第 01 步 measure 插画：第 3 页论文页面里嵌着一张带选区手柄的图，放大镜里是字母 A，黄色贴纸标出放置宽度 240 pt，紫色小团子指向页面 |
| `plan.svg` / `plan-dark.svg` | 84.3 KB | 1200 × 350 | 第 02 步 plan 插画：字号计划卡片列出 compact 0.9×、body 1.0×、heading 1.16×、title 1.35× 四条倍率条，黄色贴纸写着 10 pt × 1200 / 240 = 50 u 并高亮 50 u，紫色小团子指向卡片 |
| `render.svg` / `render-dark.svg` | 105.8 KB | 1200 × 350 | 第 03 步 render 插画：微笑钢笔在图表卡片上写出高亮的 Output 标签，右侧卡片列出 render 拒绝的四种情况 overlap、clipped、missing glyph、overwrite，下方贴纸写着 clean.png 指向 labeled.png |

## Palette

Light / dark token pairs live in `assets/src/artlib.py` and are documented in `assets/README.md`: `ink #1B1238 / #F7F1FF`, `paper #FFFDF8` (both), `paper_ink #1B1238` (both, fixed on paper), `violet #6A45FF / #9A82FF`, `pink #FF3D9A / #FF6FBD`, `cyan #0FBFD9 / #43E4F8`, `yellow #FFD43B / #FFE066`, `mark #FFFFFF / #FFE066`, `plum #1B1238` (fixed text on bright fills).

## Guardrails

- **Transparent, no plates** — no full-canvas rectangle; only cards, pills and stickers have surfaces. Verified with `svg_check.py` and corner-alpha probes.
- **Dual theme is not an inversion** — same geometry, separate palettes; paper and mascot faces stay dark-ink in both themes; dark outlines go moon-white, accents lift 8–20%.
- **Outlined type only** — 0 `<text>`, 0 `font-family`, no external fonts/images/scripts; Dela Gothic One, Space Grotesk, JetBrains Mono (all SIL OFL 1.1).
- **Readable at README width** — smallest lettering ≥ 16.5 units on the 1200 canvas (≈ 12 px at 880 px); step numbers 78, verbs 58, the wordmark 92 / 168.
- **Truthful numbers** — every printed value maps to a repository source (see the table in `assets/README.md`); no invented benchmarks, no fake terminal output, no fake UI.
- **No characters / no third-party IP** — original object mascots and props; no brand marks.
- **Budget** — 4 pairs, hero 69.9 KB, spots 75.7–105.8 KB, total ≈ 670 KB; accepted above the 60 KB spot guideline because all lettering is outlined (see `docs/change-report.md`).

## Brand mark — Tomphie (added 2026-12-20, second pass)

- **Brief**: restyle the author's personal Tomphie signature mark (original: monoline handwritten "Tomphi" + three speed dashes, `assets/logo/`) into the README's sticker system. **The stroke shapes are not changed** (owner instruction): every centre-line path, 32/38-unit stroke width and round cap is copied verbatim from the original SVGs; only the styling around them is new.
- **Wordmark** (`assets/logo/tomphie-logo.png` / `-dark.svg`, 980 × 530, transparent): original 7 signature strokes drawn as a yellow glossy tube — violet (16,17) + rose (8,9) hard shadows, 9.5 px ink contour, yellow fill at the original 32/38 widths, 5.5 px white gloss line; the 3 original speed dashes recoloured pink / cyan / yellow with ink contour + violet shadow; chrome star, sparkles, halftone. 12.2 KB each.
- **Icon** (`assets/logo/tomphie-icon-512.png`, 512 × 512, opaque squircle tile): violet → deep-violet gradient, pink/cyan burst, halftone screens, gloss sweep; original `T o ≡` strokes unchanged — yellow `T`, white `o`, cyan/pink/yellow dashes, ink contour + rose/ink shadow; chrome star. 12.7 KB. PNG exports 512 / 1024.
- **Placement**: author sign-off block at the end of `README.md` (`<picture>` 280 px + "Designed & maintained by Tomphie · KTommy-star"). Not placed next to the H1 so the repo title stays the first screen anchor.
- **Checks**: same gates as the other assets — 0 `<text>` / `font-family`, unique ids, transparent wordmark corners, `build_art.py --check` passes.
