"""Dashes, bars and daggers."""

from ancolia.design import CAP_HEIGHT, CENTER, MATH_AXIS, Design, glyph, mirror
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.punctuation.quotes import doubled


@glyph("hyphen")
def _hyphen(d: Design) -> Outline:
    return d.bar(MATH_AXIS, 120, 480)


@glyph("endash")
def _endash(d: Design) -> Outline:
    return d.bar(MATH_AXIS, 50, 550)


@glyph("emdash")
def _emdash(d: Design) -> Outline:
    return d.bar(MATH_AXIS, 0, 600, start=JOIN, end=JOIN)


@glyph("brokenbar")
def _brokenbar(d: Design) -> Outline:
    return d.stem(CENTER, 400, 830) + d.stem(CENTER, -170, 260)


@glyph("dagger")
def _dagger(d: Design) -> Outline:
    return d.stem(CENTER, -120, CAP_HEIGHT) + d.bar(500, 110, 490)


@glyph("daggerdbl")
def _daggerdbl(d: Design) -> Outline:
    return d["dagger"] + d.bar(110, 110, 490)


@glyph("paragraph")
def _paragraph(d: Design) -> Outline:
    right, inner = 490, 330
    bowl = d.stroke(
        (right, d.upper.top), (150, d.upper.top, 150), (150, 370, 150), (inner, 370), end=JOIN
    )
    return bowl + d.stem(inner, -90, d.upper.top, end=JOIN) + d.stem(right, -90, CAP_HEIGHT)


@glyph("uni2016")
def _double_bar(d: Design) -> Outline:
    return doubled(d, "bar", 100)


@glyph("underscore")
def _underscore(d: Design) -> Outline:
    return d.bar(-100, 50, 550)


@glyph("slash")
def _slash(d: Design) -> Outline:
    return d.diagonal((466, 830), (134, -150), width=d.weight * 0.92)


@glyph("backslash")
def _backslash(d: Design) -> Outline:
    return mirror(d["slash"])
