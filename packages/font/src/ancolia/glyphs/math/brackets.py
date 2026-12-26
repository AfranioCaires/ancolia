"""Ceiling, floor and angle brackets."""

from ancolia.design import Design, flip, glyph, mirror
from ancolia.geometry import LEVEL, Outline


def _ceiling(d: Design) -> Outline:
    return d.stroke((440, 810), (230, 810, d.soft_corner), (230, -130))


@glyph("⌈")
def _left_ceiling(d: Design) -> Outline:
    return _ceiling(d)


@glyph("⌉")
def _right_ceiling(d: Design) -> Outline:
    return mirror(d["⌈"])


@glyph("⌊")
def _left_floor(d: Design) -> Outline:
    return flip(d["⌈"], 340)


@glyph("⌋")
def _right_floor(d: Design) -> Outline:
    return mirror(d["⌊"])


@glyph("⟨")
def _left_angle(d: Design) -> Outline:
    return d.stroke((420, 830), (200, 340), (420, -150), start=LEVEL, end=LEVEL)


@glyph("⟩")
def _right_angle(d: Design) -> Outline:
    return mirror(d["⟨"])
