# Asset provenance

| Asset | Origin | License / note |
| --- | --- | --- |
| `assets/editorial/*.svg` (8 files) | Original SVG geometry composed in `assets/src/` (`artlib.py`, `motifs.py`, `props.py`, `scenes.py`, `build_art.py`); deterministic, no bitmaps embedded | CC BY 4.0, attribution `figure-type-match · KTommy-star` |
| `assets/logo/tomphie-logo*.png`, `tomphie-icon-*.png` | Raster PNG exports of the author's own Tomphie signature mark; vector sources and generators are not included; no third-party artwork | Tomphie name and mark belong to their author (Tomphie · KTommy-star); all rights reserved, not covered by MIT or CC BY 4.0 |
| Glyph outlines in the SVGs | Converted to paths at build time from Dela Gothic One Regular, Space Grotesk (500 / 700), JetBrains Mono (700) via `fontTools` | Fonts are SIL Open Font License 1.1; font binaries are **not** committed (`assets/src/fonts/` is git-ignored) |
| Font sources | Dela Gothic One and Space Grotesk from the `google/fonts` repository (`ofl/delagothicone/`, `ofl/spacegrotesk/`); JetBrains Mono variable font | OFL 1.1 |
| README badges | shields.io static badges; values from `package.json`, `LICENSE`, README install requirements, `npm test` result, README intro | no dynamic data, no tracking |
| Illustration pipeline | No image-generation model, no stock or scraped images, no paper figures | — |
| Existing repository files (`README.md` copy, `SKILL.md`, `scripts/`, `tests/`, `examples/`, `agents/`, `package*.json`) | Author's original work | MIT (see `LICENSE`) |

No AI-generated images were used. No third-party logos, trademarks or characters appear in the illustrations.
