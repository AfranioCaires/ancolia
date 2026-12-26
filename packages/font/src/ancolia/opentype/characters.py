"""Which character each glyph draws."""

from fontTools.agl import toUnicode

from ancolia.design import GLYPHS

_ALIASES = {
    0x00A0: "space",
    0x00AD: "hyphen",
    0x02BC: "quoteright",
    0x2002: "space",
    0x2003: "space",
    0x2007: "space",
    0x2009: "space",
    0x200A: "space",
    0x2010: "hyphen",
    0x2011: "hyphen",
    0x2012: "endash",
    0x2015: "emdash",
    0x202F: "space",
    0x0394: "increment",
    0x03A9: "Omega",
    0x03BC: "mu",
    0x2126: "Omega",
    0x2206: "increment",
    0x2215: "fraction",
    0x2219: "periodcentered",
}
"""Codes that use the drawing of another character."""


def character_map() -> dict[int, str]:
    """A glyph without a suffix has a name from the Adobe Glyph List, which gives its code."""
    encoded = {toUnicode(name): name for name in GLYPHS if "." not in name}
    return {ord(char): name for char, name in encoded.items()} | _ALIASES
