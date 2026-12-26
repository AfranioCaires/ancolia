"""Names and style flags of a font file."""

from enum import IntEnum, IntFlag

from fontTools.ttLib import TTFont

from ancolia import __version__
from ancolia.design.axes import SLANT
from ancolia.opentype.styles import Style, file_stem

COPYRIGHT = "Copyright 2026 The Ancolia Project Authors"
LICENSE = "This Font Software is licensed under the MIT License."
LICENSE_URL = "https://opensource.org/license/mit"

_LARGEST_MINOR = 9


def _font_version(version: str) -> str:
    """Font files hold a decimal number: 0.3.1 becomes 0.301."""
    major, minor, patch = map(int, version.split("."))
    if minor > _LARGEST_MINOR:
        raise ValueError(f"{version} does not fit in the version of a font file")
    return f"{major}.{minor}{patch:02d}"


VERSION = _font_version(__version__)

_WINDOWS, _UNICODE_BMP, _ENGLISH = 3, 1, 0x409


class NameId(IntEnum):
    COPYRIGHT = 0
    FAMILY = 1
    STYLE = 2
    UNIQUE_ID = 3
    FULL_NAME = 4
    VERSION = 5
    POSTSCRIPT = 6
    LICENSE = 13
    LICENSE_URL = 14


class _Selection(IntFlag):
    ITALIC = 1 << 0
    BOLD = 1 << 5
    REGULAR = 1 << 6
    USE_TYPO_METRICS = 1 << 7


class _MacStyle(IntFlag):
    BOLD = 1 << 0
    ITALIC = 1 << 1


def set_style(font: TTFont, family: str, style: Style) -> None:
    stem = file_stem(family, style)
    names = {
        NameId.COPYRIGHT: COPYRIGHT,
        NameId.FAMILY: family,
        NameId.STYLE: style.name,
        NameId.UNIQUE_ID: f"{VERSION};{stem}",
        NameId.FULL_NAME: f"{family} {style.name}",
        NameId.VERSION: f"Version {VERSION}",
        NameId.POSTSCRIPT: stem,
        NameId.LICENSE: LICENSE,
        NameId.LICENSE_URL: LICENSE_URL,
    }
    for name_id, text in names.items():
        font["name"].setName(text, name_id, _WINDOWS, _UNICODE_BMP, _ENGLISH)

    font["OS/2"].fsSelection = _selection(style)
    font["OS/2"].usWeightClass = style.weight
    font["head"].macStyle = style.is_bold * _MacStyle.BOLD | style.is_italic * _MacStyle.ITALIC
    font["head"].fontRevision = float(VERSION)
    font["post"].italicAngle = style.location[SLANT.tag]


def _selection(style: Style) -> int:
    linked = style.is_bold * _Selection.BOLD | style.is_italic * _Selection.ITALIC
    return _Selection.USE_TYPO_METRICS | (linked or _Selection.REGULAR)
