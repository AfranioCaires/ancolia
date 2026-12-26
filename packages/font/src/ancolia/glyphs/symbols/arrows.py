"""Straight arrows."""

from ancolia.design import CENTER, MATH_AXIS, Design, glyph, mirror, rotate_180
from ancolia.geometry import JOIN, Outline


@glyph("arrowright")
def _arrowright(d: Design) -> Outline:
    return d.bar(MATH_AXIS, 60, 520, end=JOIN) + d.stroke(
        (340, 520), (525, MATH_AXIS), (340, 140), width=d.dense(0.95)
    )


@glyph("arrowleft")
def _arrowleft(d: Design) -> Outline:
    return mirror(d["arrowright"])


@glyph("arrowup")
def _arrowup(d: Design) -> Outline:
    return d.stem(CENTER, 20, 625, end=JOIN) + d.stroke(
        (110, 440), (CENTER, 630), (490, 440), width=d.dense(0.95)
    )


@glyph("arrowdown")
def _arrowdown(d: Design) -> Outline:
    return d["arrowup"].transform(1, 0, 0, -1, 0, 2 * MATH_AXIS)


@glyph("arrowboth")
def _arrowboth(d: Design) -> Outline:
    head = d.stroke((390, 480), (530, MATH_AXIS), (390, 180), width=d.dense(0.95))
    return d.bar(MATH_AXIS, 75, 525, start=JOIN, end=JOIN) + head + mirror(head)


@glyph("arrowdblright")
def _arrowdblright(d: Design) -> Outline:
    width, gap = d.dense(0.85), 85
    head_x = 530 - gap * 200 / 230
    return (
        d.bar(MATH_AXIS + gap, 60, head_x, width, end=JOIN)
        + d.bar(MATH_AXIS - gap, 60, head_x, width, end=JOIN)
        + d.stroke((330, 560), (530, MATH_AXIS), (330, 100), width=width)
    )


@glyph("arrowdblleft")
def _arrowdblleft(d: Design) -> Outline:
    return mirror(d["arrowdblright"])


def _corner_arrow(d: Design) -> Outline:
    """Arrow pointing up and to the right."""
    width = d.dense(0.95)
    tip_x, tip_y = 480, MATH_AXIS + 180
    return d.stroke((125, MATH_AXIS - 175), (tip_x, tip_y), width=width, end=JOIN) + d.stroke(
        (200, tip_y), (tip_x, tip_y), (tip_x, tip_y - 280), width=width
    )


@glyph("↗")
def _northeast(d: Design) -> Outline:
    return _corner_arrow(d)


@glyph("↖")
def _northwest(d: Design) -> Outline:
    return mirror(d["↗"])


@glyph("↙")
def _southwest(d: Design) -> Outline:
    return rotate_180(d["↗"], MATH_AXIS)


@glyph("↘")
def _southeast(d: Design) -> Outline:
    return mirror(d["↙"])


@glyph("arrowupdn")
def _arrowupdn(d: Design) -> Outline:
    head = d.stroke((140, 510), (CENTER, 670), (460, 510), width=d.dense(0.95))
    return d.stem(CENTER, 0, 660, start=JOIN, end=JOIN) + head + rotate_180(head, MATH_AXIS)


@glyph("arrowdblup")
def _arrowdblup(d: Design) -> Outline:
    width, gap = d.dense(0.85), 85
    shoulder = 640 - gap
    return (
        d.stem(CENTER - gap, 20, shoulder, width, end=JOIN)
        + d.stem(CENTER + gap, 20, shoulder, width, end=JOIN)
        + d.stroke((90, 430), (CENTER, 640), (510, 430), width=width)
    )


@glyph("arrowdbldown")
def _arrowdbldown(d: Design) -> Outline:
    return rotate_180(d["arrowdblup"], MATH_AXIS)


@glyph("arrowdblboth")
def _arrowdblboth(d: Design) -> Outline:
    width, gap = d.dense(0.8), 80
    head = d.stroke((380, 510), (540, MATH_AXIS), (380, 150), width=width)
    inset = 540 - gap * 160 / 180
    rails = d.bar(MATH_AXIS + gap, 600 - inset, inset, width, start=JOIN, end=JOIN) + d.bar(
        MATH_AXIS - gap, 600 - inset, inset, width, start=JOIN, end=JOIN
    )
    return rails + head + mirror(head)
