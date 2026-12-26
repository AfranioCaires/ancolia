"""Names of the languages, where the database is wrong or knows only one of them."""

import re

OWN_NAMES = {
    "ind": "Bahasa Indonesia",
    "jav": "Basa Jawa",
    "msa": "Bahasa Melayu",
    "srp": "Српски",
}
"""What speakers call them."""

ALIASES = {
    "gil": "Kiribati",
    "kek": "Q'eqchi'",
    "kon": "Kikongo",
    "kua": "Oshiwambo",
    "mas": "Maasai",
    "mwp": "Kala Lagaw Ya",
    "ndo": "Oshiwambo",
    "nrf": "Jèrriais",
    "oss": "Ossetian",
    "pam": "Kapampangan",
    "run": "Kirundi",
}
"""Other names people may search for."""

_SCRIPT_NOTE = re.compile(
    r"\s*\((Simplified|Latin|Cyrillic|Traditional)\)|, (Latin|Cyrillic|Arabic)$"
)
_FINAL_NOTE = re.compile(r"\s*\(.*\)$")


def english_name(name: str) -> str:
    return _SCRIPT_NOTE.sub("", name)


def native_name(code: str, autonym: str) -> str:
    return _FINAL_NOTE.sub("", OWN_NAMES.get(code, autonym.strip()))
