"""Signs that keep their drawing and only move closer."""

from itertools import pairwise

from fontTools.agl import UV2AGL

from ancolia.design import ADVANCE, MATH_AXIS, X_HEIGHT, Design
from ancolia.geometry import Outline

_DOTS = set(":.;,")
_OPERATORS = set("<>=-+*~|")

_SMALLEST_GAP = 55
_KEPT_SPACE = 0.25
"""How much of the natural space between two signs is kept."""
_KEPT_SPACE_BETWEEN_DOTS = 0.57
"""Dots sit next to letters: too close together, they would open a hole on both sides."""

_DIAGONAL_PAIRS = {
    "//": 90,
    "\\\\": 90,
    "/\\": 145,
    "\\/": 145,
    "</": 40,
    "/>": 40,
    "*/": 40,
    "/*": 40,
    "ww": 110,
}
"""How much closer to bring pairs whose box is much larger than their stroke."""


def respaced(d: Design, span: float, *, text: str) -> Outline:
    """Brings the signs closer until the gap between them looks alike in every sequence."""
    shapes = [_sign(d, char, text) for char in text]
    boxes = [shape.bounds for shape in shapes]
    positions = [0.0]
    for (left, right), pair in zip(pairwise(boxes), map("".join, pairwise(text)), strict=True):
        positions.append(positions[-1] + _step(left[2], right[0], pair))
    ink = boxes[0][0], positions[-1] + boxes[-1][2]
    start = (span - ink[0] - ink[1]) / 2
    return sum(
        (shape.shift(start + x) for shape, x in zip(shapes, positions, strict=True)), Outline()
    )


def _step(left_edge: float, right_edge: float, pair: str) -> float:
    """From one sign to the next; `*_edge` are the facing edges, each inside its own cell."""
    natural = ADVANCE - left_edge + right_edge
    gap = _SMALLEST_GAP + _kept_space(pair) * natural - _DIAGONAL_PAIRS.get(pair, 0)
    return min(ADVANCE, left_edge - right_edge + gap)


def _kept_space(pair: str) -> float:
    if set(pair) <= _DOTS:
        return _KEPT_SPACE_BETWEEN_DOTS
    return _KEPT_SPACE


def _sign(d: Design, char: str, text: str) -> Outline:
    """A colon next to an operator rises to its axis."""
    shape = d[UV2AGL[ord(char)]]
    if char == ":" and _OPERATORS & set(text):
        return shape.shift(0, MATH_AXIS - X_HEIGHT / 2)
    return shape
