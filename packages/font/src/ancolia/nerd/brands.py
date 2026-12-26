"""Current brand logos for the Nerd Font version, from the Simple Icons project.

Nerd Fonts releases a few times a year, and logos change in between.
"""

import json
import re
import tarfile
from collections.abc import Mapping
from io import BytesIO

from ancolia.download import cached, download
from ancolia.nerd.brand_names import possible_brands

BRAND_SIZE = 24
"""Side of the square each brand is drawn in."""

_RELEASE = "16.41.0"
_ARCHIVE = f"https://registry.npmjs.org/simple-icons/-/simple-icons-{_RELEASE}.tgz"
_DATA = "package/data/simple-icons.json"
_ICON = re.compile(r"package/icons/(.+)\.svg")
_PATH = re.compile(r' d="([^"]+)"')

_PROJECT_LICENSE = "CC0-1.0"
_FREE_LICENSES = {_PROJECT_LICENSE, "MIT", "Apache-2.0", "BSD-3-Clause", "Unlicense"}
"""The project is CC0, but some brands impose a license; the restrictive ones stay out."""


def load_brands() -> dict[str, str]:
    """SVG path of each brand, by its name in Simple Icons."""
    file = cached(f"simple-icons-{_RELEASE}.json")
    if not file.exists():
        file.write_text(json.dumps(_read_archive(download(_ARCHIVE))), encoding="utf-8")
    return json.loads(file.read_text(encoding="utf-8"))


def find_brand(icon: str, brands: Mapping[str, str]) -> str | None:
    """Current path of a Nerd Fonts icon such as `dev-docker`, if it is a brand."""
    return next((brands[name] for name in possible_brands(icon) if name in brands), None)


def _read_archive(content: BytesIO) -> dict[str, str]:
    with tarfile.open(fileobj=content) as archive:
        restricted = {
            entry["slug"]
            for entry in json.load(archive.extractfile(_DATA))
            if entry.get("license", {}).get("type", _PROJECT_LICENSE) not in _FREE_LICENSES
        }
        icons = ((_ICON.fullmatch(member.name), member) for member in archive)
        return {
            match[1]: _PATH.search(archive.extractfile(member).read().decode())[1]
            for match, member in icons
            if match and match[1] not in restricted
        }
