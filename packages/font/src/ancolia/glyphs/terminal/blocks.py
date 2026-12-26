"""Block elements: parts of the cell filled with ink."""

from collections.abc import Callable
from functools import partial
from itertools import product

from ancolia.design import ADVANCE, LINE_BOTTOM, Design, glyph
from ancolia.geometry import Outline, rect
from ancolia.glyphs.terminal.cell import HEIGHT

type Box = tuple[float, float, float, float]
"""x0, y0, x1, y1 in fractions of the cell, from its bottom left corner."""

_SHADE_COLUMNS, _SHADE_ROWS = 6, 12
_EIGHTHS = 8

_UPPER_HALF, _RIGHT_HALF = 0x2580, 0x2590


def _filled(_: Design, *, boxes: tuple[Box, ...]) -> Outline:
    shape = Outline()
    for x0, y0, x1, y1 in boxes:
        shape += rect(
            x0 * ADVANCE, LINE_BOTTOM + y0 * HEIGHT, x1 * ADVANCE, LINE_BOTTOM + y1 * HEIGHT
        )
    return shape


def _is_light(column: int, row: int) -> bool:
    return _is_medium(column, row) and row % 2 == 0


def _is_medium(column: int, row: int) -> bool:
    return (column + row) % 2 == 0


def _is_dark(column: int, row: int) -> bool:
    return _is_medium(column, row) or row % 2 == 0


def _shade(is_inked: Callable[[int, int], bool]) -> tuple[Box, ...]:
    return tuple(
        (
            column / _SHADE_COLUMNS,
            row / _SHADE_ROWS,
            (column + 1) / _SHADE_COLUMNS,
            (row + 1) / _SHADE_ROWS,
        )
        for column, row in product(range(_SHADE_COLUMNS), range(_SHADE_ROWS))
        if is_inked(column, row)
    )


_UPPER_LEFT, _UPPER_RIGHT = (0, 0.5, 0.5, 1), (0.5, 0.5, 1, 1)
_LOWER_LEFT, _LOWER_RIGHT = (0, 0, 0.5, 0.5), (0.5, 0, 1, 0.5)

_LOWER_EIGHTHS = {
    _UPPER_HALF + eighth: ((0, 0, 1, eighth / _EIGHTHS),) for eighth in range(1, _EIGHTHS + 1)
}
_LEFT_EIGHTHS = {
    _RIGHT_HALF - eighth: ((0, 0, eighth / _EIGHTHS, 1),) for eighth in range(1, _EIGHTHS)
}
_BLOCKS: dict[int, tuple[Box, ...]] = {
    _UPPER_HALF: ((0, 0.5, 1, 1),),
    _RIGHT_HALF: ((0.5, 0, 1, 1),),
    0x2591: _shade(_is_light),
    0x2592: _shade(_is_medium),
    0x2593: _shade(_is_dark),
    0x2594: ((0, 7 / 8, 1, 1),),
    0x2595: ((7 / 8, 0, 1, 1),),
    0x2596: (_LOWER_LEFT,),
    0x2597: (_LOWER_RIGHT,),
    0x2598: (_UPPER_LEFT,),
    0x2599: (_UPPER_LEFT, _LOWER_LEFT, _LOWER_RIGHT),
    0x259A: (_UPPER_LEFT, _LOWER_RIGHT),
    0x259B: (_UPPER_LEFT, _UPPER_RIGHT, _LOWER_LEFT),
    0x259C: (_UPPER_LEFT, _UPPER_RIGHT, _LOWER_RIGHT),
    0x259D: (_UPPER_RIGHT,),
    0x259E: (_UPPER_RIGHT, _LOWER_LEFT),
    0x259F: (_UPPER_RIGHT, _LOWER_LEFT, _LOWER_RIGHT),
}

for _code, _boxes in (_LOWER_EIGHTHS | _LEFT_EIGHTHS | _BLOCKS).items():
    glyph(f"uni{_code:04X}", slants=False)(partial(_filled, boxes=_boxes))
