"""Gives each sequence its drawing."""

from collections.abc import Iterable
from functools import partial

from ancolia.glyphs.ligatures.arrows import arrow
from ancolia.glyphs.ligatures.bars import bars, inequality, rails, triangle
from ancolia.glyphs.ligatures.registry import DEFAULT_SET, register
from ancolia.glyphs.ligatures.respaced import respaced
from ancolia.glyphs.ligatures.sequences import (
    ARROWS,
    EQUALITIES,
    INEQUALITIES,
    OPTIONAL,
    RAILS,
    RESPACED,
    TRIANGLES,
)


def _register_arrows(tag: str, texts: Iterable[str]) -> None:
    for text in texts:
        register(tag, text, partial(arrow, text=text))


def _register_respaced(tag: str, texts: Iterable[str]) -> None:
    for text in texts:
        register(tag, text, partial(respaced, text=text))


def _register_default() -> None:
    _register_arrows(DEFAULT_SET, ARROWS.split())
    for text, count in EQUALITIES.items():
        struck = text.strip("=") != ""
        register(DEFAULT_SET, text, partial(bars, count=count, struck=struck))
    for text, name in INEQUALITIES.items():
        register(DEFAULT_SET, text, partial(inequality, name=name))
    for text in TRIANGLES:
        register(DEFAULT_SET, text, partial(triangle, text=text))
    for text, name in RAILS.items():
        register(DEFAULT_SET, text, partial(rails, name=name, count=len(text)))
    _register_respaced(DEFAULT_SET, RESPACED.split())


def _register_optional() -> None:
    for tag, families in OPTIONAL.items():
        _register_arrows(tag, families.get("arrows", ()))
        _register_respaced(tag, families.get("respaced", ()))
        for text in families["unequal"]:
            register(tag, text, partial(bars, count=2, struck=True))


_register_default()
_register_optional()
