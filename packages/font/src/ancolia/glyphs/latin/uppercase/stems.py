"""Capitals built from stems and bars."""

from ancolia.design import CAP_HEIGHT, CENTER, Design, glyph, mirror
from ancolia.geometry import JOIN, Outline

CROSSBAR = 385


def left_stem(d: Design) -> Outline:
    return d.stem(d.upper.left, 0, CAP_HEIGHT)


@glyph("E")
def _e(d: Design) -> Outline:
    f = d.upper
    return (
        left_stem(d)
        + d.bar(f.top, f.left, f.edge_right, start=JOIN)
        + d.bar(CROSSBAR, f.left, f.edge_right - 40, start=JOIN)
        + d.bar(f.bottom, f.left, f.edge_right, start=JOIN)
    )


@glyph("F")
def _f(d: Design) -> Outline:
    f = d.upper
    return (
        left_stem(d)
        + d.bar(f.top, f.left, f.edge_right, start=JOIN)
        + d.bar(370, f.left, f.edge_right - 40, start=JOIN)
    )


@glyph("H")
def _h(d: Design) -> Outline:
    f = d.upper
    stem = left_stem(d)
    return stem + mirror(stem) + d.bar(CROSSBAR, f.left, f.right, start=JOIN, end=JOIN)


@glyph("I")
def _i(d: Design) -> Outline:
    return (
        d.stem(CENTER, 0, CAP_HEIGHT)
        + d.bar(d.upper.top, 130, 470)
        + d.bar(d.upper.bottom, 130, 470)
    )


@glyph("L")
def _l(d: Design) -> Outline:
    return left_stem(d) + d.bar(d.upper.bottom, d.upper.left, d.upper.edge_right, start=JOIN)


@glyph("T")
def _t(d: Design) -> Outline:
    f = d.upper
    return d.bar(f.top, f.edge_left - 5, f.edge_right + 5) + d.stem(
        CENTER, 0, d.upper.top, end=JOIN
    )
