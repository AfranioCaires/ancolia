"""Marks below the letter."""

from ancolia.design import CENTER, Design
from ancolia.geometry import JOIN, LEVEL, Outline
from ancolia.glyphs.accents.above import Mark, macron


def cedilla(d: Design) -> Outline:
    x = CENTER + 10
    return d.stroke(
        (x, 30),
        (x, -72),
        (x + 75, -72, 48),
        (x + 75, -168, 48),
        (CENTER - 80, -168),
        width=d.dense(0.72),
        start=JOIN,
    )


def ogonek(d: Design) -> Outline:
    return d.stroke(
        (430, 30), (370, -60, 60), (370, -165, 60), (500, -165), width=d.dense(0.75), start=JOIN
    )


def comma_below(d: Design) -> Outline:
    return d.stroke((330, -65), (275, -215), width=d.dense(0.85), start=LEVEL, end=LEVEL)


def _dot_below(d: Design) -> Outline:
    return d.dot(CENTER, -125)


def _macron_below(d: Design) -> Outline:
    return macron(d).shift(0, -190)


BELOW: dict[str, Mark] = {
    "\u0323": _dot_below,
    "\u0326": comma_below,
    "\u0327": cedilla,
    "\u0328": ogonek,
    "\u0331": _macron_below,
}
