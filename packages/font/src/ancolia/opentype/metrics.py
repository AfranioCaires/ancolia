"""Metrics and rendering settings shared by every file of the family."""

from collections.abc import Iterable
from math import ceil, floor

from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._g_l_y_f import Glyph
from fontTools.ttLib.tables.ttProgram import Program

from ancolia.design import ADVANCE, CAP_HEIGHT, GLYPHS, LINE_BOTTOM, LINE_TOP, X_HEIGHT

_PANOSE_LATIN_TEXT, _PANOSE_MONOSPACED = 2, 9
_NO_VENDOR = "NONE"

_EVERY_SIZE = 0xFFFF
_SMOOTH_IN_EVERY_DIRECTION = 0x000F
_DROPOUT_CONTROL = ("PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]")


def ink_extent(glyphs: Iterable[Glyph]) -> tuple[int, int]:
    """Bottom and top of the ink."""
    drawn = [glyph for glyph in glyphs if glyph.numberOfContours]
    return floor(min(g.yMin for g in drawn)), ceil(max(g.yMax for g in drawn))


def set_metrics(builder: FontBuilder, order: Iterable[str], ink: tuple[int, int]) -> None:
    """`ink` is that of the whole family, so that no style has a height of its own."""
    glyphs = builder.font["glyf"]
    lowest, highest = ink
    builder.setupHorizontalMetrics(
        {name: (GLYPHS[name].advance, getattr(glyphs[name], "xMin", 0)) for name in order}
    )
    builder.setupHorizontalHeader(ascent=LINE_TOP, descent=LINE_BOTTOM)
    builder.setupOS2(
        version=4,
        sTypoAscender=LINE_TOP,
        sTypoDescender=LINE_BOTTOM,
        sTypoLineGap=0,
        # Windows clips the ink outside usWin*; the line height comes from sTypo*.
        usWinAscent=max(LINE_TOP, highest),
        usWinDescent=max(-LINE_BOTTOM, -lowest),
        sxHeight=X_HEIGHT,
        sCapHeight=CAP_HEIGHT,
        xAvgCharWidth=ADVANCE,
        fsType=0,
        achVendID=_NO_VENDOR,
    )
    builder.font["OS/2"].panose.bFamilyType = _PANOSE_LATIN_TEXT
    builder.font["OS/2"].panose.bProportion = _PANOSE_MONOSPACED
    builder.setupPost(isFixedPitch=1)


def set_unhinted_rendering(font: TTFont) -> None:
    """Without hinting, asks for smoothing at every size and turns dropout control on."""
    font["gasp"] = gasp = newTable("gasp")
    gasp.version = 1
    gasp.gaspRange = {_EVERY_SIZE: _SMOOTH_IN_EVERY_DIRECTION}
    font["prep"] = prep = newTable("prep")
    prep.program = Program()
    prep.program.fromAssembly(list(_DROPOUT_CONTROL))
