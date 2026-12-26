"""Small figures and letters: superiors, inferiors, fractions, ordinals and marks."""

from functools import partial

from ancolia.design import CAP_HEIGHT, CENTER, Design, glyph
from ancolia.geometry import Outline

FIGURES = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")
SIGNS = {"plus": "A", "minus": "B", "equal": "C", "parenleft": "D", "parenright": "E"}
"""Last hexadecimal digit of the code of each sign in the superior and inferior blocks."""

SCALE = 0.6
POSITIONS = {"sups": 320, "subs": -140, "numr": 292, "dnom": 0}
"""Height of the baseline of each kind of small figure."""

_LATIN_1_SUPERIORS = {"one": "onesuperior", "two": "twosuperior", "three": "threesuperior"}

FRACTIONS = {
    "onehalf": ("one", "two"),
    "onequarter": ("one", "four"),
    "threequarters": ("three", "four"),
    "onethird": ("one", "three"),
    "twothirds": ("two", "three"),
    "oneeighth": ("one", "eight"),
    "threeeighths": ("three", "eight"),
    "fiveeighths": ("five", "eight"),
    "seveneighths": ("seven", "eight"),
}

FRACTION_SCALE = 0.45


def _centered(d: Design, name: str, scale: float, x: float, y: float) -> Outline:
    return d.small(name, scale).shift(x - CENTER * scale, y)


def _register(name: str, source: str, position: str) -> None:
    draw = partial(_centered, name=source, scale=SCALE, x=CENTER, y=POSITIONS[position])
    glyph(name)(draw)


for value, figure in enumerate(FIGURES):
    for position in POSITIONS:
        _register(f"{figure}.{position}", figure, position)
    _register(_LATIN_1_SUPERIORS.get(figure, f"uni207{value}"), figure, "sups")
    _register(f"uni208{value}", figure, "subs")

for sign, digit in SIGNS.items():
    _register(f"uni207{digit}", sign, "sups")
    _register(f"uni208{digit}", sign, "subs")

_register("nsuperior", "n", "sups")
_register("ⁱ", "i", "sups")


@glyph("fraction")
def _fraction(d: Design) -> Outline:
    return d.stroke((80, -10), (520, CAP_HEIGHT + 10), width=d.dense(0.75))


def _single_cell(d: Design, *, above: str, below: str) -> Outline:
    return (
        _centered(d, above, FRACTION_SCALE, 140, CAP_HEIGHT * (1 - FRACTION_SCALE))
        + _centered(d, below, FRACTION_SCALE, 460, 0)
        + d.stroke((95, 25), (505, CAP_HEIGHT - 25), width=d.dense(0.5))
    )


for name, (above, below) in FRACTIONS.items():
    glyph(name)(partial(_single_cell, above=above, below=below))


def _ordinal(d: Design, *, letter: str) -> Outline:
    return _centered(d, letter, 0.65, CENTER, 372) + d.bar(265, 145, 455, d.dense(0.75))


glyph("ordfeminine")(partial(_ordinal, letter="a"))
glyph("ordmasculine")(partial(_ordinal, letter="o"))


@glyph("trademark")
def _trademark(d: Design) -> Outline:
    return _centered(d, "T", 0.47, 150, 387) + _centered(d, "M", 0.47, 440, 387)


@glyph("registered")
def _registered(d: Design) -> Outline:
    frame = d.ring(50, 110, 550, 620, 220, width=d.dense(0.6))
    return frame + _centered(d, "R", 0.42, 310, 212)
