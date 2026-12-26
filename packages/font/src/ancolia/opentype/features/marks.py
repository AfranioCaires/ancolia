"""Where combining marks attach to letters and to each other."""

import math
from collections.abc import Iterable

from ancolia.design import ADVANCE, CENTER
from ancolia.design.axes import SLANT
from ancolia.glyphs.accents.above import ABOVE, MARK_HEIGHT
from ancolia.glyphs.accents.below import BELOW
from ancolia.glyphs.accents.placement import LOWER_MARK_BASE, MARK_GAP, UPPER_MARK_BASE
from ancolia.opentype.features.classes import LOWERCASE
from ancolia.opentype.features.syntax import block, glyph_class

_MARK_CENTER = CENTER - ADVANCE
"""Combining marks are drawn over the previous cell."""


def mark_positions() -> str:
    above, below = _mark_class(ABOVE), _mark_class(BELOW)
    stacked = LOWER_MARK_BASE + MARK_HEIGHT + MARK_GAP
    baseline = f"{_anchor(CENTER, 0)} mark @below;"
    return "\n".join(
        [
            f"markClass {above} {_anchor(_MARK_CENTER, LOWER_MARK_BASE)} @above;",
            f"markClass {below} {_anchor(_MARK_CENTER, 0)} @below;",
            block(
                "mark",
                f"pos base {glyph_class(sorted(LOWERCASE))}"
                f" {_anchor(CENTER, LOWER_MARK_BASE)} mark @above {baseline}",
                f"pos base @uppercase"
                f" <anchor {_leaning_center()} {UPPER_MARK_BASE}> mark @above {baseline}",
            ),
            block("mkmk", f"pos mark {above} {_anchor(_MARK_CENTER, stacked)} mark @above;"),
        ]
    )


def _leaning_center() -> str:
    """The mark follows a slanted letter: each height has its own shift."""
    slope = math.tan(math.radians(-SLANT.minimum))
    lean = round((UPPER_MARK_BASE - LOWER_MARK_BASE) * slope)
    return f"({SLANT.tag}={SLANT.minimum:g}:{CENTER + lean:g} {SLANT.tag}=0:{CENTER:g})"


def _mark_class(marks: Iterable[str]) -> str:
    return glyph_class(f"uni{ord(mark):04X}" for mark in marks)


def _anchor(x: float, y: float) -> str:
    return f"<anchor {x:g} {y:g}>"
