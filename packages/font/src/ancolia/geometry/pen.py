from dataclasses import dataclass

from ancolia.geometry.types import Point
from ancolia.geometry.vectors import cross, unit


@dataclass(frozen=True, slots=True)
class Cap:
    """How a stroke ends. `line` is the direction of the cut; None cuts at a right angle."""

    line: Point | None = None
    soft: bool = True
    """Whether it follows the roundness axis. Ends hidden inside another stroke should not."""


TERMINAL = Cap()
JOIN = Cap(soft=False)
LEVEL = Cap((1, 0))
LEVEL_JOIN = Cap((1, 0), soft=False)
PLUMB_JOIN = Cap((0, 1), soft=False)


@dataclass(frozen=True, slots=True)
class Pen:
    """Elliptical pen: `width` on verticals, `width * contrast` on horizontals."""

    width: float
    contrast: float
    softness: float = 0


def half_run(a: Point, b: Point, pen: Pen, line: Point) -> float:
    """Half the width of the stroke a-b, measured along `line` instead of across the stroke."""
    heading = unit((b[0] - a[0], (b[1] - a[1]) / pen.contrast))
    return pen.width / 2 / abs(cross((line[0], line[1] / pen.contrast), heading))
