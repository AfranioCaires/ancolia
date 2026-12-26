# Contributing

Thank you for helping. Bugs, missing icons and missing languages are best reported with one of the [issue templates](https://github.com/AfranioCaires/ancolia/issues/new/choose). For a new feature or a change to a drawing, open an issue before writing code.

## The font

The font lives in `packages/font/`; run these commands there. You need Python 3.12 or later and [uv](https://docs.astral.sh/uv/).

```sh
uv venv
uv pip install -e ".[dev]"
uv run --no-sync ancolia build
uv run --no-sync ancolia proof
```

Before opening a pull request:

```sh
uv run --no-sync ruff check src tests
uv run --no-sync ruff format src tests
uv run --no-sync pytest
```

A test compares each letter with the approved drawings in `packages/font/tests/golden/`. If you change a drawing on purpose, it fails: attach before and after pictures to the pull request, and leave `packages/font/tests/golden/` as it is. A maintainer updates it once the drawing is approved.

## The website

`apps/web/` is an [Astro](https://astro.build) project. Its data and fonts come from the font itself, so generate them first, from `packages/font/`. You need Node.js 24.

```sh
uv pip install -e ".[web]"
uv run --no-sync ancolia build --nerd
uv run --no-sync ancolia web-data
cd ../../apps/web
npm install
npm run dev
```

`npm run check` runs the formatter, the linter and the type checker. Texts live in `apps/web/src/shared/i18n/words/`, one file per language; the types fail if a language misses one.

## Code style

The linters enforce most of this:

- Group code by feature, not by kind of file. What several features use goes to `shared/`.
- Keep files under 200 lines.
- Return early instead of using `else`.
- Name numbers that carry a meaning. The coordinates of a drawing are the drawing, and stay where they are.
- Write comments only for what the code cannot say: the reason.

## Adding an icon

Add it to `packages/font/src/ancolia/nerd/icons.py` with its address and license, under the next free code. A code never changes and is never reused.

## Commits

Commit messages and pull request titles follow [Conventional Commits](https://www.conventionalcommits.org). Pull requests are squashed, so the title becomes the commit and an entry in the changelog.

```
feat(glyphs): add the Vietnamese dong sign
fix(site): keep the search open on phones
docs: explain how to add an icon
```

| Type | Use it for | Raises |
|---|---|---|
| `feat` | Something new for people who use the font or the website | Minor version |
| `fix` | A correction | Patch version |
| `perf` | Smaller or faster | Patch version |
| `docs`, `refactor`, `test`, `build`, `ci`, `chore` | Everything else | Nothing |

Add `!` after the type when a change breaks something, such as removing a feature tag: `feat(opentype)!: drop cv06`.

## Releases

Every change on `main` updates a release pull request with the next version and its changelog. Merging it creates the tag, the GitHub release with the fonts, and the npm package. Never edit version numbers or `CHANGELOG.md` by hand.
