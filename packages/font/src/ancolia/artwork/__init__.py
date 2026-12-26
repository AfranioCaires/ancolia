"""Images of the repository, drawn with the letters of the font itself."""

from collections.abc import Iterator
from pathlib import Path

from ancolia.artwork.banner import draw_banner
from ancolia.paths import ASSETS

_IMAGES = {"banner.svg": draw_banner}


def write_artwork() -> Iterator[Path]:
    ASSETS.mkdir(exist_ok=True)
    for name, draw in _IMAGES.items():
        target = ASSETS / name
        target.write_text(draw(), encoding="utf-8", newline="\n")
        yield target
