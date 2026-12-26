"""Letters that look exactly like a Latin one."""

from functools import partial

from ancolia.design import Design, glyph
from ancolia.geometry import Outline

SAME_AS_LATIN = dict(
    zip("АВЕКМНОРСТХЅІЈҮӀԚԜаеорсухѕіјһԛԝӏ", "ABEKMHOPCTXSIJYIQWaeopcyxsijhqwl", strict=True)
) | {"Ӕ": "AE", "ӕ": "ae", "Ҫ": "Ccedilla", "ҫ": "ccedilla"}

ALTERNATES = {"а": "single", "у": "straight", "і": "hook"}
"""Letters that also follow the alternate of their Latin twin."""


def _same_as(d: Design, *, base: str) -> Outline:
    return d[base]


def register_shared(letters: dict[str, str], alternates: dict[str, str]) -> None:
    for letter, latin in letters.items():
        glyph(letter)(partial(_same_as, base=latin))
        if suffix := alternates.get(letter):
            glyph(f"{letter}.{suffix}")(partial(_same_as, base=f"{latin}.{suffix}"))


register_shared(SAME_AS_LATIN, ALTERNATES)
