"""Language codes in their three-letter form, which both databases can be compared by."""

import re

from langcodes import Language

_THREE_LETTERS = 3


def three_letter_code(tag: str) -> str | None:
    code = re.split("[-_]", tag)[0]
    if len(code) == _THREE_LETTERS:
        return code
    try:
        return Language.get(code).to_alpha3()
    except LookupError:
        return None


def macrolanguage(code: str) -> str:
    return Language.get(code).prefer_macrolanguage().to_alpha3()
