"""Arithmetic operators and comparisons."""

from ancolia.design import CENTER, MATH_AXIS, Design, glyph, mirror
from ancolia.geometry import Outline

EQUAL_GAP = 90
"""Distance from each bar of the equals sign to the mathematical axis."""


@glyph("plus")
def _plus(d: Design) -> Outline:
    return d.bar(MATH_AXIS, 100, 500) + d.stem(CENTER, 130, 530)


@glyph("minus")
def _minus(d: Design) -> Outline:
    return d.bar(MATH_AXIS, 100, 500)


@glyph("equal")
def _equal(d: Design) -> Outline:
    return d.bar(MATH_AXIS - EQUAL_GAP, 100, 500) + d.bar(MATH_AXIS + EQUAL_GAP, 100, 500)


@glyph("notequal")
def _notequal(d: Design) -> Outline:
    return d["equal"] + d.stroke((190, 90), (410, 570), width=d.dense(0.9))


@glyph("approxequal")
def _approxequal(d: Design) -> Outline:
    return d["asciitilde"].shift(0, 95) + d["asciitilde"].shift(0, -95)


@glyph("plusminus")
def _plusminus(d: Design) -> Outline:
    return d["plus"].shift(0, 70) + d.bar(d.lower.bottom, 100, 500)


@glyph("multiply")
def _multiply(d: Design) -> Outline:
    stroke = d.stroke((155, 185), (445, 475), width=d.weight * 0.95)
    return stroke + mirror(stroke)


@glyph("divide")
def _divide(d: Design) -> Outline:
    offset = 95 + d.weight
    return (
        d["minus"]
        + d.dot(CENTER, MATH_AXIS + offset, 1.15)
        + d.dot(CENTER, MATH_AXIS - offset, 1.15)
    )


@glyph("logicalnot")
def _logicalnot(d: Design) -> Outline:
    return d.stroke((100, 400), (500, 400), (500, 190))


@glyph("less")
def _less(d: Design) -> Outline:
    return d.stroke((485, 580), (115, MATH_AXIS), (485, 80), width=d.weight * 0.92)


@glyph("greater")
def _greater(d: Design) -> Outline:
    return mirror(d["less"])


@glyph("lessequal")
def _lessequal(d: Design) -> Outline:
    chevron = d.stroke((490, 640), (120, 410), (490, 180), width=d.dense(0.92))
    return chevron + d.bar(d.lower.bottom, 110, 490)


@glyph("greaterequal")
def _greaterequal(d: Design) -> Outline:
    return mirror(d["lessequal"])


@glyph("infinity")
def _infinity(d: Design) -> Outline:
    width = d.dense(0.85)
    left = d.ring(40 + width / 2, 200, CENTER, 460, 120, width=width)
    return left + mirror(left)


def struck(d: Design, name: str) -> Outline:
    return d[name] + d.stroke((205, 60), (395, 600), width=d.dense(0.8))
