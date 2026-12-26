"""Marks that stand alone: combining ones, which take no cell, and spacing ones."""

from functools import partial

from ancolia.design import ADVANCE, Design, glyph
from ancolia.geometry import Outline
from ancolia.glyphs.accents.above import ABOVE, Mark
from ancolia.glyphs.accents.below import BELOW, cedilla, ogonek
from ancolia.glyphs.accents.placement import LOWER_MARK_BASE, stacked


def _over_previous_cell(d: Design, *, mark: Mark, y: float) -> Outline:
    return mark(d).shift(-ADVANCE, y)


def _register_combining() -> None:
    for group, y in ((ABOVE, LOWER_MARK_BASE), (BELOW, 0)):
        for char, mark in group.items():
            draw = partial(_over_previous_cell, mark=mark, y=y)
            glyph(f"uni{ord(char):04X}", advance=0)(draw)


SPACING_MARKS = {
    "acute": "\u0301",
    "circumflex": "\u0302",
    "tilde": "\u0303",
    "macron": "\u0304",
    "breve": "\u0306",
    "dotaccent": "\u0307",
    "dieresis": "\u0308",
    "ring": "\u030a",
    "hungarumlaut": "\u030b",
    "caron": "\u030c",
}


def _register_spacing() -> None:
    for name, char in SPACING_MARKS.items():
        glyph(name)(partial(stacked, marks=char, base=LOWER_MARK_BASE))
    glyph("cedilla")(cedilla)
    glyph("ogonek")(ogonek)


_register_combining()
_register_spacing()
