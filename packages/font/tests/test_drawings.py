"""Approved drawings only change on purpose.

After a change is approved, copy `dist/AncoliaMono-Regular.ttf` to `golden/regular.ttf`.
"""

from pathlib import Path

import pathops
import pytest
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

from ancolia.design import ADVANCE, ASCENDER, LINE_BOTTOM, LINE_TOP, X_HEIGHT
from ancolia.design.axes import DEFAULT, Location, master_locations
from ancolia.opentype.static import compile_static
from ancolia.opentype.styles import REGULAR

GOLDEN = Path(__file__).parent / "golden" / "regular.ttf"
TOLERANCE = 0.002


def _shape(font: TTFont, name: str, location: Location | None = None) -> pathops.Path:
    path, glyphs = pathops.Path(), font.getGlyphSet(location=location)
    glyphs[name].draw(path.getPen(glyphSet=glyphs))
    return path


def test_regular_matches_the_approved_drawings(variable):
    golden, font = TTFont(GOLDEN), compile_static(variable, REGULAR)
    changed = {}
    for name in golden.getGlyphOrder():
        expected, actual = _shape(golden, name), _shape(font, name)
        difference = abs(pathops.op(expected, actual, pathops.PathOp.XOR).area)
        if difference > TOLERANCE * abs(expected.area):
            changed[name] = difference
    assert not changed


@pytest.mark.parametrize("location", master_locations(), ids=str)
def test_letters_sit_on_the_guides(variable, location):
    """A curve that goes past its stem becomes a visible step when the letter is square."""
    drawn = variable.getGlyphSet(location={**location, "slnt": 0})
    for name in "abcdehmnorsuz":
        pen = BoundsPen(drawn)
        drawn[name].draw(pen)
        _, bottom, _, top = pen.bounds
        assert bottom == pytest.approx(0, abs=1), name
        assert top == pytest.approx(ASCENDER if name in "bdh" else X_HEIGHT, abs=1), name


def test_squareness_changes_the_at_sign(variable):
    round_at, square_at = (
        _shape(variable, "at", {**DEFAULT, "SQAR": amount}) for amount in (0, 100)
    )
    assert abs(pathops.op(round_at, square_at, pathops.PathOp.XOR).area) > 500


def test_full_block_fills_the_cell_in_every_style(static):
    block = static["glyf"][static.getBestCmap()[0x2588]]
    box = block.xMin, block.yMin, block.xMax, block.yMax
    assert box == (0, LINE_BOTTOM, ADVANCE, LINE_TOP)
