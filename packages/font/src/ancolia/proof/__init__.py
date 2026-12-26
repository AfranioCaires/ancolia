"""HTML proof to review the drawings in a browser, with every axis and feature."""

from collections.abc import Iterable
from html import escape
from pathlib import Path

from fontTools.agl import toUnicode

from ancolia.glyphs.ligatures.registry import LIGATURE_SETS
from ancolia.opentype.features import FEATURES
from ancolia.proof.samples import ALPHABET, BOXES, CODE, LATIN, LOCATIONS, SYMBOLS, VARIANTS


def write_proof(font: Path, target: Path) -> Path:
    sections = [
        *(
            _section(title, ALPHABET, f"font-variation-settings:{location}")
            for title, location in LOCATIONS.items()
        ),
        _section("code", CODE),
        *(
            _section(f"ligatures {tag}", _typed(sequences), _feature_style(tag))
            for tag, sequences in LIGATURE_SETS.items()
        ),
        *(_section(f"{f.tag} {f.name}", VARIANTS, _feature_style(f.tag)) for f in FEATURES),
        _section("latin", LATIN),
        _section("symbols", SYMBOLS),
        _section("boxes", BOXES),
    ]
    target.write_text(_page(font, "\n".join(sections)), encoding="utf-8")
    return target


def _typed(sequences: Iterable[tuple[str, ...]]) -> str:
    return "  ".join("".join(map(toUnicode, names)) for names in sequences)


def _feature_style(tag: str) -> str:
    return f'font-feature-settings:"{tag}"'


def _section(title: str, text: str, style: str = "") -> str:
    return f"<h2>{escape(title)}</h2>\n<pre style='{style}'>{escape(text)}</pre>"


def _page(font: Path, body: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Proof</title>
<style>
@font-face {{ font-family: Proof; src: url("{font.resolve().as_uri()}"); font-weight: 200 800; }}
body {{ margin: 32px; font-family: Proof; }}
h2 {{ margin: 28px 0 4px; font-size: 13px; font-weight: 400; color: #666; }}
pre {{ margin: 0; font: 34px/1.2 Proof; white-space: pre-wrap; }}
</style>
{body}
</html>
"""
