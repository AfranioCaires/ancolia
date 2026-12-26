"""Corners of a stroke: how much room each curve gets, and its parallel on one side."""

import math
from collections.abc import Sequence

from ancolia.geometry.curves import curve, sharp_curve
from ancolia.geometry.types import Node, Point, Segment, has_radius
from ancolia.geometry.vectors import add, direction, dot, interpolate, left_of, subtract

type Fractions = tuple[float, float]
"""Share of each neighbouring side that a curve takes."""

_SHARED_SIDE = 0.5
_BEZIER_MIDDLE = 0.75
"""At its middle, a cubic has gone three quarters of the way from its chord to its handles."""


def fit_radii(
    nodes: Sequence[Node], closed: bool, reserved: Fractions
) -> tuple[Fractions | None, ...]:
    """Limits each radius to the side it has; two round neighbours split theirs in half.

    `reserved` is the share of the first and the last side that belongs to rounded caps.
    None marks a sharp corner.
    """
    last = len(nodes) - 1
    is_round = [has_radius(n) and (closed or 0 < i < last) for i, n in enumerate(nodes)]
    free = {0: 1 - reserved[0], last: 1 - reserved[1]}
    if closed:
        free = {}
    free |= {i: _SHARED_SIDE for i, shared in enumerate(is_round) if shared}

    def fit(i: int, node: Node) -> Fractions | None:
        if not is_round[i]:
            return None
        neighbours = ((i - 1) % len(nodes), (i + 1) % len(nodes))
        lengths = [math.dist(node[:2], nodes[j][:2]) for j in neighbours]
        shares = [free.get(j, 1) for j in neighbours]
        available = [length * share for length, share in zip(lengths, shares, strict=True)]
        radius = min(node[2], *available)
        return radius / lengths[0], radius / lengths[1]

    return tuple(fit(i, node) for i, node in enumerate(nodes))


def miter(incoming: Point, outgoing: Point, half_in: float, half_out: float) -> Point:
    """Where the left edges of two sides cross, measured from the corner between them."""
    n1, n2 = left_of(incoming, 1), left_of(outgoing, 1)
    a, b = _miter_weights(dot(n1, n2), half_in, half_out)
    return a * n1[0] + b * n2[0], a * n1[1] + b * n2[1]


def _miter_weights(cosine: float, half_in: float, half_out: float) -> tuple[float, float]:
    if half_in == half_out:
        weight = half_in / (1 + cosine)
        return weight, weight
    sine_squared = 1 - cosine**2
    return (half_in - cosine * half_out) / sine_squared, (
        half_out - cosine * half_in
    ) / sine_squared


def offset_corner(
    a: Point, corner: Point, b: Point, n1: Point, n2: Point, tip: Point, tension: float
) -> list[Segment]:
    """Parallel of the curve a-corner-b, fitted to pass through the middle of the exact one."""
    start, end = add(a, n1), add(b, n2)
    turns_back = (
        dot(subtract(tip, start), subtract(corner, a)) <= 0
        or dot(subtract(end, tip), subtract(b, corner)) <= 0
    )
    # When the curve is tighter than the pen, its inner side becomes a sharp corner.
    if turns_back:
        return sharp_curve(tip)
    middle = interpolate(interpolate(a, b, 0.5), corner, _BEZIER_MIDDLE * tension)
    half = (math.hypot(*n1) + math.hypot(*n2)) / 2
    target = add(middle, left_of(direction(a, b), half))
    chord = interpolate(start, end, 0.5)
    reach = subtract(tip, chord)
    fitted = dot(subtract(target, chord), reach) / dot(reach, reach) / _BEZIER_MIDDLE
    return curve(start, tip, end, min(max(fitted, 0), 1))
