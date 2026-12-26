"""The variation axes and the corners of the space they form."""

from collections.abc import Mapping
from dataclasses import dataclass
from itertools import product

type Location = Mapping[str, float]


@dataclass(frozen=True, slots=True)
class Axis:
    tag: str
    name: str
    minimum: float
    default: float
    maximum: float

    @property
    def stops(self) -> tuple[float, ...]:
        return tuple(sorted({self.minimum, self.default, self.maximum}))


WEIGHT = Axis("wght", "Weight", 200, 400, 800)
SLANT = Axis("slnt", "Slant", -10, 0, 0)
ROUNDNESS = Axis("ROND", "Roundness", 0, 0, 100)
SQUARENESS = Axis("SQAR", "Squareness", 0, 0, 100)

AXES = (WEIGHT, SLANT, ROUNDNESS, SQUARENESS)
DEFAULT: Location = {axis.tag: axis.default for axis in AXES}


def master_locations() -> list[Location]:
    """Every combination of extremes, with the default location first."""
    tags = [axis.tag for axis in AXES]
    corners = [
        dict(zip(tags, stops, strict=True)) for stops in product(*(axis.stops for axis in AXES))
    ]
    return sorted(corners, key=lambda location: location != DEFAULT)
