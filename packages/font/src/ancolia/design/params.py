"""Translates a location on the axes into what the drawings need to know."""

from collections.abc import Mapping
from dataclasses import dataclass
from itertools import pairwise

from ancolia.design.axes import ROUNDNESS, SLANT, SQUARENESS, WEIGHT, Location

_PEN = {200: 44, 400: 84, 800: 138}
_CONTRAST = {200: 0.92, 400: 0.86, 800: 0.80}
_BRANCH = {200: 0.80, 400: 0.62, 800: 0.50}

REGULAR_PEN = _PEN[400]


@dataclass(frozen=True, slots=True)
class Params:
    """Lengths are in font units; proportions go from 0 to 1."""

    weight: float
    contrast: float
    """Thickness of horizontals relative to verticals."""
    branch: float
    """Thickness of an arch where it leaves the stem, relative to the pen."""
    branch_radius: float
    """Radius of the curve leaving the stem, relative to the others; square hides it."""
    slant: float
    """In degrees, positive to the right."""
    softness: float
    """0 cuts terminals straight; 1 ends them in a half circle."""
    squareness: float

    radius_scale: float
    tension: float
    """0.55 is an ellipse; above 0.75 is almost a square."""
    figure_tension: float
    aperture: float


def params_at(location: Location) -> Params:
    weight = location[WEIGHT.tag]
    square = location[SQUARENESS.tag] / SQUARENESS.maximum
    return Params(
        weight=_along(weight, _PEN),
        contrast=_along(weight, _CONTRAST),
        branch=_mix(_along(weight, _BRANCH), 1, square),
        branch_radius=_mix(1, 0.2, square),
        slant=-location[SLANT.tag],
        softness=location[ROUNDNESS.tag] / ROUNDNESS.maximum,
        squareness=square,
        radius_scale=_mix(1.0, 0.62, square),
        tension=_mix(0.64, 0.74, square),
        figure_tension=_mix(0.72, 0.76, square),
        aperture=_mix(0, 28, square),
    )


def _along(value: float, stops: Mapping[int, float]) -> float:
    for low, high in pairwise(sorted(stops)):
        if value <= high:
            return _mix(stops[low], stops[high], (value - low) / (high - low))
    raise ValueError(f"{value} is outside the axis")


def _mix(a: float, b: float, amount: float) -> float:
    return a + (b - a) * amount
