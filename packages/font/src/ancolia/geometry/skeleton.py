"""The centre line of a stroke, in a space stretched vertically so that the pen is a circle."""

import math
from collections.abc import Sequence
from dataclasses import dataclass, replace

from ancolia.geometry.corners import Fractions, fit_radii, miter, offset_corner
from ancolia.geometry.curves import curve, sharp_curve
from ancolia.geometry.pen import Cap, Pen
from ancolia.geometry.types import CIRCLE_TENSION, Node, Point, Segment
from ancolia.geometry.vectors import add, cross, direction, interpolate, left_of, towards

_LONGEST_CAP = 0.5
"""How much of the last side a rounded cap may take; the rest belongs to the curve."""


@dataclass(frozen=True, slots=True)
class Skeleton:
    points: tuple[Point, ...]
    radii: tuple[Fractions | None, ...]
    halves: tuple[float, ...]
    """Half the pen on each side; side `i` goes from point `i` to the next one."""
    contrast: float
    closed: bool

    @classmethod
    def build(
        cls,
        nodes: Sequence[Node],
        pen: Pen,
        *,
        closed: bool,
        taper: Sequence[float],
        soft_ends: tuple[bool, bool],
    ) -> "Skeleton":
        points = tuple((n[0], n[1] / pen.contrast) for n in nodes)
        sides = len(nodes) - (not closed)
        halves = tuple(pen.width / 2 * scale for scale in _checked(taper or (1.0,) * sides, sides))
        reserved = (
            _cap_share(soft_ends[0], pen.softness * halves[0], math.dist(*points[:2])),
            _cap_share(soft_ends[1], pen.softness * halves[-1], math.dist(*points[-2:])),
        )
        return cls(points, fit_radii(nodes, closed, reserved), halves, pen.contrast, closed)

    def reversed(self) -> "Skeleton":
        radii = tuple(r and (r[1], r[0]) for r in reversed(self.radii))
        halves = self.halves[::-1]
        if self.closed:
            halves = (*halves[1:], halves[0])
        return replace(self, points=self.points[::-1], radii=radii, halves=halves)

    def left_side(self, tension: float) -> list[Segment]:
        """Left side of the line, without the caps."""
        corners = range(1, len(self.points) - 1)
        if self.closed:
            corners = range(len(self.points))
        return [segment for i in corners for segment in self._corner(i, tension)]

    def _corner(self, i: int, tension: float) -> list[Segment]:
        before, corner, after = (self.points[j % len(self.points)] for j in (i - 1, i, i + 1))
        incoming, outgoing = direction(before, corner), direction(corner, after)
        half_in, half_out = self.halves[i - 1], self.halves[i]
        tip = add(corner, miter(incoming, outgoing, half_in, half_out))
        radii = self.radii[i]
        if radii is None:
            return [(tip,)]
        if radii == (0, 0):
            return sharp_curve(tip)
        a, b = interpolate(corner, before, radii[0]), interpolate(corner, after, radii[1])
        n1, n2 = left_of(incoming, half_in), left_of(outgoing, half_out)
        return offset_corner(a, corner, b, n1, n2, tip, tension)

    def cap(self, cap: Cap, softness: float) -> list[Segment]:
        """End of the line, from its left side to its right side."""
        left, right = self._cut(cap)
        if not cap.soft:
            return [(left,), (right,)]
        heading = direction(self.points[-2], self.points[-1])
        radius = softness * self.halves[-1]
        along, across = self._cap_length(radius), min(radius, math.dist(left, right) / 2)
        before = (left[0] - heading[0] * along, left[1] - heading[1] * along)
        after = (right[0] - heading[0] * along, right[1] - heading[1] * along)
        return [
            *curve(before, left, towards(left, right, across), CIRCLE_TENSION),
            *curve(towards(right, left, across), right, after, CIRCLE_TENSION),
        ]

    def _cut(self, cap: Cap) -> tuple[Point, Point]:
        tip = self.points[-1]
        heading = direction(self.points[-2], tip)
        normal = left_of(heading, self.halves[-1])
        slide = 0.0
        if cap.line:
            line = (cap.line[0], cap.line[1] / self.contrast)
            slide = cross(line, normal) / cross(line, heading)
        left = add(tip, (normal[0] - heading[0] * slide, normal[1] - heading[1] * slide))
        return left, (2 * tip[0] - left[0], 2 * tip[1] - left[1])

    def _cap_length(self, radius: float) -> float:
        follows_a_curve = self.radii[-2]
        if not follows_a_curve:
            return radius
        return min(radius, math.dist(self.points[-2], self.points[-1]) * _LONGEST_CAP)


def _cap_share(soft: bool, radius: float, side: float) -> float:
    if not soft:
        return 0
    return min(radius / side, _LONGEST_CAP)


def _checked(taper: Sequence[float], sides: int) -> Sequence[float]:
    if len(taper) != sides:
        raise ValueError(f"taper has {len(taper)} values for {sides} sides")
    return taper
