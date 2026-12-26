"""Whether the font has every letter a text or an alphabet needs."""

import unicodedata
from collections.abc import Set

_DOTTED_CIRCLE = "◌"
_NOTATION = str.maketrans("", "", "{}" + _DOTTED_CIRCLE)
"""What the database writes around letters that are not part of them."""


def covers(text: str, characters: Set[int]) -> bool:
    composed = unicodedata.normalize("NFC", text)
    return all(char.isspace() or ord(char) in characters for char in composed)


def covers_alphabet(alphabet: str, characters: Set[int]) -> bool | None:
    """None when the database does not know the alphabet."""
    if not alphabet:
        return None
    letters = alphabet.translate(_NOTATION)
    return covers(letters, characters) and all(
        covers(letter.upper(), characters) for letter in letters.split()
    )
