"""Brackets, braces and parentheses."""

from ancolia.design import Design, glyph, mirror
from ancolia.geometry import LEVEL, Outline


@glyph("bracketleft")
def _bracketleft(d: Design) -> Outline:
    return d.stroke((450, 810), (220, 810, d.soft_corner), (220, -130, d.soft_corner), (450, -130))


@glyph("bracketright")
def _bracketright(d: Design) -> Outline:
    return mirror(d["bracketleft"])


@glyph("parenleft")
def _parenleft(d: Design) -> Outline:
    return d.stroke(
        (445, 830),
        (225, 600, 330),
        (225, 80, 330),
        (445, -150),
        tension=0.62,
        scale_radii=False,
        start=LEVEL,
        end=LEVEL,
    )


@glyph("parenright")
def _parenright(d: Design) -> Outline:
    return mirror(d["parenleft"])


@glyph("braceleft")
def _braceleft(d: Design) -> Outline:
    middle, radius = 340, 95
    arm = d.stroke(
        (465, 810), (310, 810, radius), (310, middle, radius), (135, middle), tension=0.7
    )
    return arm + arm.transform(1, 0, 0, -1, 0, 2 * middle)


@glyph("braceright")
def _braceright(d: Design) -> Outline:
    return mirror(d["braceleft"])
