"""Where a mark sits on each letter."""

from ancolia.design import CAP_HEIGHT, Design
from ancolia.geometry import Outline
from ancolia.glyphs.accents.above import ABOVE, MARK_HEIGHT

LOWER_MARK_BASE = 615
UPPER_MARK_BASE = CAP_HEIGHT + 55
_TALL_MARK_BASE = CAP_HEIGHT + 85
_T_MARK_BASE = 745

_TALL_LETTERS = "bdfhkl"
_WIDE_CAPITALS = "ÆØ"

MARK_GAP = 30
"""White space between two stacked marks."""
_STACK_CEILING = 955
_STACK_HEIGHT = 290
_NARROWEST_MARK = 0.55


def mark_base(letter: str) -> float:
    if letter == "t":
        return _T_MARK_BASE
    if letter in _TALL_LETTERS:
        return _TALL_MARK_BASE
    return case_mark_base(letter.isupper() or letter in _WIDE_CAPITALS)


def case_mark_base(upper: bool) -> float:
    if upper:
        return UPPER_MARK_BASE
    return LOWER_MARK_BASE


def stacked(d: Design, marks: str, base: float) -> Outline:
    """One mark keeps its size; two share the room up to the top of the line."""
    if len(marks) == 1:
        return ABOVE[marks](d).shift(0, base)
    room = min(_STACK_CEILING - base, _STACK_HEIGHT)
    scale = min(room / (2 * MARK_HEIGHT + MARK_GAP), 1)
    low, high = (_squeezed(ABOVE[mark](d), scale) for mark in marks)
    return low.shift(0, base) + high.shift(0, base + (MARK_HEIGHT + MARK_GAP) * scale)


def _squeezed(mark: Outline, scale: float) -> Outline:
    """Shrinks a mark, less in width than in height, around the centre of the cell."""
    width = _NARROWEST_MARK + (1 - _NARROWEST_MARK) * scale
    return mark.transform(width, 0, 0, scale, 135 * (1 - scale), 0)
