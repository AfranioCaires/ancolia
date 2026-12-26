from ancolia.glyphs.ligatures.registry import LIGATURE_SETS, SPACER
from ancolia.opentype.features.syntax import lookup

type Sequence = tuple[str, ...]


def ligature_lookups(tag: str) -> str:
    # Longest first, so that `===` does not become `==` followed by `=`.
    ordered = sorted(LIGATURE_SETS[tag].items(), key=lambda item: -len(item[0]))
    return "\n".join(_lookup(tag, *item) for item in ordered)


def _lookup(tag: str, names: Sequence, ligature: str) -> str:
    first, *rest = names
    tail = " ".join(rest)
    replacements = [SPACER] * len(rest) + [ligature]
    # The last glyph goes first: until then, the others keep the names the context looks for.
    substitutions = [_substitution(names, i, replacements[i]) for i in reversed(range(len(names)))]
    return lookup(
        f"{tag}_{'_'.join(names)}",
        # A run longer than the ligature (`====`, `>>>>`) stays as it was typed.
        f"ignore sub {first} {first}' {tail};",
        f"ignore sub {first}' {tail} {rest[-1]};",
        *substitutions,
    )


def _substitution(names: Sequence, i: int, replacement: str) -> str:
    before, after = " ".join([SPACER] * i), " ".join(names[i + 1 :])
    return f"sub {before} {names[i]}' {after} by {replacement};"
