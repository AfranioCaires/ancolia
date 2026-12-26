"""Equivalence, sets and membership."""

from ancolia.design import MATH_AXIS, Design, flip, glyph, mirror
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.math.operators import struck


@glyph("equivalence")
def _equivalence(d: Design) -> Outline:
    width = d.dense(0.9)
    return sum((d.bar(MATH_AXIS + dy, 100, 500, width) for dy in (-160, 0, 160)), Outline())


@glyph("≢")
def _not_equivalent(d: Design) -> Outline:
    return struck(d, "equivalence")


@glyph("similar")
def _similar(d: Design) -> Outline:
    return d["asciitilde"]


@glyph("congruent")
def _congruent(d: Design) -> Outline:
    return d["asciitilde"].shift(0, 175) + d["equal"].shift(0, -70)


@glyph("element")
def _element(d: Design) -> Outline:
    top, foot, left = 560, 100, 105 + d.weight / 2
    return d.stroke((495, top), (left, top, 200), (left, foot, 200), (495, foot)) + d.bar(
        MATH_AXIS, left, 460, start=JOIN
    )


@glyph("notelement")
def _notelement(d: Design) -> Outline:
    return struck(d, "element")


@glyph("suchthat")
def _suchthat(d: Design) -> Outline:
    return mirror(d["element"])


@glyph("propersubset")
def _subset(d: Design) -> Outline:
    top, foot, left = 540, 120, 105 + d.weight / 2
    return d.stroke((495, top), (left, top, 190), (left, foot, 190), (495, foot))


@glyph("propersuperset")
def _superset(d: Design) -> Outline:
    return mirror(d["propersubset"])


@glyph("reflexsubset")
def _subset_equal(d: Design) -> Outline:
    return d["propersubset"].shift(0, 85) + d.bar(d.lower.bottom, 100, 495)


@glyph("reflexsuperset")
def _superset_equal(d: Design) -> Outline:
    return mirror(d["reflexsubset"])


@glyph("union")
def _union(d: Design) -> Outline:
    left, right = 95 + d.weight / 2, 505 - d.weight / 2
    return d.stroke((left, 560), (left, 100, 180), (right, 100, 180), (right, 560))


@glyph("intersection")
def _intersection(d: Design) -> Outline:
    return flip(d["union"], MATH_AXIS)


@glyph("emptyset")
def _emptyset(d: Design) -> Outline:
    ring = d.ring(100, 135, 500, 525, 190, width=d.dense(0.9), tension=0.6)
    return ring + d.stroke((80, 60), (520, 600), width=d.dense(0.7))
