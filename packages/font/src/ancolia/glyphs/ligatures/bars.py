"""Signs made of long bars."""

from ancolia.design import ADVANCE, CENTER, MATH_AXIS, Design, mirror
from ancolia.geometry import Outline
from ancolia.glyphs.ligatures.registry import MARGIN
from ancolia.glyphs.math.operators import EQUAL_GAP

_BAR_MARGIN = MARGIN + 10
_BAR_GAPS = {2: EQUAL_GAP, 3: 160}
"""Distance from the outer bars to the mathematical axis, by number of bars."""
_STRIKE_RUN, _STRIKE_BOTTOM, _STRIKE_TOP = 130, 30, 630

_INEQUALITY_STRETCH = 1.25

_TRIANGLE_HEIGHT, _TRIANGLE_DEPTH = 250, 400
_TRIANGLE_BAR_STEP, _TRIANGLE_BAR_EXCESS = 170, 30

_HASH_BARS = (250, 480)
_HASH_OVERHANG = 70
_RAIL_OVERHANG = 120
_RAIL_PULLS = {"plus": 60, "hyphen": 40, "numbersign": 40}
"""How much closer than a cell the repeated signs sit."""


def bars(d: Design, span: float, *, count: int, struck: bool) -> Outline:
    gap = _BAR_GAPS[count]
    heights = [MATH_AXIS + gap - i * 2 * gap / (count - 1) for i in range(count)]
    shape = sum((d.bar(y, _BAR_MARGIN, span - _BAR_MARGIN) for y in heights), Outline())
    if not struck:
        return shape
    bottom, top = (
        (span / 2 - _STRIKE_RUN, _STRIKE_BOTTOM),
        (span / 2 + _STRIKE_RUN, _STRIKE_TOP),
    )
    return shape + d.stroke(bottom, top, width=d.weight * 0.95)


def inequality(d: Design, span: float, *, name: str) -> Outline:
    return d[name].shift(-CENTER).transform(_INEQUALITY_STRETCH, 0, 0, 1, span / 2, 0)


def triangle(d: Design, span: float, *, text: str) -> Outline:
    """`|>` becomes a triangle; each further `|`, a bar behind it."""
    if text.startswith("<"):
        return mirror(_right_triangle(d, span, text.count("|") - 1), span)
    return _right_triangle(d, span, text.count("|") - 1)


def _right_triangle(d: Design, span: float, bars_behind: int) -> Outline:
    width, tail = d.dense(0.95), bars_behind * _TRIANGLE_BAR_STEP
    left = (span - _TRIANGLE_DEPTH - tail) / 2
    base, bottom, top = left + tail, MATH_AXIS - _TRIANGLE_HEIGHT, MATH_AXIS + _TRIANGLE_HEIGHT
    shape = d.stroke(
        (base, bottom), (base, top), (base + _TRIANGLE_DEPTH, MATH_AXIS), closed=True, width=width
    )
    for i in range(bars_behind):
        x = left + i * _TRIANGLE_BAR_STEP
        shape += d.stem(x, bottom - _TRIANGLE_BAR_EXCESS, top + _TRIANGLE_BAR_EXCESS, width)
    return shape


def rails(d: Design, span: float, *, name: str, count: int) -> Outline:
    pull = _RAIL_PULLS[name]
    shifts = [i * (ADVANCE - pull) + (count - 1) * pull / 2 for i in range(count)]
    signs = sum((d[name].shift(x) for x in shifts), Outline())
    if name == "numbersign":
        return signs + _hash_rails(d, shifts[0], shifts[-1])
    end = shifts[-1] + ADVANCE - _RAIL_OVERHANG
    return signs + d.bar(MATH_AXIS, shifts[0] + _RAIL_OVERHANG, end)


def _hash_rails(d: Design, first: float, last: float) -> Outline:
    start, end = first + _HASH_OVERHANG, last + ADVANCE - _HASH_OVERHANG
    return sum((d.bar(y, start, end, d.dense(0.82)) for y in _HASH_BARS), Outline())
