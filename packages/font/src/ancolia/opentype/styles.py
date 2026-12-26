"""The family and its styles."""

from dataclasses import dataclass

from ancolia.design.axes import DEFAULT, SLANT, WEIGHT, Location

FAMILY = "Ancolia Mono"

NAMED_WEIGHTS = {
    "ExtraLight": 200,
    "Light": 300,
    "Regular": 400,
    "Medium": 500,
    "SemiBold": 600,
    "Bold": 700,
    "ExtraBold": 800,
}


@dataclass(frozen=True, slots=True)
class Style:
    name: str
    location: Location

    @property
    def weight(self) -> int:
        return round(self.location[WEIGHT.tag])

    @property
    def is_bold(self) -> bool:
        return self.weight >= NAMED_WEIGHTS["Bold"]

    @property
    def is_italic(self) -> bool:
        return self.location[SLANT.tag] != SLANT.default


_BOLD = {WEIGHT.tag: NAMED_WEIGHTS["Bold"]}
_ITALIC = {SLANT.tag: SLANT.minimum}

REGULAR = Style("Regular", DEFAULT)
STATIC_STYLES = (
    REGULAR,
    Style("Bold", {**DEFAULT, **_BOLD}),
    Style("Italic", {**DEFAULT, **_ITALIC}),
    Style("Bold Italic", {**DEFAULT, **_BOLD, **_ITALIC}),
)


def file_stem(family: str, style: Style) -> str:
    return f"{family}-{style.name}".replace(" ", "")
