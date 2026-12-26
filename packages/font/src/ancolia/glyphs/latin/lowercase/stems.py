"""Letters led by a single stem."""

from ancolia.design import ASCENDER, DESCENDER, LOWER_RADIUS, X_HEIGHT, Design, glyph
from ancolia.geometry import JOIN, Outline

I_STEM = 315
J_STEM = 375


@glyph("f")
def _f(d: Design) -> Outline:
    x, top = 255, ASCENDER - d.thin / 2
    return d.stroke((x, 0), (x, top, LOWER_RADIUS), (505, top)) + d.bar(d.lower.top, 95, 505)


@glyph("dotlessi")
def _dotlessi(d: Design) -> Outline:
    return (
        d.bar(d.lower.top, 115, I_STEM + d.weight / 2)
        + d.stem(I_STEM, 0, X_HEIGHT)
        + d.bar(d.lower.bottom, 105, 495)
    )


@glyph("i")
def _i(d: Design) -> Outline:
    return d["dotlessi"] + d.dot(I_STEM, 700)


@glyph("j")
def _j(d: Design) -> Outline:
    return d["dotlessj"] + d.dot(J_STEM, 700)


@glyph("dotlessj")
def _dotlessj(d: Design) -> Outline:
    x, tail = J_STEM, DESCENDER + d.thin / 2
    return d.bar(d.lower.top, 135, x + d.weight / 2) + d.stroke(
        (x, X_HEIGHT), (x, tail, LOWER_RADIUS), (110, tail)
    )


@glyph("l")
def _l(d: Design) -> Outline:
    x, foot = 285, d.lower.bottom
    return d.bar(ASCENDER - d.thin / 2, 115, x + d.weight / 2) + d.stroke(
        (x, ASCENDER), (x, foot, LOWER_RADIUS), (505, foot)
    )


@glyph("t")
def _t(d: Design) -> Outline:
    x, foot = 255, d.lower.bottom
    return (
        d.stem(x, 300, 690, start=JOIN)
        + d.stroke((x, 300), (x, foot, LOWER_RADIUS), (505, foot), start=JOIN)
        + d.bar(d.lower.top, 95, 505)
    )
