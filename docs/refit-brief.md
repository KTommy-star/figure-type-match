# Refit brief — figure-type-match

> Mode: **REFIT** (existing README, content lock) + readme-refit visual layer.
> Baseline saved before any edit: `docs/readme-baseline.json` (sha256 `d336b5e7…`, 15 blocks, 1 link, 0 images, 16 numbers).

## Baseline

| Check | Before |
| --- | --- |
| `check_readme.py README.md --type skill` | **82.0 / 100 (B)** · 24 pass · 5 warn · 0 fail |
| `repo_audit.py .` | 3 pass · 9 warn · 0 fail |
| README length | 36 lines · 4 headings (1 H1 + 3 H2) · 2 code blocks |

## Diagnosis (three, with positions in the original)

1. **No visual anchor** — lines 1–9 are H1, one English paragraph and `## 快速安装`; there is no hero, badge or illustration anywhere (`FIRST_VISUAL`, `MEDIA`; audit: *no image*, *no shields.io badge*). The repo's strongest asset — a concrete, visual workflow (measure → plan → render) — is invisible.
2. **No navigation** — three H2s only; a reader looking for the license, citation or contribution route has to read the whole file (`NAV` WARN).
3. **Missing hygiene files** — no `LICENSE`, `CITATION.cff`, `CONTRIBUTING.md` or issue templates (`LICENSE`, `CONTRIB` WARN; audit: 4 × FILES WARN). The README has no License / Contributing section.

## Prescription (content-lock compliant)

| # | Change | Level | Why |
| --- | --- | --- | --- |
| 1 | Hero `<picture>` pair after the intro paragraph (never between H1 and the first sentence) | P1 | One visual anchor; keeps the install section inside the first half |
| 2 | Five flat-square badges in one centred row: version 1.0.0, license MIT, node ≥ 22.12, tests 2 passing, local only | P1 | Facts from `package.json`, `LICENSE`, `README.md`「快速安装」, the 2 passing `npm test` cases, and the "No API key or document upload" sentence |
| 3 | Centred jump-link nav: 快速安装 · CLI · Worked example · 三步流程 · License · Contributing | P1 | Uses GitHub auto-anchors only (no custom `user-content-` traps) |
| 4 | New section `## 三步流程 Workflow` with three transparent dual-theme spot pairs and a one-line caption each | P1 | Visual recap of the three CLI verbs; every value comes from `examples/layout.json`, `scripts/type.cjs` and the Worked example |
| 5 | `## License` and `## Contributing` sections (MIT code; CC BY 4.0 docs + illustrations; Issues welcome; citation line) | P1 | Closes the two missing trust sections; no existing sentence is touched |
| 6 | Repo files: `LICENSE`, `CITATION.cff`, `CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/{bug_report,suggestion}.md`, `assets/README.md`, `docs/` | — | Survey Repo Builder Phase 5 metadata hygiene + readme-refit reports |
| 7 | `.gitignore`: add `assets/src/fonts/`, `__pycache__/`, `*.pyc` | — | Fonts are not redistributed; generator writes bytecode |

Nothing in the original 15 blocks is edited, reordered or deleted: heading order (`figure-type-match` → `快速安装` → `CLI` → `Worked example`) and every sentence, command, number, quote and the `[the example](examples/layout.json)` link are untouched. All additions are recorded in `docs/content-lock-report.md`.

## P2 candidates — reported, not applied

| Where | Now | Could become | Why |
| --- | --- | --- | --- |
| README intro | Chinese and English paragraphs mixed | one voice throughout | optional consistency pass; needs owner approval |
| README「快速安装」 | `git clone … "$HOME/.codex/skills/figure-type-match"` | mention other skill directories as a tab | wording already points to `SKILL.md`; keep as is |
| `agents/openai.yaml` default prompt | "让图内普通文字接近正文大小，保留标题层级并检查实际排版。" | align with README quote | both are fine; owner preference |
| Repository | no CI workflow | `npm ci && npm test` on Node 22 | would make the "tests 2 passing" badge dynamic; not added to keep the repo minimal |

## Result

See `docs/change-report.md` and `docs/content-lock-report.md`.
