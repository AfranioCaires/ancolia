"""Alphabets the features apply to, and the languages that need forms of their own."""

from ancolia.opentype.features.syntax import block, rules

# Without declaring each alphabet, ligatures would vanish from lines written in it.
_SYSTEMS = ("DFLT dflt", "latn dflt", "latn ROM", "latn MOL", "cyrl dflt", "grek dflt")
_COMMA_BELOW = {
    "scedilla": "uni0219",
    "Scedilla": "uni0218",
    "uni0163": "uni021B",
    "uni0162": "uni021A",
}


def language_systems() -> str:
    return "\n".join(f"languagesystem {system};" for system in _SYSTEMS)


def localized_forms() -> str:
    """Romanian and Moldavian want a comma where Turkish wants a cedilla."""
    body = rules(_COMMA_BELOW)
    return block("locl", "script latn;", "language ROM;", body, "language MOL;", body)
