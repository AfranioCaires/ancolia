"""Draws each icon to the size of a cell."""

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph

from ancolia.design import ADVANCE, LINE_BOTTOM, LINE_TOP
from ancolia.nerd.brands import BRAND_SIZE
from ancolia.opentype.quadratics import CURVE_ERROR

type Matrix = tuple[float, float, float, float, float, float]

_LINE_MIDDLE = (LINE_TOP + LINE_BOTTOM) / 2
_FULL_HEIGHT = range(0xE0B0, 0xE0D8)
"""Terminal separators, which must touch the top and the bottom of the line."""

_SVG_SCALE = ADVANCE / BRAND_SIZE
# The vertical axis of SVG grows downwards, hence the sign.
_SVG_TO_CELL: Matrix = (_SVG_SCALE, 0, 0, -_SVG_SCALE, 0, _LINE_MIDDLE + ADVANCE / 2)


def draw_path(path: str) -> Glyph:
    pen = TTGlyphPen(None)
    parse_path(path, TransformPen(Cu2QuPen(pen, CURVE_ERROR), _SVG_TO_CELL))
    return pen.glyph()


class SymbolDrawer:
    def __init__(self, symbols: TTFont, names: dict[int, str]) -> None:
        self._names = names
        self._glyphs = symbols.getGlyphSet()
        self._scale = ADVANCE / max(symbols["hmtx"][name][0] for name in names.values())
        middle = (symbols["hhea"].ascent + symbols["hhea"].descent) / 2 * self._scale
        self._centered: Matrix = (self._scale, 0, 0, self._scale, 0, _LINE_MIDDLE - middle)

    def draw(self, code: int) -> Glyph:
        pen = TTGlyphPen(None)
        self._glyphs[self._names[code]].draw(TransformPen(pen, self._matrix(code)))
        return pen.glyph()

    def _matrix(self, code: int) -> Matrix:
        if code not in _FULL_HEIGHT:
            return self._centered
        pen = BoundsPen(self._glyphs)
        self._glyphs[self._names[code]].draw(pen)
        _, bottom, _, top = pen.bounds
        stretch = (LINE_TOP - LINE_BOTTOM) / (top - bottom)
        return self._scale, 0, 0, stretch, 0, LINE_BOTTOM - bottom * stretch
