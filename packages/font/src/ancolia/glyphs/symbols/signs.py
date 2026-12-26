"""Common signs."""

import math

from ancolia.design import (
    CAP_HEIGHT,
    CENTER,
    MATH_AXIS,
    X_HEIGHT,
    Design,
    glyph,
    mirror,
    rotate_180,
)
from ancolia.geometry import JOIN, LEVEL, TERMINAL, Outline


@glyph("asciicircum")
def _asciicircum(d: Design) -> Outline:
    arm = d.diagonal(
        (130, 390), (CENTER - 16, CAP_HEIGHT), width=d.weight * 0.88, start=TERMINAL, end=LEVEL
    )
    return arm + mirror(arm)


@glyph("asciitilde")
def _asciitilde(d: Design) -> Outline:
    return d.stroke((95, 270), (210, 380, 70), (390, 280, 70), (505, 390), width=d.weight * 0.9)


@glyph("bar")
def _bar(d: Design) -> Outline:
    return d.stem(CENTER, -170, 830)


@glyph("asterisk")
def _asterisk(d: Design) -> Outline:
    y, length, arms = 343, 262, 5
    angles = (math.pi / 2 + i * math.tau / arms for i in range(arms))
    return sum(
        (
            d.stroke(
                (CENTER, y),
                (CENTER + math.cos(angle) * length, y + math.sin(angle) * length),
                width=d.dense(0.86),
                start=JOIN,
            )
            for angle in angles
        ),
        d.dot(CENTER, y, 0.8),
    )


@glyph("numbersign")
def _numbersign(d: Design) -> Outline:
    width = d.dense(0.82)
    return (
        d.stem(215, 30, 700, width)
        + d.stem(385, 30, 700, width)
        + d.bar(250, 70, 530, width)
        + d.bar(480, 70, 530, width)
    )


@glyph("percent")
def _percent(d: Design) -> Outline:
    width = d.dense(0.7)
    slash = d.diagonal((60, 0), (540, CAP_HEIGHT), width=width, align=(-1, 1))
    return (
        d.ring(78, 440, 238, 692, 75, tension=0.7, width=width)
        + d.ring(362, 38, 522, 290, 75, tension=0.7, width=width)
        + slash
    )


@glyph("perthousand")
def _perthousand(d: Design) -> Outline:
    width = d.dense(0.68)
    lower = (d.ring(x, 35, x + 100, 270, 55, tension=0.7, width=width) for x in (270, 455))
    return (
        d.ring(55, 460, 170, 695, 55, tension=0.7, width=width)
        + d.diagonal((25, 0), (420, CAP_HEIGHT), width=width, align=(-1, 1))
        + sum(lower, Outline())
    )


@glyph("section")
def _section(d: Design) -> Outline:
    f, width = d.upper, d.dense(0.85)
    left, right, middle, waist = 145, 455, 345, 478
    hook = d.stroke(
        (right, 600),
        (right, f.top, 85),
        (left, f.top, 85),
        (left, waist, 85),
        (CENTER, waist),
        width=width,
        end=JOIN,
    )
    loop = d.ring(left, 2 * middle - waist, right, waist, 85, width=width)
    return hook + loop + rotate_180(hook, middle)


@glyph("copyright")
def _copyright(d: Design) -> Outline:
    width = d.dense(0.6)
    return d.ring(50, 110, 550, 620, 220, width=width) + d.stroke(
        (400, 440),
        (400, 480, 60),
        (205, 480, 60),
        (205, 250, 60),
        (400, 250, 60),
        (400, 290),
        width=width,
    )


@glyph("degree")
def _degree(d: Design) -> Outline:
    return d.ring(195, 500, 405, 690, 100, width=d.dense(0.8), tension=0.6)


@glyph("mu")
def _mu(d: Design) -> Outline:
    return d["u"] + d.stem(d.lower.left, -200, 200, end=JOIN)


@glyph("✓")
def _check(d: Design) -> Outline:
    return d.stroke((80, 330), (240, 130), (520, 560))


@glyph("✗")
def _cross(d: Design) -> Outline:
    return d["multiply"].shift(0, X_HEIGHT / 2 - MATH_AXIS)


@glyph("№")
def _numero(d: Design) -> Outline:
    width = d.dense(0.72)
    left, right = 30 + width / 2, 335 - width / 2
    small = d.dense(0.62)
    return (
        d.stem(left, 0, CAP_HEIGHT, width)
        + d.stem(right, 0, CAP_HEIGHT, width)
        + d.diagonal((30, CAP_HEIGHT), (335, 0), width=width, align=(-1, 1))
        + d.ring(395 + small / 2, 400, 580 - small / 2, 695, 75, width=small)
        + d.bar(290, 395, 580, small)
    )
