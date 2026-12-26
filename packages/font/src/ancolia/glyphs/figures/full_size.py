"""Figures."""

from ancolia.design import CAP_HEIGHT, CENTER, FIGURE_RADIUS, Design, glyph, rotate_180
from ancolia.geometry import JOIN, LEVEL_JOIN, PLUMB_JOIN, Cap, Node, Outline, rounded_rect


def _stroke(d: Design, *nodes: Node, **caps: Cap) -> Outline:
    return d.stroke(*nodes, tension=d.params.figure_tension, **caps)


def _ring(d: Design, x0: float, y0: float, x1: float, y1: float) -> Outline:
    return d.ring(x0, y0, x1, y1, FIGURE_RADIUS, tension=d.params.figure_tension)


@glyph("zero.open")
def _zero_open(d: Design) -> Outline:
    f = d.upper
    return _ring(d, f.left, f.bottom, f.right, f.top)


@glyph("zero")
def _zero(d: Design) -> Outline:
    middle = CAP_HEIGHT / 2
    half_width = d.dense(0.5)
    half_height = 88
    dot = rounded_rect(
        CENTER - half_width,
        middle - half_height,
        CENTER + half_width,
        middle + half_height,
        22 + (half_width - 22) * d.params.softness,
        0.6,
    )
    return d["zero.open"] + dot


@glyph("one")
def _one(d: Design) -> Outline:
    x = 320
    return (
        d.stem(x, 0, CAP_HEIGHT)
        + d.diagonal(
            (125, 530),
            (x, CAP_HEIGHT),
            width=d.weight * 0.9,
            align=(0, 1),
            start=Cap((0, 1)),
            end=PLUMB_JOIN,
        )
        + d.bar(d.upper.bottom, 120, 490)
    )


@glyph("two")
def _two(d: Design) -> Outline:
    f, r = d.upper, FIGURE_RADIUS
    turn = (f.right, 420)
    foot = d.aligned((f.edge_left, 0), turn, -1)
    return _stroke(
        d, (f.left, 505), (f.left, f.top, r), (f.right, f.top, r), (*turn, r), foot, end=LEVEL_JOIN
    ) + d.bar(f.bottom, f.edge_left, f.edge_right)


@glyph("three")
def _three(d: Design) -> Outline:
    f, r = d.upper, FIGURE_RADIUS
    start, joint, waist = f.edge_left + 5, CENTER - 40, 400
    return _stroke(
        d, (start, f.top), (f.right, f.top, r), (f.right, waist, r), (joint, waist)
    ) + _stroke(d, (joint, waist), (f.right, waist, r), (f.right, f.bottom, r), (start, f.bottom))


@glyph("four")
def _four(d: Design) -> Outline:
    f, x, crossbar = d.upper, 400, 250
    return (
        d.stem(x, 0, CAP_HEIGHT)
        + d.diagonal(
            (x + d.weight / 2, CAP_HEIGHT),
            (f.edge_left, crossbar - d.thin / 2),
            width=d.weight * 0.88,
            align=(1, -1),
        )
        + d.bar(crossbar, f.edge_left, f.edge_right)
    )


@glyph("five")
def _five(d: Design) -> Outline:
    f, r = d.upper, FIGURE_RADIUS
    return _stroke(
        d,
        (f.edge_right - 10, f.top),
        (f.left, f.top, d.soft_corner),
        (f.left, 430, d.soft_corner),
        (f.right, 430, r),
        (f.right, f.bottom, r),
        (f.edge_left + 5, f.bottom),
    )


@glyph("six")
def _six(d: Design) -> Outline:
    f, r = d.upper, FIGURE_RADIUS
    return _ring(d, f.left, f.bottom, f.right, 440) + _stroke(
        d, (f.right, f.top - 125), (f.right, f.top, r), (f.left, f.top, r), (f.left, 220), end=JOIN
    )


@glyph("seven")
def _seven(d: Design) -> Outline:
    f = d.upper
    return d.bar(f.top, f.edge_left, f.edge_right) + d.diagonal(
        (f.edge_right, CAP_HEIGHT), (218, 0), width=d.weight * 0.95, align=(1, 0)
    )


@glyph("eight")
def _eight(d: Design) -> Outline:
    f, waist = d.upper, 395
    return _ring(d, f.left + 18, waist, f.right - 18, f.top) + _ring(
        d, f.left, f.bottom, f.right, waist
    )


@glyph("nine")
def _nine(d: Design) -> Outline:
    return rotate_180(d["six"], CAP_HEIGHT / 2)
