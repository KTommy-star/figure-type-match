# Figure integrity

This repository is a CLI / Agent Skill; it has **no L0 evidence figures** (no paper figures, result plots, tables or videos). Everything under `assets/editorial/` is L2 editorial illustration explaining the workflow.

| Asset | Layer | Status | Notes |
| --- | --- | --- | --- |
| `hero.svg` / `hero-dark.svg` | L2 editorial | schematic (non-evidence) | Wordmark + mascots + figure card; labels `Calibration`, `Input`, `Output` come from `examples/layout.json` |
| `measure.svg` / `measure-dark.svg` | L2 editorial | schematic (non-evidence) | `240 pt` = `placedWidthPt` in `examples/layout.json`; the page is a drawing, not a manuscript |
| `plan.svg` / `plan-dark.svg` | L2 editorial | schematic (non-evidence) | Role multipliers and the `10 pt × 1200 / 240 = 50 u` arithmetic from `scripts/type.cjs` and README `Worked example` |
| `render.svg` / `render-dark.svg` | L2 editorial | schematic (non-evidence) | `Output` highlight and the four refusal rows from `scripts/type.cjs`; `clean.png → labeled.png` from README `CLI` |

Rules respected: no real screenshots or result data were recoloured, redrawn or replaced; the illustrations are not placed in a results context; all printed values trace to repository files (table in `assets/README.md`).
