"""The icons as Nerd Fonts publishes them."""

import zipfile

from fontTools.ttLib import TTFont

from ancolia.download import cached, download

_RELEASE = "v3.4.0"
_ARCHIVE = (
    f"https://github.com/ryanoasis/nerd-fonts/releases/download/{_RELEASE}/NerdFontsSymbolsOnly.zip"
)
_MEMBER = "SymbolsNerdFontMono-Regular.ttf"
_LAST_ASCII = 0x7F


def load_symbols() -> TTFont:
    file = cached(f"nerd-fonts-{_RELEASE}.ttf")
    if not file.exists():
        file.write_bytes(zipfile.ZipFile(download(_ARCHIVE)).read(_MEMBER))
    return TTFont(file)


def icon_names(symbols: TTFont) -> dict[int, str]:
    """Code -> full name, such as `dev-docker`."""
    return {code: name for code, name in symbols.getBestCmap().items() if code > _LAST_ASCII}
