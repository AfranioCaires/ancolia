from io import BytesIO

import pytest
import uharfbuzz as hb
from fontTools.ttLib import TTFont

from ancolia.design import ADVANCE
from ancolia.glyphs.accents.above import ABOVE
from ancolia.glyphs.accents.below import BELOW
from ancolia.opentype.static import compile_static
from ancolia.opentype.styles import STATIC_STYLES
from ancolia.opentype.variable import compile_variable


@pytest.fixture(scope="session")
def variable() -> TTFont:
    return compile_variable()


@pytest.fixture(scope="session", params=STATIC_STYLES, ids=lambda style: style.name)
def static(request, variable) -> TTFont:
    return compile_static(variable, request.param)


@pytest.fixture(scope="session")
def shape(variable):
    """Shapes a text and returns the names of its glyphs, checking the width of the cells."""
    buffer = BytesIO()
    variable.save(buffer)
    font = hb.Font(hb.Face(buffer.getvalue()))

    def run(text: str, language: str | None = None, **features: bool) -> list[str]:
        shaped = hb.Buffer()
        shaped.add_str(text)
        shaped.guess_segment_properties()
        if language:
            shaped.language = language
        hb.shape(font, shaped, features)
        assert all(p.x_advance in (0, ADVANCE) for p in shaped.glyph_positions)
        marks = ABOVE.keys() | BELOW.keys()
        cells = sum(char not in marks for char in text)
        assert sum(p.x_advance for p in shaped.glyph_positions) == ADVANCE * cells
        return [font.glyph_to_string(info.codepoint) for info in shaped.glyph_infos]

    return run
