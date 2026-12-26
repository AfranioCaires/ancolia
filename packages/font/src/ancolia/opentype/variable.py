"""Compiles the drawings into the variable font."""

from collections.abc import Mapping
from itertools import chain

from fontTools import varLib
from fontTools.designspaceLib import (
    AxisDescriptor,
    DesignSpaceDocument,
    InstanceDescriptor,
    SourceDescriptor,
)
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, flagOverlapSimple

from ancolia import glyphs as _register_glyphs  # noqa: F401
from ancolia.design import GLYPHS, UPM, Design
from ancolia.design.axes import AXES, DEFAULT, WEIGHT, Location, master_locations
from ancolia.design.params import params_at
from ancolia.opentype.characters import character_map
from ancolia.opentype.features import feature_code
from ancolia.opentype.metrics import ink_extent, set_metrics, set_unhinted_rendering
from ancolia.opentype.naming import set_style
from ancolia.opentype.quadratics import compatible_glyphs
from ancolia.opentype.style_attributes import add_style_attributes
from ancolia.opentype.styles import FAMILY, NAMED_WEIGHTS, REGULAR

_MACINTOSH = 1
_MISSING_GLYPH = ".notdef"

type Masters = Mapping[str, list[Glyph]]
"""Name of a glyph -> its drawing in each master."""


def compile_variable() -> TTFont:
    locations = master_locations()
    masters = _draw_masters(locations)
    font, _, _ = varLib.build(_design_space(locations, masters))
    addOpenTypeFeaturesFromString(font, feature_code())
    add_style_attributes(font)
    font["name"].removeNames(platformID=_MACINTOSH)
    _flag_overlaps(font)
    return font


def _draw_masters(locations: list[Location]) -> Masters:
    designs = [Design(params_at(location)) for location in locations]
    # Every font starts with the glyph for missing characters.
    order = sorted(GLYPHS, key=lambda name: name != _MISSING_GLYPH)
    return {name: compatible_glyphs(name, [d.final(name) for d in designs]) for name in order}


def _design_space(locations: list[Location], masters: Masters) -> DesignSpaceDocument:
    space = DesignSpaceDocument()
    for axis in AXES:
        space.addAxis(
            AxisDescriptor(
                tag=axis.tag,
                name=axis.name,
                minimum=axis.minimum,
                default=axis.default,
                maximum=axis.maximum,
            )
        )
    ink = ink_extent(chain.from_iterable(masters.values()))
    for index, location in enumerate(locations):
        master = _build_master({name: glyphs[index] for name, glyphs in masters.items()}, ink)
        space.addSource(SourceDescriptor(font=master, location=_by_name(location)))
    for name, weight in NAMED_WEIGHTS.items():
        location = _by_name({**DEFAULT, WEIGHT.tag: weight})
        space.addInstance(InstanceDescriptor(styleName=name, location=location))
    return space


def _build_master(glyphs: dict[str, Glyph], ink: tuple[int, int]) -> TTFont:
    builder = FontBuilder(UPM, isTTF=True)
    builder.setupGlyphOrder(list(glyphs))
    builder.setupCharacterMap(character_map())
    builder.setupGlyf(glyphs)
    set_metrics(builder, glyphs, ink)
    builder.setupNameTable({})
    set_style(builder.font, FAMILY, REGULAR)
    builder.font["OS/2"].recalcUnicodeRanges(builder.font)
    builder.font["OS/2"].recalcCodePageRanges(builder.font)
    set_unhinted_rendering(builder.font)
    return builder.font


def _by_name(location: Location) -> dict[str, float]:
    return {axis.name: location[axis.tag] for axis in AXES}


def _flag_overlaps(font: TTFont) -> None:
    """Without this flag, some rasterizers erase the ink where contours cross."""
    for name in font.getGlyphOrder():
        glyph = font["glyf"][name]
        if glyph.numberOfContours > 0:
            glyph.flags[0] |= flagOverlapSimple
