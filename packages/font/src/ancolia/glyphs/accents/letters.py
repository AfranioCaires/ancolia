"""Accented Latin letters, derived from Unicode canonical decomposition."""

import unicodedata
from collections.abc import Iterable
from functools import partial
from itertools import chain

from fontTools.agl import UV2AGL

from ancolia.design import ADVANCE, CAP_HEIGHT, CENTER, X_HEIGHT, Design, glyph
from ancolia.geometry import JOIN, LEVEL, Outline
from ancolia.glyphs.accents.above import ABOVE
from ancolia.glyphs.accents.below import BELOW, comma_below
from ancolia.glyphs.accents.placement import LOWER_MARK_BASE, mark_base, stacked
from ancolia.glyphs.latin.lowercase.stems import I_STEM, J_STEM

_CODES = tuple(chain(range(0xC0, 0x250), range(0x1E00, 0x1F00)))
"""From Latin-1 to Latin Extended Additional, which includes Vietnamese."""

_CARON, _HORN = "\u030c", "\u031b"
_CEDILLA, _COMMA_BELOW = "\u0327", "\u0326"
_KNOWN_MARKS = ABOVE.keys() | BELOW.keys() | {_HORN}

_APOSTROPHES = {"d": (-60, 555), "t": (0, 420), "l": (0, 440), "L": (0, 400)}
"""Tall letters whose caron becomes an apostrophe: shift of the letter, position of the mark."""
_COMMA_CEDILLA = "gklnrGKLNR"
"""Letters whose cedilla is drawn as a comma."""

_NAMES = {"æ": "ae", "Æ": "AE", "ø": "oslash", "Ø": "Oslash"}
_ALTERNATES = {
    "a": "single",
    "g": "double",
    "i": "hook",
    "l": "tail",
    "r": "slab",
    "y": "straight",
    "J": "barless",
}
"""Letters with an alternate that must exist accented too."""
_DOTTED = {"i": I_STEM - CENTER, "j": J_STEM - CENTER - 20}
"""Letters that lose their dot under a mark, and how far their stem is from the centre."""


def _accented(d: Design, *, base: str, letter: str, marks: str) -> Outline:
    above = "".join(mark for mark in marks if mark in ABOVE)
    below = "".join(mark for mark in marks if mark in BELOW)
    if above == _CARON and letter in _APOSTROPHES:
        recess, x = _APOSTROPHES[letter]
        return d[base].shift(recess) + _apostrophe(d, x)
    if below == _CEDILLA and letter == "g":
        return d[base] + _turned_comma(d)
    if below == _CEDILLA and letter in _COMMA_CEDILLA:
        below = _COMMA_BELOW
    shape = d[_without_dot(base, letter, above)]
    if _HORN in marks:
        shape += _horn(d, letter)
    if above:
        shape += stacked(d, above, mark_base(letter)).shift(_DOTTED.get(letter, 0))
    return sum((BELOW[mark](d) for mark in below), shape)


def _without_dot(base: str, letter: str, marks: str) -> str:
    if marks and letter in _DOTTED:
        return base.replace(letter, f"dotless{letter}", 1)
    return base


def _horn(d: Design, letter: str) -> Outline:
    top = {True: CAP_HEIGHT, False: X_HEIGHT}[letter.isupper()]
    x, y = 592 - d.dense(0.75) / 2, top - d.thin / 2
    return d.stroke((460, y), (x, y, 60), (x, y + 125), width=d.dense(0.75), start=JOIN)


def _apostrophe(d: Design, x: float) -> Outline:
    top, bottom = (x + 14, CAP_HEIGHT + 40), (x - 14, CAP_HEIGHT - 130)
    return d.stroke(top, bottom, width=d.dense(0.85), start=LEVEL, end=LEVEL)


def _turned_comma(d: Design) -> Outline:
    """The cedilla of `g`, which moves above it to stay clear of the tail."""
    turned = comma_below(d).transform(-1, 0, 0, -1, ADVANCE, 0)
    return turned.shift(0, LOWER_MARK_BASE - 75)


def _is_drawable(letter: str, marks: Iterable[str]) -> bool:
    return bool(marks) and (letter.isascii() or letter in _NAMES) and set(marks) <= _KNOWN_MARKS


def _register(code: int) -> None:
    letter, *marks = unicodedata.normalize("NFD", chr(code))
    if not _is_drawable(letter, marks):
        return
    name, base = UV2AGL.get(code, f"uni{code:04X}"), _NAMES.get(letter, letter)
    draw = partial(_accented, letter=letter, marks="".join(marks))
    glyph(name)(partial(draw, base=base))
    if suffix := _ALTERNATES.get(letter):
        glyph(f"{name}.{suffix}")(partial(draw, base=f"{base}.{suffix}"))


for _code in _CODES:
    _register(_code)
