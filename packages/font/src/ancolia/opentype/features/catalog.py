"""The features people can turn on, with the name applications show."""

from dataclasses import dataclass

from ancolia.design import GLYPHS


@dataclass(frozen=True, slots=True)
class Feature:
    tag: str
    name: str
    suffixes: tuple[str, ...] = ()
    """Suffixes of the alternate glyphs the feature turns on, such as `.slash`."""

    @property
    def is_character_variant(self) -> bool:
        return self.tag.startswith("cv")

    @property
    def substitutions(self) -> dict[str, str]:
        return {
            base: alternate
            for suffix in self.suffixes
            for base, alternate in glyphs_with_suffix(suffix).items()
        }


def glyphs_with_suffix(suffix: str) -> dict[str, str]:
    """Base glyph -> its version with the suffix."""
    return {name.removesuffix(suffix): name for name in GLYPHS if name.endswith(suffix)}


FEATURES = (
    Feature("cv01", "Slashed zero", (".slash",)),
    Feature("cv02", "Open zero", (".open",)),
    Feature("cv03", "Single-story a", (".single",)),
    Feature("cv04", "l without serif", (".tail",)),
    Feature("cv05", "r with serif", (".slab",)),
    Feature("cv06", "@ on the baseline", (".baseline",)),
    Feature("cv07", "i with tail", (".hook",)),
    Feature("cv08", "Straight y", (".straight",)),
    Feature("cv09", "Double-story g", (".double",)),
    Feature("cv10", "Backslashed zero", (".backslash",)),
    Feature("cv11", "1 without base", (".plain",)),
    Feature("cv12", "Flat-top 3", (".flat",)),
    Feature("cv13", "Open 4", (".gap",)),
    Feature("cv14", "Diagonal 6 and 9", (".diagonal",)),
    Feature("cv15", "Crossed 7", (".bar",)),
    Feature("cv16", "J without bar", (".barless",)),
    Feature("cv17", "Deep-vertex M", (".deep",)),
    Feature("cv18", "Straight-tail Q", (".drop",)),
    Feature("cv19", "Epsilon &", (".epsilon",)),
    Feature("cv20", "Full-stroke $", (".line",)),
    Feature("cv21", "Six-arm *", (".six",)),
    Feature("cv22", "Slanted #", (".slanted",)),
    Feature("cv23", "Broken vertical bar", (".broken",)),
    Feature("cv24", "Square braces and parentheses", (".square",)),
    Feature("ss01", "Technical", (".slash", ".slab", ".bar")),
    Feature("ss02", "Simple", (".open", ".single", ".tail")),
    Feature("ss06", "Handwritten", (".single", ".hook", ".tail", ".straight", ".gap")),
    Feature("ss07", "Diagonal", (".flat", ".diagonal", ".slanted", ".backslash")),
)
LIGATURE_FEATURES = (
    Feature("ss03", "Haskell arrows and signs"),
    Feature("ss04", "~= as not equal (Lua)"),
    Feature("ss05", "<> as not equal (SQL and ML)"),
)
"""They only add ligatures; the sequences are in `glyphs/ligatures/sequences.py`."""
