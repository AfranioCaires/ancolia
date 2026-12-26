"""Screen instructions for the static fonts.

Only Windows uses them: on ordinary screens they align bars and heights to the pixel grid. The
variable font goes without, because the automatic hinter does not follow the axes.
"""

from io import BytesIO

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables.ttProgram import Program
from ttfautohint import ttfautohint

_UNHINTED = (*range(0x2500, 0x25A0), *range(0xE0B0, 0xE0D8))
"""Boxes, blocks and separators: moved to the grid, they would stop joining."""

_WHOLE_PIXEL_SIZES = 1 << 3
_SMALLEST_SIZE, _LARGEST_SIZE = 8, 48


def autohint(font: TTFont) -> TTFont:
    source = BytesIO()
    font.save(source)
    hinted = ttfautohint(
        in_buffer=source.getvalue(),
        hinting_range_min=_SMALLEST_SIZE,
        hinting_range_max=_LARGEST_SIZE,
        no_info=True,
    )
    result = TTFont(BytesIO(hinted))
    characters = result.getBestCmap()
    for code in _UNHINTED:
        if code in characters:
            result["glyf"][characters[code]].program = Program()
    result["head"].flags |= _WHOLE_PIXEL_SIZES
    return result
