"""Decides how well the font supports a language, from every script it is written in."""

import re
from collections.abc import Sequence, Set
from dataclasses import dataclass, replace
from enum import StrEnum

from ancolia.web_data.languages.coverage import covers_alphabet


class Support(StrEnum):
    NO = "no"
    YES = "yes"
    OTHER_SCRIPT = "latin"
    """Covered only in a script that is not the one the language uses most."""
    UNKNOWN = "unsure"


COVERED = (Support.YES, Support.OTHER_SCRIPT)

_SCRIPTS = {"Latn", "Cyrl", "Grek"}
_MANY_SCRIPTS = {"som", "aze", "mon"}
"""Languages also official in Latin or Cyrillic, unlike what the database says."""
_UNCOVERED_SCRIPT = re.compile("Arabic|Chinese")


@dataclass(frozen=True, slots=True)
class Verdict:
    support: Support
    language: object
    """The entry of the database, among those of the same language, the verdict is about."""


def judge(code: str, variants: Sequence, characters: Set[int], in_hyperglot: bool) -> Verdict:
    verdict = _judge_letters(variants, characters, in_hyperglot)
    if verdict.support not in COVERED:
        return verdict
    if code in _MANY_SCRIPTS:
        return replace(verdict, support=Support.YES)
    if _UNCOVERED_SCRIPT.search(verdict.language.name):
        return replace(verdict, support=Support.OTHER_SCRIPT)
    return verdict


def _judge_letters(variants: Sequence, characters: Set[int], in_hyperglot: bool) -> Verdict:
    states = [covers_alphabet(v.exemplar_chars.base, characters) for v in variants]
    population = max(v.population for v in variants)
    main = [
        (variant, state)
        for variant, state in zip(variants, states, strict=True)
        if variant.population == population
    ]
    complete_main = [variant for variant, state in main if state]
    complete = [variant for variant, state in zip(variants, states, strict=True) if state]
    fallback = main[0][0]

    if complete_main:
        return Verdict(Support.YES, complete_main[0])
    if complete:
        return Verdict(Support.OTHER_SCRIPT, complete[0])
    if in_hyperglot and all(state is None for _, state in main):
        return Verdict(Support.YES, fallback)
    if all(state is None for state in states) and any(v.script in _SCRIPTS for v, _ in main):
        return Verdict(Support.UNKNOWN, fallback)
    return Verdict(Support.NO, fallback)
