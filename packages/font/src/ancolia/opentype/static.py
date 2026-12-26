"""Takes one style out of the variable font."""

from collections.abc import Sequence
from copy import deepcopy

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import OverlapMode, instantiateVariableFont

from ancolia.opentype.features import FEATURES
from ancolia.opentype.naming import set_style
from ancolia.opentype.styles import FAMILY, Style


def compile_static(
    variable: TTFont, style: Style, family: str = FAMILY, features: Sequence[str] = ()
) -> TTFont:
    """Pins the font to one location; `features` become the default drawing."""
    font = instantiateVariableFont(
        deepcopy(variable), dict(style.location), overlap=OverlapMode.REMOVE
    )
    if "STAT" in font:
        del font["STAT"]
    _freeze_features(font, features)
    set_style(font, family, style)
    return font


def _freeze_features(font: TTFont, tags: Sequence[str]) -> None:
    available = {feature.tag: feature.substitutions for feature in FEATURES}
    if unknown := set(tags) - available.keys():
        raise ValueError(f"unknown feature: {', '.join(sorted(unknown))}")
    substitutions = {old: new for tag in tags for old, new in available[tag].items()}
    for table in font["cmap"].tables:
        table.cmap = {code: substitutions.get(name, name) for code, name in table.cmap.items()}
