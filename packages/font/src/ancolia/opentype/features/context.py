"""Adjustments that depend on the neighbours: `12:30`, `1920x1080` and `X-API-KEY`."""

from ancolia.glyphs.figures.reduced import FIGURES
from ancolia.opentype.features.syntax import glyph_class, lookup

_NONZERO = glyph_class(FIGURES[1:])


def contextual_lookups() -> str:
    return "\n".join(
        [
            lookup("calt_colon", "sub @digit colon' @digit by colon.case;"),
            lookup(
                "calt_multiply",
                # In `mat4x4` and `0x1F` the x is a letter, not a multiplication.
                "ignore sub [@letter underscore] @digit x' @digit;",
                "ignore sub [@letter underscore] @digit @digit x' @digit;",
                "ignore sub @digit x' @digit @letter;",
                f"sub {_NONZERO} x' @digit by multiply;",
                "sub @digit zero x' @digit by multiply;",
            ),
            lookup("calt_hyphen", "sub @uppercase hyphen' @uppercase by hyphen.case;"),
        ]
    )
