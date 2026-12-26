"""Puts every feature together, in the order they apply."""

from ancolia.glyphs.ligatures.registry import DEFAULT_SET
from ancolia.opentype.features.catalog import FEATURES, LIGATURE_FEATURES
from ancolia.opentype.features.classes import class_definitions
from ancolia.opentype.features.context import contextual_lookups
from ancolia.opentype.features.languages import language_systems, localized_forms
from ancolia.opentype.features.ligatures import ligature_lookups
from ancolia.opentype.features.marks import mark_positions
from ancolia.opentype.features.numbers import (
    fractions,
    ordinals,
    positional_forms,
    slashed_zero,
)
from ancolia.opentype.features.syntax import block, label, rules


def feature_code() -> str:
    # What changes the meaning of a sequence comes before the common ligatures, and what depends
    # on the neighbours comes after them.
    return "\n".join(
        [
            language_systems(),
            class_definitions(),
            localized_forms(),
            fractions(),
            *(block(f.tag, label(f), rules(f.substitutions)) for f in FEATURES),
            slashed_zero(),
            *positional_forms(),
            ordinals(),
            *(block(f.tag, label(f), ligature_lookups(f.tag)) for f in LIGATURE_FEATURES),
            block(DEFAULT_SET, ligature_lookups(DEFAULT_SET), contextual_lookups()),
            mark_positions(),
        ]
    )
