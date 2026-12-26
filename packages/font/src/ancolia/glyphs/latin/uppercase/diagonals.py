"""Capitals built from diagonals."""

from ancolia.design import CAP_HEIGHT, CENTER, Design, glyph, mirror
from ancolia.geometry import JOIN, LEVEL, PLUMB_JOIN, Outline
from ancolia.glyphs.latin.uppercase.stems import left_stem


def _dense_stems(d: Design) -> Outline:
    width = d.dense(0.86)
    stem = d.stem(d.upper.edge_left + width / 2, 0, CAP_HEIGHT, width)
    return stem + mirror(stem)


@glyph("A")
def _a(d: Design) -> Outline:
    return d["Lambda"] + d.bar(225, 160, 440, start=JOIN, end=JOIN)


@glyph("K")
def _k(d: Design) -> Outline:
    f, width = d.upper, d.weight * 0.95
    return (
        left_stem(d)
        + d.diagonal(
            (f.left, 270),
            (f.edge_right + 6, CAP_HEIGHT),
            width=width,
            align=(0, 1),
            start=PLUMB_JOIN,
        )
        + d.diagonal((270, 440), (f.edge_right + 12, 0), width=width, align=(0, 1), start=JOIN)
    )


@glyph("M")
def _m(d: Design) -> Outline:
    half = d.diagonal(
        (d.upper.edge_left, CAP_HEIGHT),
        (CENTER - 2, 235),
        width=d.dense(0.78),
        align=(-1, 0),
        start=LEVEL,
        end=LEVEL,
    )
    return _dense_stems(d) + half + mirror(half)


@glyph("N")
def _n(d: Design) -> Outline:
    f = d.upper
    return _dense_stems(d) + d.diagonal(
        (f.edge_left, CAP_HEIGHT),
        (f.edge_right, 0),
        width=d.dense(0.9),
        align=(-1, 1),
        start=LEVEL,
        end=LEVEL,
    )


@glyph("V")
def _v(d: Design) -> Outline:
    leg = d.diagonal(
        (d.upper.edge_left - 20, CAP_HEIGHT),
        (CENTER - 14, 0),
        width=d.weight * 0.92,
        align=(-1, 0),
    )
    return leg + mirror(leg)


@glyph("W")
def _w(d: Design) -> Outline:
    width = d.dense(0.78)
    half = d.diagonal((27, CAP_HEIGHT), (146, 0), width=width, align=(-1, 0)) + d.diagonal(
        (157, 0), (CENTER - 2, 505), width=width
    )
    return half + mirror(half)


@glyph("X")
def _x(d: Design) -> Outline:
    f = d.upper
    stroke = d.diagonal(
        (f.edge_left - 14, CAP_HEIGHT),
        (f.edge_right + 14, 0),
        width=d.weight * 0.92,
        align=(-1, 1),
    )
    return stroke + mirror(stroke)


@glyph("Y")
def _y(d: Design) -> Outline:
    arm = d.diagonal(
        (d.upper.edge_left - 18, CAP_HEIGHT),
        (CENTER, 320),
        width=d.weight * 0.92,
        align=(-1, 0),
        end=PLUMB_JOIN,
    )
    return arm + mirror(arm) + d.stem(CENTER, 0, 320, end=JOIN)


@glyph("Z")
def _z(d: Design) -> Outline:
    f = d.upper
    left, right = f.edge_left + 5, f.edge_right + 5
    return (
        d.bar(f.top, left + 10, right)
        + d.bar(f.bottom, left, right)
        + d.diagonal((right, CAP_HEIGHT), (left, 0), width=d.weight * 0.95, align=(1, -1))
    )
