"""What the character browser shows, in reading order."""

import unicodedata

from fontTools.agl import toUnicode
from fontTools.ttLib import TTFont

from ancolia.glyphs.ligatures.registry import DEFAULT_SET, LIGATURE_SETS
from ancolia.opentype.features import FEATURES, Feature

_GROUPS = ("latin", "cyrillic", "greek", "numbers", "punctuation", "symbols", "terminal")
_TERMINAL_CODES = (range(0x2500, 0x25A0), range(0xE0A0, 0xE0D8))
_GROUP_OF_CATEGORY = {"Nd": "numbers"}
_SPACE = "Zs"


def list_characters(font: TTFont) -> list[dict[str, str]]:
    visible = [
        (chr(code), name)
        for code, name in font.getBestCmap().items()
        if unicodedata.category(chr(code)) != _SPACE
    ]
    visible.sort(key=lambda item: _reading_order(item[0]))
    return [
        {"text": text, "code": f"{ord(text):04X}", "group": _group(text), "glyph": name}
        for text, name in visible
    ]


def list_ligatures() -> list[dict[str, str]]:
    return [
        {"text": "".join(map(toUnicode, names)), "glyph": ligature}
        for names, ligature in LIGATURE_SETS[DEFAULT_SET].items()
    ]


def list_alternates() -> list[dict[str, str]]:
    return [_alternate(feature) for feature in FEATURES if feature.is_character_variant]


def _alternate(feature: Feature) -> dict[str, str]:
    """One character is enough to show what the feature does."""
    return next(
        {"text": toUnicode(base), "tag": feature.tag, "glyph": alternate}
        for base, alternate in feature.substitutions.items()
        if len(toUnicode(base)) == 1 and toUnicode(base).isascii()
    )


def _reading_order(text: str) -> tuple:
    group = _GROUPS.index(_group(text))
    if text.isascii():
        return group, False, text.islower(), text
    base = unicodedata.normalize("NFD", text)[0]
    return group, True, base.lower(), text


def _group(text: str) -> str:
    category = unicodedata.category(text)
    if any(ord(text) in codes for codes in _TERMINAL_CODES):
        return "terminal"
    if category.startswith("L"):
        return _script(text)
    if category.startswith("P"):
        return "punctuation"
    return _GROUP_OF_CATEGORY.get(category, "symbols")


def _script(text: str) -> str:
    script = unicodedata.name(text, "").split(" ")[0].lower()
    if script in _GROUPS:
        return script
    return "latin"
