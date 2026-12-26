import pytest
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

from ancolia.design import ADVANCE
from ancolia.nerd.brands import find_brand
from ancolia.nerd.icons import EXTRA_ICONS
from ancolia.nerd.merge import add_symbols
from ancolia.opentype.static import compile_static
from ancolia.opentype.styles import REGULAR


def _symbols(names: dict[int, str]):
    pen = TTGlyphPen(None)
    pen.moveTo((0, 0))
    pen.lineTo((0, 1000))
    pen.lineTo((1000, 0))
    pen.closePath()
    order = [".notdef", *names.values()]
    builder = FontBuilder(1000, isTTF=True)
    builder.setupGlyphOrder(order)
    builder.setupCharacterMap(names)
    builder.setupGlyf({name: pen.glyph() for name in order})
    builder.setupHorizontalMetrics({name: (1000, 0) for name in order})
    builder.setupHorizontalHeader(ascent=800, descent=-200)
    return builder.font


def test_current_brands_replace_the_original_icons(variable):
    names = {0xE7B0: "dev-docker", 0xF0868: "md-docker", 0xF517: "fa-blender"}
    brands = {"docker": "M0 0H24V24H0Z", "blender": "M0 0H24V24H0Z"}
    font = add_symbols(compile_static(variable, REGULAR), _symbols(names), brands)
    glyphs = {code: font["glyf"][font.getBestCmap()[code]] for code in names}
    assert glyphs[0xE7B0] == glyphs[0xF0868] != glyphs[0xF517]
    square = glyphs[0xE7B0]
    assert (square.xMin, square.xMax, square.yMax - square.yMin) == (0, ADVANCE, ADVANCE)


@pytest.mark.parametrize(
    ("icon", "found"),
    [
        ("dev-nodejs", "nodedotjs"),
        ("md-language_python", "python"),
        ("fa-blender", None),
        ("dev-blender", "blender"),
        ("cod-python", None),
        ("seti-shell", None),
        ("dev-missing", None),
    ],
)
def test_brand_names(icon, found):
    brands = {name: name for name in ("nodedotjs", "python", "blender", "shell")}
    assert find_brand(icon, brands) == found


def test_requested_icons_enter_with_their_own_code(variable):
    font = add_symbols(compile_static(variable, REGULAR), _symbols({0xE7B0: "dev-docker"}), {})
    for code in EXTRA_ICONS:
        icon = font["glyf"][font.getBestCmap()[code]]
        assert 0 <= icon.xMin < icon.xMax <= ADVANCE
