"""Pieces of the feature language."""

from collections.abc import Iterable, Mapping

from ancolia.opentype.features.catalog import Feature


def block(tag: str, *body: str) -> str:
    return "\n".join([f"feature {tag} {{", *body, f"}} {tag};"])


def lookup(name: str, *rules: str) -> str:
    return "\n".join([f"lookup {name} {{", *rules, f"}} {name};"])


def rules(substitutions: Mapping[str, str]) -> str:
    return "\n".join(f"sub {old} by {new};" for old, new in substitutions.items())


def glyph_class(names: Iterable[str]) -> str:
    return f"[{' '.join(names)}]"


def label(feature: Feature) -> str:
    """The name of a feature, in the form its kind asks for."""
    name = f'name "{feature.name}";'
    if feature.is_character_variant:
        return f"cvParameters {{ FeatUILabelNameID {{ {name} }}; }};"
    return f"featureNames {{ {name} }};"
