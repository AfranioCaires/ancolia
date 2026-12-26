"""Files that come from other projects."""

from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

from ancolia.paths import CACHE

_TIMEOUT_SECONDS = 120


def download(url: str) -> BytesIO:
    with urlopen(url, timeout=_TIMEOUT_SECONDS) as response:
        return BytesIO(response.read())


def cached(name: str) -> Path:
    """Where a download is kept between runs."""
    CACHE.mkdir(exist_ok=True)
    return CACHE / name
