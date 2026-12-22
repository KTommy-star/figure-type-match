# Change report — figure-type-match README refit + editorial art

> Mode: **REFIT** (content lock) + readme-refit visual layer, on top of the Survey Repo Builder Phase 0 / 5 hygiene pass. Date: 2026-12-20.

## 1. What was kept (content lock)

`python3 readme_inventory.py README.md --compare docs/readme-baseline.json` → **PASS**

| Check | Missing / changed | Added |
| --- | ---: | ---: |
| Text blocks | 0 | 14 |
| Code blocks (both `~~~sh` blocks) | 0 | — |
| Links (`examples/layout.json`, "the example") | 0 | 10 |
| Images | 0 | 13 (4 × `<picture>` source+img, 5 badges) |
| Inline code / numbers | 0 | — |
| Reflowed blocks | 0 | — |

Every original sentence, heading, command, quote, number and the `[the example](examples/layout.json)` link is byte-identical to the baseline (`docs/readme-baseline.json`, sha256 `d336b5e7…`). Heading order is unchanged: `figure-type-match` → `快速安装` → `CLI` → `Worked example`. No P2 edits were made.

## 2. What changed (P0 / P1)

**P1 — README additions**

1. **Hero masthead** after the intro paragraph: `assets/editorial/hero.svg` / `hero-dark.svg` via `<picture>` + `prefers-color-scheme`, `width="100%"`, alt text. Transparent canvas, light/dark pairs.
2. **TL;DR** blockquote in Chinese summarising the measure → plan → render pipeline (facts from the README itself).
3. **Five badges** in one centred row (flat-square, `labelColor=1B1238`): `version 1.0.0`, `license MIT`, `node ≥ 22.12`, `tests 2 passing`, `local only · no upload` — all static facts verified against `package.json`, `LICENSE`, README「快速安装」, `npm test` (2/2 pass) and the intro sentence.
4. **Jump-link nav** (centred): 快速安装 · CLI · Worked example · 三步流程 · License · Contributing — GitHub auto-anchors only.
5. **New section `## 三步流程 Workflow`** with three transparent dual-theme spot pairs (`measure`, `plan`, `render`) and one caption each. Every printed value traces to `examples/layout.json` (canvas 1200 × 600, `placedWidthPt 240`, `bodyPt 10`, labels `Calibration / Input / Output`), the role multipliers in `scripts/type.cjs` (`1 / 0.9 / 1.16 / 1.35`), the README worked example (`10 pt × 1200 / 240 = 50 u`, verified with `node scripts/type.cjs plan examples/layout.json` → Calibration 58 u, Input/Output 50 u) and the refusal conditions in `scripts/type.cjs`.
6. **`## License`** and **`## Contributing`** sections (MIT code; CC BY 4.0 docs + illustrations; Issues welcome; citation line).

**New files**

| File | Why |
| --- | --- |
| `assets/editorial/{hero,measure,plan,render}{,-dark}.svg` | 8 transparent dual-theme illustrations (outlined text, 0 `<text>`, 0 external requests) |
| `assets/src/{artlib,motifs,props,scenes,build_art}.py` | Deterministic generator (`--check`, byte-identical rebuilds) |
| `assets/README.md` | Art direction, cast, palette table, font sources, value-traceability table, regenerate & checks |
| `LICENSE` | MIT (code) with CC BY 4.0 note for docs and original art |
| `CITATION.cff` | CFF 1.2.0 software entry (v1.0.0, 2026-12-20, MIT) |
| `CONTRIBUTING.md` | Issue-first guidance, local checks, art regeneration, scope boundaries |
| `.github/ISSUE_TEMPLATE/{bug_report,suggestion}.md` | Issue templates |
| `docs/*` | This report, content-lock report, baseline JSON, repo brief, refit brief, illustration brief, constraints, asset provenance, figure integrity |
| `.gitignore` | Added `assets/src/fonts/`, `__pycache__/`, `*.pyc` |

## 3. Design summary

- **Direction**: user-specified (V1) — "炫酷显眼 fashion 吸引人的插画动漫风"; palette and wordmark typography kept from the approved first pass; a human-character draft was rejected and replaced by a cute object cast ("Matchy" the violet `Aa`-tag blob, smiling pen, star buddies, ruler buddy) — the user approved this direction mid-way ("诶，不错，就这样，继续").
- **Look**: C06 cel-shaded anime line (deep-plum ink contour, flat fills, hard cel shadows, white glints) + E04 Y2K sticker layer (stacked violet/pink/cyan hard shadows, manga focus bursts, halftone screens, gloss highlights, starburst seal, washi tapes).
- **Type**: Dela Gothic One (wordmark, step numbers, `Calibration`, loupe `A`), Space Grotesk 500/700 (labels), JetBrains Mono 700 (commands, numbers) — all SIL OFL, converted to outlines at build time; fonts not committed.
- **Backgrounds**: every file has a transparent canvas (no full-canvas rect; only cards/pills have surfaces) so it sits directly on GitHub's white / `#0d1117` README background, matching the user's request for transparent art.

