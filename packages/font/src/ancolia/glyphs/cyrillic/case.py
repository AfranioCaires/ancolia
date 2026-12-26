"""One drawing for both cases of a letter."""

from collections.abc import Callable
from dataclasses import dataclass
from functools import partial

from ancolia.design import (
    CAP_HEIGHT,
    LOWER_RADIUS,
    UPPER_RADIUS,
    X_HEIGHT,
    Design,
    Frame,
    glyph,
)
from ancolia.geometry import Outline


@dataclass(frozen=True, slots=True)
class Case:
    """Measures that change between capital and lowercase."""

    is_upper: bool
    frame: Frame
    height: float
    radius: float
    middle: float
    bowl: float
    """Centre line of the top of the Ь bowl."""

    def pick[T](self, upper: T, lower: T) -> T:
        if self.is_upper:
            return upper
        return lower


def _case(d: Design, letter: str) -> Case:
    if letter.isupper():
        return Case(True, d.upper, CAP_HEIGHT, UPPER_RADIUS, middle=385, bowl=420)
    return Case(False, d.lower, X_HEIGHT, LOWER_RADIUS, middle=285, bowl=315)


type DrawCase = Callable[[Design, Case], Outline]


def pair(letters: str) -> Callable[[DrawCase], DrawCase]:
    """Registers one drawing for the capital and the lowercase."""

    def register(draw: DrawCase) -> DrawCase:
        for letter in letters:
            glyph(letter)(partial(_draw_case, draw=draw, letter=letter))
        return draw

    return register


def _draw_case(d: Design, *, draw: DrawCase, letter: str) -> Outline:
    return draw(d, _case(d, letter))
