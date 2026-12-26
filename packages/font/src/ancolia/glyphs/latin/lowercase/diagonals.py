"""Letters built from diagonals."""

from ancolia.design import ASCENDER, CENTER, DESCENDER, X_HEIGHT, Design, glyph, mirror
from ancolia.geometry import JOIN, PLUMB_JOIN, Outline


@glyph("k")
def _k(d: Design) -> Outline:
    f, width = d.lower, d.weight * 0.92
    return (
        d.stem(f.left, 0, ASCENDER)
        + d.diagonal(
            (f.left, 224), (f.edge_right, X_HEIGHT), width=width, align=(0, 1), start=PLUMB_JOIN
        )
        + d.diagonal((285, 360), (f.edge_right + 8, 0), width=width, align=(0, 1), start=JOIN)
    )


@glyph("v")
def _v(d: Design) -> Outline:
    leg = d.diagonal((62, X_HEIGHT), (CENTER - 16, 0), width=d.weight * 0.92, align=(-1, 0))
    return leg + mirror(leg)


@glyph("w")
def _w(d: Design) -> Outline:
    width = d.dense(0.78)
    outer = d.diagonal((32, X_HEIGHT), (155, 0), width=width, align=(-1, 0))
    inner = d.diagonal((168, 0), (CENTER - 2, 420), width=width)
    half = outer + inner
    return half + mirror(half)


@glyph("x")
def _x(d: Design) -> Outline:
    f = d.lower
    stroke = d.diagonal(
        (f.edge_left - 12, X_HEIGHT),
        (f.edge_right + 12, 0),
        width=d.weight * 0.92,
        align=(-1, 1),
    )
    return stroke + mirror(stroke)


@glyph("y")
def _y(d: Design) -> Outline:
    width = d.weight * 0.92
    return d.diagonal((62, X_HEIGHT), (292, 60), width=width, align=(-1, 0), end=JOIN) + d.diagonal(
        (538, X_HEIGHT), (178, DESCENDER), width=width, align=(1, 0)
    )


@glyph("z")
def _z(d: Design) -> Outline:
    f = d.lower
    left, right = f.edge_left + 10, f.edge_right + 5
    return (
        d.bar(f.top, left + 5, right)
        + d.bar(f.bottom, left, right)
        + d.diagonal((right, X_HEIGHT), (left, 0), width=d.weight * 0.95, align=(1, -1))
    )