## 4. Verification

| Gate | Result |
| --- | --- |
| `readme_inventory.py README.md --compare docs/readme-baseline.json --report docs/content-lock-report.md` | PASS · missing 0 · reflowed 0 · added 14 blocks (all listed in report) |
| `check_readme.py README.md --type skill` | **100.0 / 100 A+** · 29 pass · 0 warn · 0 fail (baseline 82.0 B · 5 warn) |
| `repo_audit.py . --strict` | 12 pass · 0 warn · 0 fail (exit 0; baseline 3 pass · 9 warn) |
| `copy_lint.py README.md CONTRIBUTING.md assets/README.md` | 0 error · 0 warn |
| `svg_check.py assets/editorial` | 0 errors · 6 warnings (spot files 75.7–105.8 KB exceed the 60 KB soft budget — accepted, see below) |
| `grep -c '<text\|font-family\|xlink:href' assets/editorial/*.svg` | 0 in all 8 files |
| Transparency probe (rsvg-convert → RGBA) | all four corners alpha = 0 in all 8 files; 39–51 % fully transparent, 35–44 % opaque; light/dark pairs share identical canvas and coverage |
| `python3 assets/src/build_art.py --check` | `ART CHECK OK`; two consecutive builds → identical md5 for all 8 files |
| `npm test` | 2 tests · 2 pass · 0 fail |
| Badge URLs | 5 / 5 return HTTP 200 with the expected text |
| `gh api POST /markdown` | `<picture>` + `<source media="(prefers-color-scheme: dark)">` + `<img>` fallback preserved; all 6 nav anchors match the six H2 slugs |
| Local GitHub-CSS render (1280 light / 1280 dark with `prefers-color-scheme: dark`, 390 light / 390 dark) | full page light/dark 3263 px, 390 shell 3955 px; images resolve, no horizontal overflow at 390, code blocks scroll inside their boxes |
| Real GitHub page (after push) | see §6 |

**Size budget note**: total editorial art is ≈ 670 KB (hero 69.9 KB × 2, spots 75.7 / 84.3 / 105.8 KB × 2), above readme-refit's 60 KB-per-spot guideline and 400 KB total suggestion. Cause: all lettering is outlined paths and the scenes carry stacked shadows, halftone and stickers. Every file is far below GitHub's 1.2 MB image limit and the hero stays under its 180 KB budget; the warnings are accepted and recorded here.

## 5. Decisions for the owner to confirm

