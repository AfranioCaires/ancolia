"""Code ligatures.

A ligature of N characters takes N cells. The first ones become `SPACER`, which is empty, and the
last one becomes the whole drawing, which extends to the left. The caret keeps counting cells.
"""

from collections.abc import Callable

from fontTools.agl import UV2AGL

from ancolia.design import ADVANCE, Design, glyph
from ancolia.geometry import Outline

SPACER = "spacer.liga"
DEFAULT_SET = "calt"
_SUFFIXES = {DEFAULT_SET: ".liga"}
LIGATURE_SETS: dict[str, dict[tuple[str, ...], str]] = {}
"""Feature -> sequence of glyphs -> name of the ligature."""

type DrawCells = Callable[[Design, float], Outline]
"""Draws in coordinates from 0 to the full width."""


def _names(text: str) -> tuple[str, ...]:
    return tuple(UV2AGL[ord(char)] for char in text)


def register(tag: str, text: str, draw: DrawCells) -> None:
    names, span = _names(text), ADVANCE * len(text)
    name = f"{'_'.join(names)}{_SUFFIXES.get(tag, f'.{tag}.liga')}"
    LIGATURE_SETS.setdefault(tag, {})[names] = name
    glyph(name)(lambda d: draw(d, span).shift(ADVANCE - span))


@glyph(SPACER)
def _spacer(_: Design) -> Outline:
    return Outline()


MARGIN = 80
