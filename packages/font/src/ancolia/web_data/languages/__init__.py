"""Languages the font covers, according to two public databases: gflanguages and Hyperglot."""

from collections import defaultdict
from collections.abc import Sequence, Set
from dataclasses import asdict, dataclass
from pathlib import Path

from fontTools.ttLib import TTFont
from gflanguages import LoadLanguages

from ancolia.web_data.languages.codes import macrolanguage, three_letter_code
from ancolia.web_data.languages.coverage import covers
from ancolia.web_data.languages.hyperglot import covered_languages
from ancolia.web_data.languages.names import ALIASES, english_name, native_name
from ancolia.web_data.languages.support import COVERED, Support, judge

_UNKNOWN_POPULATION = 0


@dataclass(frozen=True, slots=True)
class LanguageEntry:
    """`LanguageEntry` in `apps/web/src/shared/data/types.ts`."""

    code: str
    english: str
    native: str
    phrase: str
    support: Support
    alias: str


def list_languages(font: Path) -> list[dict[str, str]]:
    """From the most spoken language to the least spoken one."""
    characters = set(TTFont(font).getBestCmap())
    covered = covered_languages(font)
    known = _variants_by_code()
    ranked = [
        (max(v.population for v in variants), _entry(code, variants, characters, code in covered))
        for code, variants in known.items()
    ]
    ranked += [
        (_UNKNOWN_POPULATION, LanguageEntry(code, name, "", "", Support.YES, _alias(code)))
        for code, name in covered.items()
        if code not in known and macrolanguage(code) not in known
    ]
    ranked.sort(key=lambda item: (-item[0], item[1].english))
    return [asdict(entry) for _, entry in ranked]


def _variants_by_code() -> dict[str, list]:
    """The database has one entry for each script a language is written in."""
    variants = defaultdict(list)
    for language in LoadLanguages().values():
        if code := three_letter_code(language.id):
            variants[code].append(language)
    return variants


def _entry(
    code: str, variants: Sequence, characters: Set[int], in_hyperglot: bool
) -> LanguageEntry:
    verdict = judge(code, variants, characters, in_hyperglot)
    language, is_covered = verdict.language, verdict.support in COVERED
    native = native_name(code, language.autonym or "")
    phrase = language.sample_text.styles.strip()
    # A language the font does not cover is still listed by its own name, in another font.
    if is_covered and not covers(native, characters):
        native = ""
    if not is_covered or not covers(phrase, characters):
        phrase = ""
    return LanguageEntry(
        code=language.id.split("_")[0],
        english=english_name(language.name),
        native=native,
        phrase=phrase,
        support=verdict.support,
        alias=_alias(code),
    )


def _alias(code: str) -> str:
    return ALIASES.get(code, "")
