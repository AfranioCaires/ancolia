"""Accented letters, derived from Unicode canonical decomposition."""

import unicodedata
from functools import partial

from ancolia.design import Design, glyph
from ancolia.geometry import Outline
from ancolia.glyphs.accents.above import ABOVE
from ancolia.glyphs.accents.placement import case_mark_base, stacked

_CODES = range(0x400, 0x500)
_NOT_DRAWN = "Ѵѵ"
"""Historical letters the font does not have."""
_DOTLESS = {"і": "dotlessi"}


def _accented(d: Design, *, base: str, marks: str, upper: bool) -> Outline:
    return d[base] + stacked(d, marks, case_mark_base(upper))


def _register(code: int) -> None:
    letter, *marks = unicodedata.normalize("NFD", chr(code))
    if not marks or letter in _NOT_DRAWN or not ABOVE.keys() >= set(marks):
        return
    base = _DOTLESS.get(letter, letter)
    draw = partial(_accented, base=base, marks="".join(marks), upper=letter.isupper())
    glyph(chr(code))(draw)


for _code in _CODES:
    _register(_code)
