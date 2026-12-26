"""Box drawing: every character is read from its Unicode name."""

import unicodedata
from functools import partial

from ancolia.design import ADVANCE, CENTER, LINE_BOTTOM, LINE_TOP, Design, Draw, glyph
from ancolia.geometry import CIRCLE_TENSION, JOIN, Outline, Pen, polygon, rect, stroke
from ancolia.glyphs.terminal.arms import Arms, draw_arm, parse_arms
from ancolia.glyphs.terminal.cell import HEAVY, HEIGHT, LIGHT, MIDDLE

_CODES = range(0x2500, 0x2580)
_NAME_PREFIX = "BOX DRAWINGS "

_DASHES = {"DOUBLE": 2, "TRIPLE": 3, "QUADRUPLE": 4}
_THICKNESS = {"LIGHT": LIGHT, "HEAVY": HEAVY}
_DASH_GAP = 0.3
"""White space after each dash, relative to its step."""
_DIAGONAL_RUN = LIGHT * 0.56
"""Half the width of a diagonal where it meets the edge of the cell."""


def _box(_: Design, *, arms: Arms) -> Outline:
    return sum((draw_arm(arms, direction) for direction in arms), Outline())


def _dashes(length: float, count: int, thickness: float) -> Outline:
    half, step = thickness / 2, length / count
    gap = step * _DASH_GAP
    return sum(
        (rect(i * step + gap / 2, -half, (i + 1) * step - gap / 2, half) for i in range(count)),
        Outline(),
    )


def _horizontal_dashes(_: Design, *, count: int, thickness: float) -> Outline:
    return _dashes(ADVANCE, count, thickness).shift(0, MIDDLE)


def _vertical_dashes(_: Design, *, count: int, thickness: float) -> Outline:
    return _dashes(HEIGHT, count, thickness).transform(0, 1, -1, 0, CENTER, LINE_BOTTOM)


def _arc(_: Design, *, x: float, y: float) -> Outline:
    nodes = [(x, MIDDLE), (CENTER, MIDDLE, CENTER), (CENTER, y)]
    return stroke(nodes, Pen(LIGHT, 1), CIRCLE_TENSION, start=JOIN, end=JOIN)


def _rising(_: Design) -> Outline:
    return polygon(
        (-_DIAGONAL_RUN, LINE_BOTTOM),
        (ADVANCE - _DIAGONAL_RUN, LINE_TOP),
        (ADVANCE + _DIAGONAL_RUN, LINE_TOP),
        (_DIAGONAL_RUN, LINE_BOTTOM),
    )


def _falling(_: Design) -> Outline:
    return polygon(
        (-_DIAGONAL_RUN, LINE_TOP),
        (_DIAGONAL_RUN, LINE_TOP),
        (ADVANCE + _DIAGONAL_RUN, LINE_BOTTOM),
        (ADVANCE - _DIAGONAL_RUN, LINE_BOTTOM),
    )


def _cross(d: Design) -> Outline:
    return _rising(d) + _falling(d)


_ARC_ENDS = {"RIGHT": ADVANCE, "LEFT": 0, "UP": LINE_TOP, "DOWN": LINE_BOTTOM}
_DIAGONALS = {
    "UPPER RIGHT TO LOWER LEFT": _rising,
    "UPPER LEFT TO LOWER RIGHT": _falling,
    "CROSS": _cross,
}
_DASHED = {"HORIZONTAL": _horizontal_dashes, "VERTICAL": _vertical_dashes}


def _drawing_of(description: str) -> Draw:
    style, *words = description.split()
    if "DASH" in words:
        draw = _DASHED[words[-1]]
        return partial(draw, count=_DASHES[words[0]], thickness=_THICKNESS[style])
    if "ARC" in words:
        vertical, horizontal = words[-3], words[-1]
        return partial(_arc, x=_ARC_ENDS[horizontal], y=_ARC_ENDS[vertical])
    if "DIAGONAL" in words:
        return _DIAGONALS[description.partition("DIAGONAL ")[2]]
    return partial(_box, arms=parse_arms(description))


for _code in _CODES:
    _description = unicodedata.name(chr(_code)).removeprefix(_NAME_PREFIX)
    glyph(f"uni{_code:04X}", slants=False)(_drawing_of(_description))
