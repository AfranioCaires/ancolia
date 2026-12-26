from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import TYPE_CHECKING

from ancolia.design.metrics import ADVANCE
from ancolia.geometry import Outline

if TYPE_CHECKING:
    from ancolia.design.canvas import Design

type Draw = Callable[[Design], Outline]


@dataclass(frozen=True, slots=True)
class Glyph:
    draw: Draw
    slants: bool
    advance: int


GLYPHS: dict[str, Glyph] = {}


def glyph_name(key: str) -> str:
    """A key is a glyph name, or the character itself when it is not on a keyboard: "❯"."""
    base, dot, suffix = key.partition(".")
    if len(base) != 1 or base.isascii():
        return key
    return f"uni{ord(base):04X}{dot}{suffix}"


def glyph(key: str, *, slants: bool = True, advance: int = ADVANCE) -> Callable[[Draw], Draw]:
    name = glyph_name(key)

    def register(draw: Draw) -> Draw:
        if name in GLYPHS:
            raise ValueError(f"glyph registered twice: {name}")
        GLYPHS[name] = Glyph(draw, slants, advance)
        return draw

    return register
