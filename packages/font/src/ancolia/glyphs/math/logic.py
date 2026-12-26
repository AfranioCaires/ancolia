"""Logic and geometry."""

from ancolia.design import CAP_HEIGHT, CENTER, MATH_AXIS, Design, flip, glyph, mirror
from ancolia.geometry import JOIN, Outline


@glyph("logicaland")
def _logical_and(d: Design) -> Outline:
    arm = d.diagonal((95, 90), (CENTER - 14, 570), width=d.weight * 0.92, align=(-1, 0))
    return arm + mirror(arm)


@glyph("logicalor")
def _logical_or(d: Design) -> Outline:
    return flip(d["logicaland"], MATH_AXIS)


@glyph("universal")
def _universal(d: Design) -> Outline:
    return flip(d["A"], CAP_HEIGHT / 2)


@glyph("existential")
def _existential(d: Design) -> Outline:
    return mirror(d["E"])


@glyph("circleplus")
def _circleplus(d: Design) -> Outline:
    width = d.dense(0.72)
    return (
        d.ring(75, 105, 525, 555, 225, width=width, tension=0.58)
        + d.bar(MATH_AXIS, 75, 525, width, start=JOIN, end=JOIN)
        + d.stem(CENTER, 105, 555, width, start=JOIN, end=JOIN)
    )


@glyph("circlemultiply")
def _circlemultiply(d: Design) -> Outline:
    width = d.dense(0.72)
    stroke = d.stroke((160, 190), (440, 470), width=width, start=JOIN, end=JOIN)
    return d.ring(75, 105, 525, 555, 225, width=width, tension=0.58) + stroke + mirror(stroke)


@glyph("⊢")
def _turnstile(d: Design) -> Outline:
    x = 110 + d.weight / 2
    return d.stem(x, 60, 600) + d.bar(MATH_AXIS, x, 500, start=JOIN)


@glyph("⊣")
def _turnstile_left(d: Design) -> Outline:
    return mirror(d["⊢"])


@glyph("perpendicular")
def _perpendicular(d: Design) -> Outline:
    return d.bar(60 + d.thin / 2, 90, 510) + d.stem(CENTER, 60 + d.thin / 2, 600, start=JOIN)


@glyph("⊤")
def _top(d: Design) -> Outline:
    return flip(d["perpendicular"], MATH_AXIS)


@glyph("therefore")
def _therefore(d: Design) -> Outline:
    return d.dot(CENTER, 490) + d.dot(140, 190) + d.dot(460, 190)


@glyph("∵")
def _because(d: Design) -> Outline:
    return flip(d["therefore"], 340)


@glyph("∘")
def _compose(d: Design) -> Outline:
    return d.ring(205, 235, 395, 425, 95, width=d.dense(0.75), tension=0.58)
