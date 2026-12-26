"""Icons Ancolia adds to those of Nerd Fonts, at the request of its users.

The code of an icon never changes and is never reused: it is written in other people's settings.
"""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Icon:
    name: str
    path: str
    """SVG path in a square with a side of `brands.BRAND_SIZE`."""
    source: str
    license: str


EXTRA_ICONS = {
    0xF2000: Icon(
        name="blood",
        path=(
            "M11.158 1.482A.977.977 0 0 1 12.843 1.482"
            "L18.655 11.378A7.717 7.717 0 1 1 5.347 11.378Z"
        ),
        source="https://github.com/anomalyco/blood",
        license="MIT",
    ),
}
"""The block starts right after the last code Nerd Fonts uses."""
