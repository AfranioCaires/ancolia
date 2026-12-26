# Ancolia

A variable monospaced font for code, drawn by Python functions, and its website.

- `packages/font/`: the font, in Python
- `packages/webfont/`: the npm package
- `apps/web/`: the website, in Astro

`README.md` has the commands and the map of the folders; `.github/CONTRIBUTING.md` has the setup.

## Before you finish

Font, from `packages/font/`:

```sh
uv run --no-sync ruff check src tests
uv run --no-sync ruff format src tests
uv run --no-sync pytest
```

Website, from `apps/web/`:

```sh
npm run check
npm run build
```

The website reads `apps/web/src/generated/`. If you changed a drawing or a feature, run `ancolia build --nerd` and `ancolia web-data` first.

## Code

- Group by feature. What several features use goes to `shared/`, which never imports from `features/`.
- Files stay under 200 lines. No `else`: return early.
- Name numbers that carry a meaning. The coordinates of a drawing stay where they are.
- Everything is written in English. Comments only give the reason, never what the code already says.
- Do not edit generated files: `packages/font/dist/`, `apps/web/src/generated/` and `assets/banner.svg`, which `ancolia artwork` writes.

## Drawings

- Look at the result before calling it done: `ancolia build`, then `ancolia proof`, then open `packages/font/dist/proof.html`.
- `packages/font/tests/golden/regular.ttf` holds the approved drawings. Never update it to make a test pass; the maintainer does it after approving the change.
- A glyph is registered under its name or its character: `glyph("plus")`, `glyph("❯")`. A suffix such as `.slash` marks an alternate.
- Codes of our own icons, in `packages/font/src/ancolia/nerd/icons.py`, never change and are never reused.

## Website

- Read `apps/web/DESIGN.md` before changing how it looks.
- Texts live in `apps/web/src/shared/i18n/words/`. A new text needs all six languages.
- Check phones (390 px) and computers (1440 px).

## Git

- Commit, push and open pull requests only when asked to.
- One commit per change that makes sense by itself, never everything at once.
- [Conventional Commits](https://www.conventionalcommits.org), as in `fix(glyphs): center the asterisk`.
- No AI attribution anywhere: no co-author, no "generated with", no session link.
- Version numbers and `CHANGELOG.md` belong to the release workflow.
