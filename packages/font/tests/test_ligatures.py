import pytest
from fontTools.agl import toUnicode

from ancolia.glyphs.ligatures.registry import DEFAULT_SET, LIGATURE_SETS, SPACER

SEQUENCES = [
    (tag, "".join(map(toUnicode, names)), ligature)
    for tag, ligatures in LIGATURE_SETS.items()
    for names, ligature in ligatures.items()
]


@pytest.mark.parametrize("context", ["{}", "a {} b"], ids=["alone", "between letters"])
@pytest.mark.parametrize(("tag", "text", "ligature"), SEQUENCES, ids=lambda value: str(value))
def test_sequence_becomes_one_ligature(shape, tag, text, ligature, context):
    glyphs = [name for name in shape(context.format(text), **{tag: True}) if ".liga" in name]
    assert glyphs == [SPACER] * (len(text) - 1) + [ligature]


@pytest.mark.parametrize("tag", LIGATURE_SETS.keys() - {DEFAULT_SET})
def test_language_ligatures_are_off_by_default(shape, tag):
    for names, ligature in LIGATURE_SETS[tag].items():
        assert ligature not in shape("".join(map(toUnicode, names)))


@pytest.mark.parametrize("text", ["====", ">>>>", "-----", "::::", "////", "wwww", "#####"])
def test_longer_runs_stay_as_typed(shape, text):
    assert not [name for name in shape(text) if name.endswith(".liga")]


def test_ligatures_can_be_turned_off(shape):
    assert shape("->", calt=False) == ["hyphen", "greater"]


def test_consecutive_ligatures_do_not_merge(shape):
    assert shape("=>//") == [SPACER, "equal_greater.liga", SPACER, "slash_slash.liga"]
