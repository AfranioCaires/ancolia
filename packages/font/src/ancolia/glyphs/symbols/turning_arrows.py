"""Arrows that turn, stop or trade places."""

from ancolia.design import MATH_AXIS, Design, glyph, mirror, rotate_180
from ancolia.geometry import JOIN, Outline


@glyph("↦")
def _mapsto(d: Design) -> Outline:
    return d["arrowright"] + d.stem(75 + d.weight / 2, 190, 470)


@glyph("↤")
def _mapsfrom(d: Design) -> Outline:
    return mirror(d["↦"])


@glyph("⇥")
def _tab(d: Design) -> Outline:
    edge = 545 - d.weight / 2
    tip = edge - 45
    return (
        d.bar(MATH_AXIS, 50, tip, end=JOIN)
        + d.stroke((tip - 170, 500), (tip, MATH_AXIS), (tip - 170, 160), width=d.dense(0.95))
        + d.stem(edge, 130, 530)
    )


@glyph("⇤")
def _backtab(d: Design) -> Outline:
    return mirror(d["⇥"])


@glyph("carriagereturn")
def _return(d: Design) -> Outline:
    y, tip = 230, 75
    return d.stroke((490, 560), (490, y, d.soft_corner), (tip + 10, y), end=JOIN) + d.stroke(
        (235, y + 165), (tip, y), (235, y - 165), width=d.dense(0.95)
    )


@glyph("↩")
def _hook_left(d: Design) -> Outline:
    y, tip = 440, 75
    return d.stroke(
        (tip + 10, y), (500, y, 130), (500, 150, 130), (260, 150), start=JOIN
    ) + d.stroke((225, y + 155), (tip, y), (225, y - 155), width=d.dense(0.95))


@glyph("↪")
def _hook_right(d: Design) -> Outline:
    return mirror(d["↩"])


@glyph("↻")
def _clockwise(d: Design) -> Outline:
    width, left, right = d.dense(0.85), 110, 490
    return d.stroke(
        (right, 250),
        (right, 110, 140),
        (left, 110, 140),
        (left, 500, 140),
        (420, 500),
        width=width,
        end=JOIN,
    ) + d.stroke((310, 625), (440, 500), (310, 375), width=width)


@glyph("↺")
def _anticlockwise(d: Design) -> Outline:
    return mirror(d["↻"])


@glyph("⇄")
def _exchange(d: Design) -> Outline:
    width = d.dense(0.8)
    upper = d.bar(MATH_AXIS + 130, 70, 510, width, end=JOIN) + d.stroke(
        (400, MATH_AXIS + 240), (520, MATH_AXIS + 130), (400, MATH_AXIS + 20), width=width
    )
    return upper + rotate_180(upper, MATH_AXIS)
