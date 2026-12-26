import pytest


def test_colon_rises_between_figures(shape):
    assert shape("12:30")[2] == "colon.case"
    assert shape("a:b")[1] == "colon"


@pytest.mark.parametrize("text", ["3x4", "10x20", "1920x1080"])
def test_x_between_figures_multiplies(shape, text):
    assert "multiply" in shape(text)


@pytest.mark.parametrize("text", ["0x1F", "0x10", "mat4x4", "a_4x4", "x86"])
def test_x_in_code_stays_a_letter(shape, text):
    assert "multiply" not in shape(text)


def test_hyphen_rises_between_capitals(shape):
    assert shape("A-B")[1] == "hyphen.case"
    assert shape("a-b")[1] == "hyphen"


def test_fraction(shape):
    assert shape("13/24", frac=True) == [
        "one.numr", "three.numr", "fraction", "two.dnom", "four.dnom",
    ]  # fmt: skip


def test_ordinals_need_a_figure(shape):
    assert shape("1a ao", ordn=True) == ["one", "ordfeminine", "space", "a", "o"]


def test_romanian_uses_comma_below(shape):
    assert shape("ş", language="ro") == ["uni0219"]
    assert shape("ş", language="tr") == ["scedilla"]


def test_combining_marks_attach_without_taking_a_cell(shape):
    assert shape("x\u0301") == ["x", "uni0301"]
    assert shape("a\u0301") == ["aacute"]
