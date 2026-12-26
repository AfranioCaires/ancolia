"""Capitals with a bowl on a stem."""

from ancolia.design import Design, glyph
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.latin.uppercase.stems import left_stem


@glyph("B")
def _b(d: Design) -> Outline:
    f, waist = d.upper, 395
    upper_right = f.right - 25
    return (
        left_stem(d)
        + d.stroke(
            (f.left, f.top),
            (upper_right, f.top, 120),
            (upper_right, waist, 120),
            (f.left, waist),
            start=JOIN,
            end=JOIN,
        )
        + d.stroke(
            (f.left, waist),
            (f.right, waist, 130),
            (f.right, f.bottom, 130),
            (f.left, f.bottom),
            start=JOIN,
            end=JOIN,
        )
    )


@glyph("D")
def _d(d: Design) -> Outline:
    f = d.upper
    return left_stem(d) + d.stroke(
        (f.left, f.top),
        (f.right, f.top, 190),
        (f.right, f.bottom, 190),
        (f.left, f.bottom),
        start=JOIN,
        end=JOIN,
    )


@glyph("P")
def _p(d: Design) -> Outline:
    f = d.upper
    return left_stem(d) + d.stroke(
        (f.left, f.top),
        (f.right, f.top, 140),
        (f.right, 330, 140),
        (f.left, 330),
        start=JOIN,
        end=JOIN,
    )


@glyph("R")
def _r(d: Design) -> Outline:
    return d["P"] + d.diagonal(
        (290, 350), (d.upper.edge_right + 14, 0), width=d.weight * 0.95, align=(0, 1), start=JOIN
    )
