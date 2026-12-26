"""Groups of glyphs the rules refer to."""

import unicodedata

from fontTools.agl import toUnicode

from ancolia.design import GLYPHS
from ancolia.glyphs.figures.reduced import FIGURES
from ancolia.opentype.features.syntax import glyph_class


def _in_category(*categories: str) -> tuple[str, ...]:
    return tuple(
        name
        for name in GLYPHS
        if "." not in name and unicodedata.category((toUnicode(name) or " ")[0]) in categories
    )


UPPERCASE = _in_category("Lu")
LOWERCASE = _in_category("Ll")


def class_definitions() -> str:
    return "\n".join(
        [
            f"@digit = {glyph_class(FIGURES)};",
            f"@numerator = {glyph_class(f'{name}.numr' for name in FIGURES)};",
            f"@denominator = {glyph_class(f'{name}.dnom' for name in FIGURES)};",
            f"@uppercase = {glyph_class(UPPERCASE)};",
            f"@letter = {glyph_class(UPPERCASE + LOWERCASE)};",
        ]
    )
