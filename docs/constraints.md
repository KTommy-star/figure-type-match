# Constraints ledger — figure-type-match

> Survey Repo Builder Phase 0. This is a small public **Agent Skill + local CLI** repository, not a paper repository: there is no manuscript, no anonymity window and no project site.

## Single sources of truth

| Fact | Source |
| --- | --- |
| What the repo is, install, CLI, worked example | `README.md` (original 36 lines, content-locked) |
| Agent workflow and role multipliers | `SKILL.md`, `scripts/type.cjs` |
| Version, Node engine, dependencies | `package.json` (1.0.0, Node ≥ 22.12.0, sharp 0.35.6, opentype.js 1.3.4) |
| Example layout, labels, canvas, body size | `examples/layout.json` |
| Test coverage | `tests/type.test.cjs` (2 tests, both pass under `npm test`) |

## Scope

- **In scope**: README refit (content lock), editorial illustration pairs, the Tomphie brand mark (`assets/logo/`), the single-file project page (`site/`, GitHub Pages), `LICENSE`, `CITATION.cff`, `CONTRIBUTING.md`, issue templates, `assets/README.md`, and the audit trail in `docs/`.
- **Not in scope**: adding a JS framework or data layer, promotion. (v1.1.0 upgrade, owner-directed: CLI gained `probe` / `fit` and cross-platform font resolution; README sentences that described the old behaviour were updated as approved edits — see `docs/change-report.md` §9.)
- **Publishing**: public repository `KTommy-star/figure-type-match`; no anonymity rules apply.
- **Licensing decision**: code MIT (`LICENSE`), documentation and original illustrations CC BY 4.0; brand marks and third-party components are scoped in [`NOTICE.md`](../NOTICE.md).

## Fixed constraints carried into the art

- Text in SVGs must be outlined (no `<text>` / `font-family`) and fonts must be redistributable (SIL OFL 1.1).
- Canvas must stay transparent (README background shows through) and both themes must be readable on their own.
- Printed values must trace to repository files; illustrations are editorial schematics, not results or screenshots.
- No third-party characters, brands or stock artwork.