- **Licensing**: `LICENSE` is MIT (matching the author's other repos) and docs/illustrations are CC BY 4.0. Change if another license is preferred.
- **`CITATION.cff`**: author is the GitHub handle `KTommy-star`, version 1.0.0, date 2026-12-20; add a real name/DOI if available.
- **Badges**: `tests 2 passing` and `local only · no upload` are static badges; if a CI workflow is added later, the tests badge can become dynamic.
- **GitHub repo metadata**: description kept as is ("Agent Skill and local CLI for print-size figure typography, label layout and manuscript QA"); topics applied via `gh repo edit --add-topic`: `agent-skills`, `figure-typography`, `manuscript-figures`, `typesetting`, `pdf`, `nodejs`, `sharp`, `opentype`.
- **P2 candidates** (not applied): unify README English/Chinese voice; align `agents/openai.yaml` default prompt with the README quote; add a minimal `npm test` CI workflow; mention a sample `TEST_FONT` value in README.

## 6. Real GitHub verification log

- Commit `db9a6b1` pushed to `KTommy-star/figure-type-match` `main` (parent `7480e56`).
- `curl https://github.com/KTommy-star/figure-type-match`: HTTP 200; the README payload contains 4 `<picture>` blocks referencing all 8 `assets/editorial/*.svg` files (light + dark), and the six heading ids `user-content-{figure-type-match, 快速安装, cli, worked-example, 三步流程-workflow, license, contributing}`.
- Headless Chrome screenshots of the real page at 1280 px: light run loads the light SVGs; `--force-dark-mode` run switches all four `<picture>` elements to the `-dark.svg` sources; both blend edge-to-edge into the README background (`#ffffff` / `#0d1117`) because the canvases are transparent.
- True-390 probe (390 px iframe shell, local GitHub CSS): `innerWidth=390`, `scrollWidth=390` (no horizontal overflow), 9/9 images have `naturalWidth > 0`.
- Badge URLs: 5/5 HTTP 200 with expected text; `gh api POST /markdown` confirms GitHub keeps `<picture><source media="(prefers-color-scheme: dark)"><img></picture>` and the jump-link hrefs intact.

## 7. Addendum — Tomphie brand mark (2026-12-20, second pass)

The author's personal **Tomphie** signature mark was restyled into the README's sticker system and added to the repository. **The stroke shapes are preserved** (owner instruction "笔画形状不要更改"): all centre-line paths, the 38-unit top bar, the 32-unit strokes, round caps and the three detached speed dashes are copied verbatim from the original vector sources; only contour, shadows, fill colours, gloss, dashes colours and decorations changed.

- **Source reference (read-only)**: `assets/logo/` — `tomphie-logo.png` and `tomphie-icon-512.png`; nothing outside this repository was modified.
- **New files**: `assets/logo/tomphie-logo.png` / `tomphie-logo-dark.png` (980 × 530, transparent, 12.2 KB each), `assets/logo/tomphie-icon-512.png` (512 × 512, 12.7 KB), PNG exports `tomphie-logo.png`, `tomphie-logo-dark.png`, `tomphie-icon-512.png`, `tomphie-icon-1024.png`, `assets/logo/README.md`; builder is not included in the public repo (wired into `build_art.py`, `--check` covers `assets/logo/`).
- **README**: author sign-off block appended after `Contributing` — `<picture>` wordmark pair, 280 px, plus "Designed & maintained by Tomphie · 个人网站 · GitHub" (website link: <https://ktommy-star.github.io/personal-website-tomphie/>, verified HTTP 200; the repo's Vercel homepage field returned HTTP 502, so the live GitHub Pages URL from the site's own docs is used). Content-lock compare re-run: PASS · baseline 15 → 30 blocks (missing 0, reflowed 0, added 15); `check_readme` stays **100.0 / 100 A+**; `repo_audit --strict` 12 pass · 0 warn · 0 fail; `copy_lint` 0 error / 0 warn.
- **SVG checks**: `svg_check.py assets/editorial assets/logo` → 11 files, 0 errors (the same 6 size warnings on the spots); wordmark corners transparent, icon tile opaque with 10 px transparent margin; 0 `<text>` / `font-family`; `build_art.py --check` → `ART CHECK OK`.
- **Docs updated**: `assets/README.md` (Brand mark section, generator list), `assets/logo/README.md`, `docs/asset-provenance.md`, `docs/illustration-brief.md`, `docs/constraints.md`, `CONTRIBUTING.md`.

## 8. Project page + README website entry (2026-12-20, third pass)

The owner asked for **this skill's website** to be linked in the front part of the README. No project page existed, so one was built and deployed with the Survey Repo Builder Phase 3 approach (tier A single-file site).

- **Site**: `site/index.html` (759 KB, self-contained: CSS, JS, 4 illustration pairs, Tomphie mark pair and favicon are all inline; zero external requests), plus `og-cover.png` (1280 × 640). Sources in `site/src/` (`style.css`, `body.html`, `app.js`, `build_site.py`, `--check` OK); notes in `site/README.md`.
- **Same editorial system as the README**: violet / pink / cyan / yellow tokens, ink contours, hard sticker shadows, the same hero + three step illustrations + Tomphie mark; light / dark theme (auto → light → dark toggle, `prefers-color-scheme` fallback), motion pause button, `prefers-reduced-motion`.
- **Sections**: sticky top bar → hero (H1 + inline hero pair + lede + CTAs + 3 facts: 3 commands / 4 roles / 0 uploads) → 三步流程 (measure / plan / render cards with copyable commands) → 字号试算 interactive calculator (same formula as `plan`; default `examples/layout.json` → 50 u; probe: 12 pt × 1.16 × 1500 ÷ 300 = 69.6 u) → 角色倍率与拒绝条件 → 快速安装 (code card, chips, README quote) → 边界 FAQ → footer (Tomphie mark pair, links, license, colophon).
- **Deploy (verified)**: `.github/workflows/pages.yml` publishes `site/` to `gh-pages` on `site/**` changes (removes `src/` and `README.md`, adds `.nojekyll`); workflow run `50610460656` succeeded, `gh-pages` holds only `.nojekyll`, `index.html`, `og-cover.png`; GitHub Pages source set to `gh-pages /` (`status: built`) at <https://ktommy-star.github.io/figure-type-match/>; live `index.html` is byte-identical to the local build (md5 `a524d51979…`, 777 475 bytes), `og-cover.png` returns 200; repository homepage field set to the same URL.
- **README front**: first badge is now a website badge linked to the project page; the jump-nav row starts with **项目主页** linked to the project page. The personal-website footer link from the previous pass was reverted (footer back to “Designed & maintained by Tomphie · KTommy-star”).
- **Checks**: `repo_audit.py . --strict` → 19 pass · 0 warn · 0 fail (adds SITE meta viewport / description / canonical / og:title / og:image / twitter:card / Highwire citation_title / html lang); `copy_lint.py site/index.html` → 0 error / 0 warn; `build_site.py --check` → `SITE CHECK OK`; content lock PASS (0 missing / 0 reflowed, added 15); `check_readme` stays 100.0 A+; 1280 light / dark and true-390 (iframe) screenshots: `scrollWidth = 390`, no horizontal overflow; headless probe: theme cycle auto → light → dark → auto, motion toggle, calculator and copy feedback all work with no console errors.

## 9. Skill upgrade v1.1.0 — macOS / Windows and arbitrary page sizes (2026-12-20, fourth pass)

Owner request: review the skill and upgrade it so that it works on macOS and Windows and, for manuscripts of any page size, unifies figure and text sizes automatically — the figure follows the body text.

**CLI (`scripts/type.cjs`, now 5 commands, backwards compatible)**

| Command | What is new |
| --- | --- |
| `measure PDF PAGE` | Same output; Poppler is resolved via PATH, `name.exe` on Windows, or `FTM_PDFIMAGES`; CRLF rows tolerated; friendly install hint when missing. |
| `probe PDF PAGE` *(new)* | Page size in pt, dominant body-text size from the text layer (`pdftohtml -xml -zoom 1`; character-share mode with candidates, family, median leading), and embedded image placements. Makes no paper-size assumption (verified on a 460 × 640 pt page: body 10 pt Times New Roman, leading 12, image 240 × 120 pt). Degrades to `body: null` + note when `pdftohtml` is absent. |
| `fit PDF PAGE LAYOUT [--image N] [--body PT] [--out FILE]` *(new)* | Fills a layout template from the probe: `bodyPt` = dominant body size (or `--body`), `placedWidthPt` = largest placed image (or `--image N`), prints label sizes and writes a render-ready `resolved.json`. Warns when template aspect ≠ placed image aspect, or when the dominant size covers < 30 % of characters. |
| `plan JSON` | Unchanged formula and roles. |
| `render JSON CLEAN.png NEW.png` | `fonts` entries may now be TTF/OTF paths **or family names** (`times`, `arial`, `courier`, `calibri`, `cambria`, `georgia`, `helvetica`, `verdana`) resolved from system font folders on macOS (`/System/Library/Fonts`, `/Library/Fonts`, `~/Library/Fonts`), Windows (`%WINDIR%\Fonts`, `%LOCALAPPDATA%\Microsoft\Windows\Fonts`) and Linux, plus `FTM_FONT_DIR`. Same refusal rules. |

- **Cross-platform details**: `pdfimages` / `pdftohtml` resolved with `.exe` fallback and env overrides (`FTM_PDFIMAGES`, `FTM_PDFTOHTML`); font search simulated for `win32` (`WINDIR`) in a sanity check; commands are identical in PowerShell/CMD and POSIX shells.
- **Example & tests**: `examples/layout.json` uses `"fonts": ["times"]`; fixture `tests/fixtures/body-figure.pdf` is a synthetic 460 × 640 pt page (10 pt body, 8 pt caption, 14 pt heading, 240 pt figure). Tests grew 2 → 4 (unit sizing, cross-platform font resolution, render guards, probe/fit incl. `--body`, `--image` range, aspect warning); all pass with Poppler present and skip the probe test when it is absent. `npm test` → 4 pass.
- **End-to-end check**: `fit tests/fixtures/body-figure.pdf 1 examples/layout.json --out resolved.json` → bodyPt 10, placedWidthPt 240, sizes 58 / 50 / 50, warnings [] → `render resolved.json clean.png labeled.png` → 1200 × 600 PNG with 3 vector labels.
- **Docs**: `SKILL.md` rewritten for probe / fit, cross-platform tools and "图尊重正文"; README intro/TL;DR, 快速安装, CLI block + bullets, Worked example paragraph, workflow intro and `02` caption updated (owner-approved edits); version bumped to **1.1.0** (`package.json`, README badge, `CITATION.cff`, site JSON-LD); tests badge 2 → 4 passing. Baseline refreshed: original pre-refit inventory archived as `docs/readme-baseline-v1.json`; `docs/readme-baseline.json` now holds the accepted v1.1.0 README, `content-lock-report.md` regenerated (33 → 33, 0 missing).
- **Site**: hero facts 5 CLI commands, plan card shows `fit`, three new strip cards (任意页面尺寸 / macOS · Windows · Linux / 图尊重正文), install card adds `probe` + `fit` lines and new chips, FAQ updated; `build_site.py --check` OK, 1280 light/dark and true-390 re-shot (`scrollWidth = 390`).
- **Gates**: `check_readme` 100.0 A+ (29 pass), `repo_audit --strict` 19 pass · 0 warn · 0 fail, `copy_lint` 0 error, `svg_check` unchanged 0 error, `npm test` 4/4, `site build --check` and `art --check` OK.
