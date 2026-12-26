"""Fractions, ordinals and the small figures."""

from ancolia.opentype.features.catalog import glyphs_with_suffix
from ancolia.opentype.features.syntax import block, lookup, rules

_POSITIONAL = {"case": ".case", "sups": ".sups", "subs": ".subs", "numr": ".numr", "dnom": ".dnom"}
_ORDINALS = {"a": "ordfeminine", "o": "ordmasculine"}


def fractions() -> str:
    return block(
        "frac",
        lookup("frac_numerator", "sub @digit by @numerator;"),
        lookup("frac_slash", "sub @numerator slash' by fraction;"),
        lookup("frac_denominator", "sub [fraction @denominator] @numerator' by @denominator;"),
    )


def ordinals() -> str:
    return block("ordn", *(f"sub @digit {old}' by {new};" for old, new in _ORDINALS.items()))


def slashed_zero() -> str:
    return block("zero", rules({"zero": "zero.slash"}))


def positional_forms() -> list[str]:
    return [block(tag, rules(glyphs_with_suffix(suffix))) for tag, suffix in _POSITIONAL.items()]
