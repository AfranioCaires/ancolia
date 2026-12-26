<p align="center">
  <a href="https://ancolia.afran.io"><img src="assets/banner.svg" width="100%" alt="Ancolia Mono: a variable font for code"></a>
</p>

<p align="center">
  <a href="https://ancolia.afran.io">Website</a> ·
  <a href="https://github.com/AfranioCaires/ancolia/releases/latest">Download</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href=".github/CONTRIBUTING.md">Contributing</a>
</p>

Ancolia Mono is a monospaced variable font for code. Every letter is drawn by a function, so each axis changes the whole font at once.

- [Install](#install)
- [Axes](#axes)
- [Features](#features)
- [Build it yourself](#build-it-yourself)
- [How the code is organized](#how-the-code-is-organized)
- [Icons](#icons)
- [License](#license)

## Highlights

| | |
|---|---|
| **Four axes** | Weight, slant, roundness and squareness, all continuous |
| **Ligatures** | 167 on by default, such as `->`, `=>`, `!=` and `===`, and 16 more for specific languages |
| **Alternates** | 24 character variants and 7 stylistic sets |
| **Context** | `12:30` lines up the colon, `1920x1080` becomes a multiplication |
| **Languages** | More than 700, in Latin, Cyrillic and Greek |
| **Terminal** | Boxes, blocks and separators that join without gaps |
| **Nerd Font** | A version with more than 10,000 icons and up-to-date brand logos |

## Install

**On your computer.** Download the [latest release](https://github.com/AfranioCaires/ancolia/releases/latest) and install the TTF files. Pick `AncoliaMonoNerdFont` if your terminal prompt uses icons.

**On the web.**

```sh
npm i ancolia-mono
```

```css
@import "ancolia-mono";
```

```css
code {
  font-family: "Ancolia Mono", monospace;
  font-weight: 450;
  font-variation-settings: "SQAR" 60;
  font-feature-settings: "cv01";
}
```

## Axes

| Axis | Tag | From | To | Default |
|---|---|---|---|---|
| Weight | `wght` | 200 | 800 | 400 |
| Slant | `slnt` | -10 | 0 | 0 |
| Roundness | `ROND` | 0 | 100 | 0 |
| Squareness | `SQAR` | 0 | 100 | 0 |

Any number in the range works, such as 450 or 437.

## Features

<details>
<summary>All OpenType features</summary>

| Feature | Effect |
|---|---|
| `cv01`, `zero` | Slashed zero |
| `cv02` | Open zero |
| `cv03` | Single-story `a` |
| `cv04` | `l` without serif |
| `cv05` | `r` with serif |
| `cv06` | `@` on the baseline |
| `cv07` | `i` with tail |
| `cv08` | Straight `y` |
| `cv09` | Double-story `g` |
| `cv10` | Backslashed zero |
| `cv11` | `1` without base |
| `cv12` | Flat-top `3` |
| `cv13` | Open `4` |
| `cv14` | Diagonal `6` and `9` |
| `cv15` | Crossed `7` |
| `cv16` | `J` without bar |
| `cv17` | Deep-vertex `M` |
| `cv18` | Straight-tail `Q` |
| `cv19` | Epsilon `&` |
| `cv20` | Full-stroke `$` |
| `cv21` | Six-arm `*` |
| `cv22` | Slanted `#` |
| `cv23` | Broken vertical bar |
| `cv24` | Square braces and parentheses |
| `ss01` | Technical: `cv01`, `cv05` and `cv15` |
| `ss02` | Simple: `cv02`, `cv03` and `cv04` |
| `ss03` | `>-`, `\|-`, `\|=` and the like, and `/=` as not equal (Haskell) |
| `ss04` | `~=` as not equal (Lua) |
| `ss05` | `<>` as not equal, `(*` and `*)` (SQL and ML) |
| `ss06` | Handwritten: `cv03`, `cv04`, `cv07`, `cv08` and `cv13` |
| `ss07` | Diagonal: `cv10`, `cv12`, `cv14` and `cv22` |
| `case` | Punctuation and operators at capital height |
| `frac`, `numr`, `dnom` | Fractions |
| `sups`, `subs`, `ordn` | Superscripts, subscripts and ordinals |
| `locl` | Comma instead of cedilla in Romanian |
| `calt` | Ligatures and contextual adjustments, on by default |

</details>

## Build it yourself

You need [git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```sh
git clone https://github.com/AfranioCaires/ancolia
cd ancolia/packages/font
uv venv
uv pip install -e .
uv run --no-sync ancolia custom "My Ancolia" --axis wght=450 --feature cv03
```

The font is written to `packages/font/dist/`, with your choices already set. Add `--nerd` to include the icons.

| Command | What it does |
|---|---|
| `ancolia build` | Writes the variable font, in TTF and WOFF2, and the four static ones |
| `ancolia build --nerd` | Also writes the Nerd Font version; downloads the icons the first time |
| `ancolia custom NAME` | Writes one font with your choices already set |
| `ancolia proof` | Writes `dist/proof.html`, to review the drawings in a browser |
| `ancolia web-data` | Writes the data and the fonts the website reads |
| `ancolia artwork` | Writes the images of this README |

## How the code is organized

```
packages/font/       the font, in Python
  src/ancolia/
    geometry/        strokes and outlines; knows nothing about letters
    design/          axes, guides, the pen and the registry of glyphs
    glyphs/          one drawing per function, grouped by script and kind
    opentype/        drawings -> variable font -> static fonts, and their features
    nerd/            the Nerd Font version
    web_data/        what the website reads
    proof/           the proof page
    artwork/         the images of this README
  tests/             metrics, ligatures and approved drawings
packages/webfont/    the npm package
apps/web/            the website, in Astro
  src/pages/         the page, the 404, the share image and llms.txt
  src/features/      one folder per part of the page: markup, styles and behavior together
  src/shared/        what several features use
```

A glyph is a function registered under its name, or under the character itself, such as `❯`. That gives the Unicode code, and a suffix such as `.slash` marks an alternate:

```python
@glyph("plus")
def _plus(d: Design) -> Outline:
    return d.bar(MATH_AXIS, 100, 500) + d.stem(CENTER, 130, 530)
```

[CONTRIBUTING.md](.github/CONTRIBUTING.md) explains how to run the tests and the website.

## Icons

The Nerd Font version includes the symbols of [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts), which gathers sets by many authors, each under [its own license](https://github.com/ryanoasis/nerd-fonts/blob/master/license-audit.md). Brands that [Simple Icons](https://github.com/simple-icons/simple-icons) offers under a free license come from there, because logos change faster than Nerd Fonts is released. Brands belong to their owners.

Is one missing? [Request an icon](https://github.com/AfranioCaires/ancolia/issues/new?template=icon_request.yml).

## License

[MIT](LICENSE). Use it, change it and share it, in commercial products too, as long as the license notice stays. The icons of the Nerd Font version follow the licenses of their projects.
