"""Data and fonts the page in `apps/web/` reads. All of it is generated from `dist/`."""

import json
import shutil
from collections.abc import Iterable
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

from ancolia.paths import WEB
from ancolia.web_data.characters import list_alternates, list_characters, list_ligatures
from ancolia.web_data.icons import list_icons
from ancolia.web_data.languages import list_languages
from ancolia.web_data.outlines import encode_glyphs

_GENERATED = WEB / "src" / "generated"


def write_web_data(variable: Path, nerd: Path) -> None:
    data, fonts = _GENERATED / "data", _GENERATED / "fonts"
    for folder in (data, fonts):
        folder.mkdir(parents=True, exist_ok=True)

    font = TTFont(variable)
    characters = {
        "characters": list_characters(font),
        "ligatures": list_ligatures(),
        "alternates": list_alternates(),
    }
    names = dict.fromkeys(entry["glyph"] for group in characters.values() for entry in group)
    icons = list_icons(TTFont(nerd))
    _write_json(data / "characters.json", characters)
    _write_json(data / "glyphs.json", encode_glyphs(font, names))
    _write_json(data / "icons.json", icons)
    _write_json(data / "languages.json", list_languages(variable))

    shutil.copyfile(variable.with_suffix(".woff2"), fonts / "ancolia-mono.woff2")
    _write_icon_font(nerd, (icon["character"] for icon in icons), fonts / "ancolia-icons.woff2")


def _write_json(target: Path, content: object) -> None:
    text = json.dumps(content, ensure_ascii=False, separators=(",", ":"))
    target.write_text(text, encoding="utf-8")


def _write_icon_font(nerd: Path, characters: Iterable[str], target: Path) -> None:
    font = TTFont(nerd)
    subsetter = subset.Subsetter(subset.Options(hinting=False, layout_features=[]))
    subsetter.populate(text="".join(characters))
    subsetter.subset(font)
    font.flavor = "woff2"
    font.save(target)
