"""Punctuation and operators at capital height."""

from functools import partial

from ancolia.design import CAP_HEIGHT, MATH_AXIS, X_HEIGHT, Design, glyph
from ancolia.geometry import Outline

_CAP_MIDDLE = CAP_HEIGHT / 2
_BRACKET_MIDDLE = 340

RAISED = {
    CAP_HEIGHT / 2 - MATH_AXIS: (
        "hyphen endash emdash plus minus equal less greater multiply divide bullet periodcentered "
        "guilsinglleft guilsinglright guillemotleft guillemotright arrowleft arrowright "
        "arrowboth arrowdblleft arrowdblright asterisk"
    ),
    _CAP_MIDDLE - X_HEIGHT / 2: "colon",
    _CAP_MIDDLE - _BRACKET_MIDDLE: (
        "parenleft parenright bracketleft bracketright braceleft braceright"
    ),
    _CAP_MIDDLE - 280: "at",
    CAP_HEIGHT - X_HEIGHT: "exclamdown questiondown",
}
"""How much each group rises."""


def _raised(d: Design, *, name: str, rise: float) -> Outline:
    return d[name].shift(0, rise)


for rise, names in RAISED.items():
    for name in names.split():
        glyph(f"{name}.case")(partial(_raised, name=name, rise=rise))
