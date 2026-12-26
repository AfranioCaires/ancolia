"""Finds the centre line of a stroke from the edge it has to touch."""

from ancolia.geometry import LEVEL, Cap, Pen, Point, half_run

_HORIZONTAL = (1, 0)

# The width of a cut depends on the angle, which depends on the centre: a few rounds settle it.
_CENTER_ROUNDS = 6
_DIAGONAL_ROUNDS = 4


def center_of(point: Point, towards: Point, side: int, pen: Pen, cap: Cap = LEVEL) -> Point:
    """Centre of the stroke whose edge goes through `point`.

    `side` is 1 when `point` is on the right (or top) edge, and -1 on the opposite one.
    """
    line, center = cap.line or _HORIZONTAL, point
    for _ in range(_CENTER_ROUNDS):
        run = half_run(center, towards, pen, line)
        center = (point[0] - side * run * line[0], point[1] - side * run * line[1])
    return center


def align_diagonal(
    a: Point, b: Point, sides: tuple[int, int], pen: Pen, caps: tuple[Cap, Cap]
) -> tuple[Point, Point]:
    """Centres of both ends of a diagonal; side 0 keeps the point as given."""
    first, last = a, b
    for _ in range(_DIAGONAL_ROUNDS):
        if sides[0]:
            first = center_of(a, last, sides[0], pen, caps[0])
        if sides[1]:
            last = center_of(b, first, sides[1], pen, caps[1])
    return first, last
