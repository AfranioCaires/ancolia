"""The page and the font have to agree; the types check everything else."""

import re

import pytest

from ancolia.opentype.features import FEATURES
from ancolia.paths import WEB

SOURCE = WEB / "src"
WORDS = sorted((SOURCE / "shared" / "i18n" / "words").glob("*.ts"))
ENGLISH = next(path for path in WORDS if path.stem == "en")


@pytest.mark.parametrize("words", WORDS, ids=lambda path: path.stem)
def test_every_alternate_has_a_name(words):
    names = words.read_text(encoding="utf-8").partition("alternates: [")[2].partition("]")[0]
    lines = [line for line in names.splitlines() if line.strip()]
    assert len(lines) == sum(feature.is_character_variant for feature in FEATURES)


def test_every_text_is_used():
    sources = [
        path for path in SOURCE.rglob("*") if path.suffix in {".astro", ".ts"} and path not in WORDS
    ]
    code = "\n".join(path.read_text(encoding="utf-8") for path in sources)
    keys = re.findall(r"^  (\w+):", ENGLISH.read_text(encoding="utf-8"), re.MULTILINE)
    assert keys
    assert [key for key in keys if not re.search(rf"\b{key}\b", code)] == []
