"""Alternate symbols and brackets."""

import math

from ancolia.design import CENTER, Design, glyph, mirror
from ancolia.geometry import JOIN, Outline


@glyph("at.baseline")
def _at_baseline(d: Design) -> Outline:
    return d["at"].transform(1, 0, 0, 1, 0, 80)


@glyph("ampersand.epsilon")
def _ampersand_epsilon(d: Design) -> Outline:
    top, foot, waist, right = 660 - d.thin / 2, 70 + d.thin / 2, 375, d.upper.right
    left = d.upper.left
    return (
        d.stroke(
            (right - 10, top - 100),
            (right - 10, top, 110),
            (left + 15, top, 110),
            (left + 15, waist, 110),
            (400, waist),
        )
        + d.stroke(
            (400, waist),
            (left, waist, 110),
            (left, foot, 110),
            (right, foot, 110),
            (right, foot + 110),
            start=JOIN,
        )
        + d.stem(CENTER, top, 780, start=JOIN)
        + d.stem(CENTER, -50, foot, end=JOIN)
    )


@glyph("dollar.line")
def _dollar_line(d: Design) -> Outline:
    return d["dollar"] + d.stem(CENTER, -90, 820, d.dense(0.6))


@glyph("asterisk.six")
def _asterisk_six(d: Design) -> Outline:
    y, length = 343, 240
    arms = Outline()
    for i in range(3):
        angle = math.pi / 2 + i * math.pi / 3
        dx, dy = math.cos(angle) * length, math.sin(angle) * length
        arms += d.stroke((CENTER - dx, y - dy), (CENTER + dx, y + dy), width=d.dense(0.82))
    return arms


@glyph("numbersign.slanted")
def _numbersign_slanted(d: Design) -> Outline:
    width = d.dense(0.82)
    return (
        d.diagonal((160, 30), (270, 700), width=width)
        + d.diagonal((330, 30), (440, 700), width=width)
        + d.bar(250, 60, 520, width)
        + d.bar(480, 80, 540, width)
    )


@glyph("bar.broken")
def _bar_broken(d: Design) -> Outline:
    return d["brokenbar"]


@glyph("braceleft.square")
def _braceleft_square(d: Design) -> Outline:
    return d.stroke((460, 810), (300, 810, 90), (300, -130, 90), (460, -130), tension=0.7) + d.bar(
        340, 140, 300, end=JOIN
    )


@glyph("braceright.square")
def _braceright_square(d: Design) -> Outline:
    return mirror(d["braceleft.square"])


@glyph("parenleft.square")
def _parenleft_square(d: Design) -> Outline:
    return d.stroke((440, 820), (250, 820, 200), (250, -140, 200), (440, -140), tension=0.62)


@glyph("parenright.square")
def _parenright_square(d: Design) -> Outline:
    return mirror(d["parenleft.square"])
