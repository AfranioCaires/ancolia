"""Writes the font files to `dist/`."""

from collections.abc import Iterator, Mapping, Sequence
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from fontTools.ttLib import TTFont

from ancolia.design.axes import AXES, DEFAULT
from ancolia.nerd.brands import load_brands
from ancolia.nerd.collection import load_symbols
from ancolia.nerd.merge import FAMILY_SUFFIX, add_symbols
from ancolia.opentype.hinting import autohint
from ancolia.opentype.naming import set_style
from ancolia.opentype.static import compile_static
from ancolia.opentype.styles import FAMILY, REGULAR, STATIC_STYLES, Style, file_stem
from ancolia.opentype.variable import compile_variable
from ancolia.paths import DIST

NERD_FAMILY = f"{FAMILY} {FAMILY_SUFFIX}"

_VARIABLE_STEM = f"{FAMILY.replace(' ', '')}[{','.join(axis.tag for axis in AXES)}]"
VARIABLE_FONT = DIST / f"{_VARIABLE_STEM}.ttf"
NERD_FONT = DIST / f"{file_stem(NERD_FAMILY, REGULAR)}.ttf"


def build_family(*, nerd: bool) -> Iterator[Path]:
    """Yields each file as soon as it is written."""
    yield from _save_for_web(compile_variable(), _VARIABLE_STEM)
    if nerd:
        # Downloaded once here, before each process needs them.
        load_symbols()
        load_brands()
    with ProcessPoolExecutor(max_workers=len(STATIC_STYLES)) as pool:
        jobs = [pool.submit(_build_static, style, nerd) for style in STATIC_STYLES]
        for job in jobs:
            yield from job.result()


def _build_static(style: Style, nerd: bool) -> list[Path]:
    font = autohint(compile_static(TTFont(VARIABLE_FONT), style))
    files = [_save(font, file_stem(FAMILY, style))]
    if nerd:
        files.append(_save(_with_symbols(font, NERD_FAMILY, style), file_stem(NERD_FAMILY, style)))
    return files


def build_custom(
    name: str, axes: Mapping[str, float], features: Sequence[str], *, nerd: bool
) -> list[Path]:
    """One font with the chosen axes and features as its default drawing."""
    style = Style(REGULAR.name, {**DEFAULT, **axes})
    font = autohint(compile_static(compile_variable(), style, name, features))
    if nerd:
        return [_save(_with_symbols(font, name, style), file_stem(name, style))]
    return _save_for_web(font, file_stem(name, style))


def _with_symbols(font: TTFont, family: str, style: Style) -> TTFont:
    result = add_symbols(font, load_symbols(), load_brands())
    set_style(result, family, style)
    return result


def _save_for_web(font: TTFont, stem: str) -> list[Path]:
    return [_save(font, stem), _save(font, stem, flavor="woff2")]


def _save(font: TTFont, stem: str, flavor: str | None = None) -> Path:
    DIST.mkdir(exist_ok=True)
    font.flavor = flavor
    target = DIST / f"{stem}.{flavor or 'ttf'}"
    font.save(target)
    return target
