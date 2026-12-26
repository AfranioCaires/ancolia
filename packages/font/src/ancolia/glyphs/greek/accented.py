"""Letters with tonos and dialytika."""

import unicodedata
from functools import partial

from ancolia.design import Design, Draw, glyph
from ancolia.geometry import Outline
from ancolia.glyphs.accents.above import ABOVE
from ancolia.glyphs.accents.placement import LOWER_MARK_BASE, UPPER_MARK_BASE, stacked

DRAWN_ELSEWHERE = {
    "Ω": "Omega",
    "Δ": "increment",
    "Λ": "Lambda",
    "λ": "lambda",
    "π": "pi",
    "μ": "mu",
}
"""Letters the font already has as mathematical symbols."""

TONOS, DIALYTIKA = "\u0301", "\u0308"


def _accented(d: Design, *, base: str, marks: str, upper: bool) -> Outline:
    if not upper:
        return d[base] + stacked(d, marks, LOWER_MARK_BASE)
    # On a capital the tonos goes to the left corner, as Greek tradition asks.
    if marks == TONOS:
        return d[base] + stacked(d, marks, UPPER_MARK_BASE).shift(-185, 0)
    return d[base] + stacked(d, marks, UPPER_MARK_BASE)


def _register_accented() -> None:
    for code in range(0x386, 0x3CF):
        base, *marks = unicodedata.normalize("NFD", chr(code))
        if not marks or any(mark not in ABOVE for mark in marks):
            continue
        name = DRAWN_ELSEWHERE.get(base, base)
        draw: Draw = partial(_accented, base=name, marks="".join(marks), upper=base.isupper())
        glyph(chr(code))(draw)


_register_accented()
glyph("uni0384")(partial(stacked, marks=TONOS, base=LOWER_MARK_BASE))
glyph("uni0385")(partial(stacked, marks=DIALYTIKA + TONOS, base=LOWER_MARK_BASE))
