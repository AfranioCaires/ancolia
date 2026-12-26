import string

import pytest

from ancolia.design import ADVANCE
from ancolia.glyphs.accents.above import ABOVE
from ancolia.glyphs.accents.below import BELOW
from ancolia.opentype.features import FEATURES
from ancolia.opentype.hinting import autohint
from ancolia.opentype.styles import STATIC_STYLES, file_stem

PORTUGUESE = "ÀÁÂÃÇÉÊÍÓÔÕÚàáâãçéêíóôõú"
TERMINAL = "─│┌┐└┘├┤┬┴┼═║╔╗╚╝╭╮╯╰█▀▄░▒▓\ue0b0\ue0b2"


def test_every_glyph_has_the_same_advance(static):
    marks = {f"uni{ord(mark):04X}" for mark in ABOVE | BELOW}
    for name, (advance, _) in static["hmtx"].metrics.items():
        assert advance == (0 if name in marks else ADVANCE), name
    assert static["post"].isFixedPitch


def test_covers_code_portuguese_and_terminal(variable):
    needed = set(map(ord, string.printable[:95] + PORTUGUESE + TERMINAL + "\u00a0"))
    assert needed <= variable.getBestCmap().keys()


def test_covers_latin_languages(variable):
    latin = {*range(0x20, 0x7F), *range(0xA0, 0x180), *range(0x1EA0, 0x1EFA)}
    assert latin <= variable.getBestCmap().keys()


def test_hinting_keeps_drawings_and_features(static):
    hinted = autohint(static)
    assert hinted.getGlyphOrder()[: len(static.getGlyphOrder())] == static.getGlyphOrder()
    assert hinted["glyf"]["n"].program.getBytecode()
    assert {"GSUB", "GPOS"} <= set(hinted.keys())
    # Boxes and blocks have to join, so they stay off the grid.
    assert not hinted["glyf"][hinted.getBestCmap()[0x2588]].program.getBytecode()


def test_windows_does_not_clip_letters(static):
    glyphs, os2 = static["glyf"], static["OS/2"]
    for name in static.getBestCmap().values():
        glyph = glyphs[name]
        if glyph.numberOfContours:
            assert glyph.yMax <= os2.usWinAscent and -glyph.yMin <= os2.usWinDescent, name


def test_typo_metrics_flag_is_valid_and_agrees_with_hhea(static):
    os2, hhea = static["OS/2"], static["hhea"]
    assert os2.version >= 4 and os2.fsSelection & (1 << 7)
    assert (os2.sTypoAscender, os2.sTypoDescender) == (hhea.ascent, hhea.descent)


def test_styles_link_as_one_family():
    assert len({file_stem("X", style) for style in STATIC_STYLES}) == 4


def test_every_feature_changes_something():
    assert all(feature.substitutions for feature in FEATURES)


def test_every_style_has_the_same_clipping_height(static, variable):
    for field in ("usWinAscent", "usWinDescent"):
        assert getattr(static["OS/2"], field) == getattr(variable["OS/2"], field)


def test_every_file_carries_the_license(static, variable):
    for font in (static, variable):
        assert "MIT License" in font["name"].getDebugName(13)
        assert font["name"].getDebugName(0).startswith("Copyright")


@pytest.mark.parametrize(
    "alphabet",
    [
        "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ",
        "ҐЄІЇЎЂЃЅЈЉЊЋЌЏҒҚҢҮҰҺӘӨҖҲҶ",
        "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩΆΈΉΊΌΎΏΪΫ",
    ],
)
def test_every_alphabet_is_complete(variable, alphabet):
    missing = {c for c in alphabet + alphabet.lower() if ord(c) not in variable.getBestCmap()}
    assert not missing


def test_ligatures_work_in_every_script(variable):
    scripts = {record.ScriptTag for record in variable["GSUB"].table.ScriptList.ScriptRecord}
    assert {"latn", "cyrl", "grek"} <= scripts
