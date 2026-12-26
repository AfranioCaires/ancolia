"""Adds the icons to a static font."""

from collections.abc import Mapping
from copy import deepcopy

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._c_m_a_p import cmap_format_12
from fontTools.ttLib.tables._g_l_y_f import Glyph

from ancolia.design import ADVANCE
from ancolia.nerd.brands import find_brand
from ancolia.nerd.collection import icon_names
from ancolia.nerd.drawing import SymbolDrawer, draw_path
from ancolia.nerd.icons import EXTRA_ICONS
from ancolia.opentype.metrics import ink_extent

FAMILY_SUFFIX = "Nerd Font"

_LAST_BMP_CODE = 0xFFFF
_WINDOWS, _FULL_UNICODE = 3, 10
_SEGMENTED_COVERAGE = 12
_WITHOUT_GLYPH_NAMES = 3.0


def add_symbols(font: TTFont, symbols: TTFont, brands: Mapping[str, str]) -> TTFont:
    """`brands` replaces the icons of brands whose logo has changed."""
    result = deepcopy(font)
    present = result.getBestCmap()
    names = {code: name for code, name in icon_names(symbols).items() if code not in present}
    drawings = _draw_icons(symbols, names, brands)
    added = {code: f"nerd{code:X}" for code in drawings}
    _add_glyphs(result, {added[code]: glyph for code, glyph in drawings.items()})
    _extend_character_map(result, present | added)
    # The names of ten thousand icons are of no use to anyone and make the file heavier.
    result["post"].formatType = _WITHOUT_GLYPH_NAMES
    return result


def _draw_icons(
    symbols: TTFont, names: dict[int, str], brands: Mapping[str, str]
) -> dict[int, Glyph]:
    paths = {code: find_brand(name, brands) for code, name in names.items()}
    paths |= {code: icon.path for code, icon in EXTRA_ICONS.items()}
    drawer = SymbolDrawer(symbols, names)

    def draw(code: int, path: str | None) -> Glyph:
        if path:
            return draw_path(path)
        return drawer.draw(code)

    return {code: draw(code, path) for code, path in paths.items()}


def _add_glyphs(font: TTFont, added: dict[str, Glyph]) -> None:
    table, metrics, os2 = font["glyf"], font["hmtx"], font["OS/2"]
    order = [*font.getGlyphOrder(), *added]
    for name, glyph in added.items():
        glyph.recalcBounds(table)
        table.glyphs[name] = glyph
        metrics[name] = (ADVANCE, getattr(glyph, "xMin", 0))
    font.setGlyphOrder(order)
    table.glyphOrder = order
    lowest, highest = ink_extent(added.values())
    os2.usWinAscent = max(os2.usWinAscent, highest)
    os2.usWinDescent = max(os2.usWinDescent, -lowest)


def _extend_character_map(font: TTFont, mapping: dict[int, str]) -> None:
    for table in font["cmap"].tables:
        table.cmap = {code: name for code, name in mapping.items() if code <= _LAST_BMP_CODE}
    full = cmap_format_12(_SEGMENTED_COVERAGE)
    full.platformID, full.platEncID, full.language = _WINDOWS, _FULL_UNICODE, 0
    full.format, full.reserved, full.length, full.nGroups = _SEGMENTED_COVERAGE, 0, 0, 0
    full.cmap = mapping
    font["cmap"].tables.append(full)
