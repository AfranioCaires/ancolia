"""Alternate letters. The suffix ties each one to a feature in `opentype/features`."""

from ancolia.design import (
    ASCENDER,
    CAP_HEIGHT,
    CENTER,
    DESCENDER,
    LOWER_RADIUS,
    X_HEIGHT,
    Design,
    glyph,
    mirror,
)
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.latin.lowercase.arches import r_arm
from ancolia.glyphs.latin.lowercase.bowls import bowl
from ancolia.glyphs.latin.lowercase.stems import I_STEM


@glyph("a.single")
def _a_single(d: Design) -> Outline:
    return mirror(d.stem(d.lower.left, 0, X_HEIGHT) + bowl(d))


@glyph("g.double")
def _g_double(d: Design) -> Outline:
    f, right = d.lower, d.lower.right - 45
    width = d.dense(0.88)
    top = X_HEIGHT - width * d.params.contrast / 2
    return (
        d.ring(f.left + 20, 238, right, top, 125, width=width)
        + d.bar(
            X_HEIGHT - width * d.params.contrast / 2,
            right - 60,
            f.edge_right + 15,
            width,
            start=JOIN,
        )
        + d.ring(f.left - 8, DESCENDER + 25, f.right, 62, 110, width=width)
        + d.stroke(
            (f.left + 90, 238),
            (f.left + 40, 150, 50),
            (f.left + 90, 62),
            width=width,
            start=JOIN,
            end=JOIN,
        )
    )


@glyph("dotlessi.hook")
def _dotlessi_hook(d: Design) -> Outline:
    x, foot = I_STEM - 25, d.lower.bottom
    return d.bar(d.lower.top, 115, x + d.weight / 2) + d.stroke(
        (x, X_HEIGHT), (x, foot, LOWER_RADIUS), (505, foot)
    )


@glyph("i.hook")
def _i_hook(d: Design) -> Outline:
    return d["dotlessi.hook"] + d.dot(I_STEM - 25, 700)


@glyph("l.tail")
def _l_tail(d: Design) -> Outline:
    x, foot = 230, d.lower.bottom
    return d.stroke((x, ASCENDER), (x, foot, LOWER_RADIUS), (455, foot))


@glyph("r.slab")
def _r_slab(d: Design) -> Outline:
    x = 235
    return (
        d.bar(d.lower.top, 95, x, end=JOIN)
        + d.stem(x, 0, X_HEIGHT)
        + d.bar(d.lower.bottom, 95, 400)
        + r_arm(d, x)
    )


@glyph("y.straight")
def _y_straight(d: Design) -> Outline:
    f, tail = d.lower, DESCENDER + d.thin / 2
    return d["u"] + d.stroke(
        (f.right, 60), (f.right, tail, LOWER_RADIUS), (f.left + 10, tail), start=JOIN
    )


@glyph("J.barless")
def _j_plain(d: Design) -> Outline:
    f, foot = d.upper, d.upper.bottom
    return d.stroke((f.right, CAP_HEIGHT), (f.right, foot, 150), (f.left, foot, 150), (f.left, 190))


@glyph("M.deep")
def _m_deep(d: Design) -> Outline:
    width = d.dense(0.82)
    stem = d.stem(d.upper.edge_left + width / 2, 0, CAP_HEIGHT, width)
    half = d.diagonal(
        (d.upper.edge_left, CAP_HEIGHT), (CENTER - 10, 0), width=d.dense(0.76), align=(-1, 0)
    )
    return stem + mirror(stem) + half + mirror(half)


@glyph("Q.drop")
def _q_straight(d: Design) -> Outline:
    return d["O"] + d.stem(CENTER, -130, 150)
