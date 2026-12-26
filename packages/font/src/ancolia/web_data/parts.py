"""Tells which contours belong together: each hole joins the shape it was cut from."""

import math
from collections.abc import Sequence
from dataclasses import dataclass

type Polygon = Sequence[tuple[float, float]]


@dataclass(frozen=True, slots=True)
class _Box:
    left: float
    bottom: float
    right: float
    top: float

    @classmethod
    def around(cls, polygon: Polygon) -> "_Box":
        xs, ys = zip(*polygon, strict=True)
        return cls(min(xs), min(ys), max(xs), max(ys))

    @property
    def area(self) -> float:
        return (self.right - self.left) * (self.top - self.bottom)

    def contains(self, other: "_Box") -> bool:
        return (
            self.left <= other.left
            and self.bottom <= other.bottom
            and self.right >= other.right
            and self.top >= other.top
        )


def group_parts(contours: Sequence[Polygon]) -> list[list[int]]:
    boxes = [_Box.around(contour) for contour in contours]
    holes = [i for i, contour in enumerate(contours) if _signed_area(contour) >= 0]
    parts = [[i] for i in range(len(contours)) if i not in holes]
    for hole in holes:
        hosts = [part for part in parts if boxes[part[0]].contains(boxes[hole])]
        if not hosts:
            parts.append([hole])
            continue
        min(hosts, key=lambda part: boxes[part[0]].area).append(hole)
    return parts


def _signed_area(polygon: Polygon) -> float:
    """Negative for clockwise shapes, which are the ones filled with ink."""
    following = [*polygon[1:], *polygon[:1]]
    return math.fsum(a[0] * b[1] - b[0] * a[1] for a, b in zip(polygon, following, strict=True))
