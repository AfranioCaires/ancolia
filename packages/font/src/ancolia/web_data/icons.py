"""The icons of the Nerd Font version, in the order the page shows them."""

from dataclasses import dataclass

from fontTools.ttLib import TTFont

from ancolia.nerd.collection import icon_names, load_symbols
from ancolia.nerd.icons import EXTRA_ICONS

_FIRST_ICONS = """git github_badge python rust typescript react go java javascript_alt ruby php
html5 css3 nodejs_small docker blood linux apple windows11 android swift vim postgresql redis
mongodb netlify sqlite aws googlecloud kubernetes terraform graphql svelte vuejs angular laravel
django ubuntu debian archlinux fedora nixos elixir haskell scala kotlin dart lua perl npm yarn
figma chrome firefox"""

_COLLECTIONS = ("cod", "oct", "fa", "weather", "md", "dev", "seti", "linux")
"""The others, such as terminal separators, come last."""


@dataclass(frozen=True, slots=True)
class _Entry:
    code: int
    collection: str
    name: str

    @property
    def order(self) -> tuple[int, int]:
        positions = {name: i for i, name in enumerate(_COLLECTIONS)}
        return positions.get(self.collection, len(positions)), self.code


def list_icons(font: TTFont) -> list[dict[str, str]]:
    """The most common languages and tools first, then collection by collection."""
    present = font.getBestCmap()
    published = [
        _entry(code, name) for code, name in icon_names(load_symbols()).items() if code in present
    ]
    entries = [_Entry(code, "", icon.name) for code, icon in EXTRA_ICONS.items()]
    entries += sorted(published, key=lambda entry: entry.code)

    by_name: dict[str, _Entry] = {}
    for entry in entries:
        by_name.setdefault(entry.name, entry)
    first = [by_name[name] for name in _FIRST_ICONS.split() if name in by_name]
    rest = sorted(set(entries) - set(first), key=lambda entry: entry.order)
    return [
        {
            "character": chr(entry.code),
            "code": f"{entry.code:X}",
            "name": entry.name.replace("_", " "),
        }
        for entry in first + rest
    ]


def _entry(code: int, full_name: str) -> _Entry:
    """`md-language_python` is `language_python`, from the collection `md`."""
    collection, _, name = full_name.rpartition("-")
    return _Entry(code, collection.split("-")[0], name or full_name)
