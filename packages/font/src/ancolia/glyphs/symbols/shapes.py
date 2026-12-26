"""Geometric shapes. They never slant: they are figures, not letters."""

import math

from ancolia.design import CENTER, MATH_AXIS, Design, glyph, mirror
from ancolia.geometry import CIRCLE_TENSION, JOIN, Outline, Point, polygon, rounded_rect

MIDDLE = 340
_STAR_RADII = (1, 0.42)
"""Radius of the tips and of the notches."""
_STAR_POINTS = 10
_STAR_MIDDLE = 320

_HOLLOW_INSETS = {3: 0.85, 4: 0.5}
"""How far inside the stroke of a hollow shape runs, by number of corners."""
_CORNER_REACH = {3: 1, 4: math.sqrt(2)}


def closed(d: Design, *points: Point, width: float = 0.8) -> Outline:
    return d.stroke(*points, closed=True, width=d.dense(width))


def _pair(solid: str, hollow: str, points: tuple[Point, ...]) -> None:
    """Registers the solid and the hollow shape from one clockwise contour."""
    glyph(solid, slants=False)(lambda _: polygon(*points))
    center = tuple(sum(axis) / len(points) for axis in zip(*points, strict=True))

    def draw(d: Design) -> Outline:
        # The stroke runs inside, so the hollow shape is as large as the solid one.
        inset = d.dense(0.8) * _HOLLOW_INSETS[len(points)]
        reach = max(math.dist(center, p) for p in points)
        scale = 1 - inset / reach * _CORNER_REACH[len(points)]
        inner = [tuple(c + (v - c) * scale for c, v in zip(center, p, strict=True)) for p in points]
        return closed(d, *inner)

    glyph(hollow, slants=False)(draw)


def _square(half: float) -> tuple[Point, ...]:
    x0, x1, y0, y1 = CENTER - half, CENTER + half, MIDDLE - half, MIDDLE + half
    return (x0, y0), (x0, y1), (x1, y1), (x1, y0)


_pair("■", "□", _square(230))
_pair("▪", "▫", _square(130))
_pair("▲", "△", ((40, 100), (CENTER, 560), (560, 100)))
_pair("▼", "▽", ((40, 560), (560, 560), (CENTER, 100)))
_pair("▶", "▷", ((80, 70), (80, 610), (550, MIDDLE)))
_pair("◀", "◁", ((520, 70), (50, MIDDLE), (520, 610)))
_pair("◆", "◇", ((40, MIDDLE), (CENTER, 600), (560, MIDDLE), (CENTER, 80)))


@glyph("lozenge", slants=False)
def _lozenge(d: Design) -> Outline:
    return closed(d, (125, MIDDLE), (CENTER, 660), (475, MIDDLE), (CENTER, 20))


def _disc(half: float) -> Outline:
    return rounded_rect(
        CENTER - half, MIDDLE - half, CENTER + half, MIDDLE + half, half, CIRCLE_TENSION
    )


def _circle(d: Design, half: float, width: float) -> Outline:
    half -= width / 2
    return d.ring(
        CENTER - half,
        MIDDLE - half,
        CENTER + half,
        MIDDLE + half,
        half,
        width=width,
        tension=CIRCLE_TENSION,
        scale_radii=False,
    )


@glyph("●", slants=False)
def _black_circle(_: Design) -> Outline:
    return _disc(235)


@glyph("○", slants=False)
def _white_circle(d: Design) -> Outline:
    return _circle(d, 235, d.dense(0.8))


@glyph("◉", slants=False)
def _fisheye(d: Design) -> Outline:
    return _circle(d, 235, d.dense(0.6)) + _disc(120)


@glyph("◦", slants=False)
def _openbullet(d: Design) -> Outline:
    return _circle(d, 125, d.dense(0.6))


@glyph("‣", slants=False)
def _triangle_bullet(_: Design) -> Outline:
    return polygon((160, 170), (160, 510), (455, MIDDLE))


def _star_points(outer: float) -> list[Point]:
    points = []
    for i in range(_STAR_POINTS):
        angle = math.pi / 2 - i * math.tau / _STAR_POINTS
        radius = outer * _STAR_RADII[i % 2]
        points.append((CENTER + math.cos(angle) * radius, _STAR_MIDDLE + math.sin(angle) * radius))
    return points


@glyph("★", slants=False)
def _black_star(_: Design) -> Outline:
    return polygon(*_star_points(295))


@glyph("☆", slants=False)
def _white_star(d: Design) -> Outline:
    return closed(d, *_star_points(255), width=0.55)


@glyph("❯", slants=False)
def _prompt(d: Design) -> Outline:
    return d.stroke((190, 620), (430, MIDDLE), (190, 60), width=d.weight * 1.3)


@glyph("❮", slants=False)
def _prompt_left(d: Design) -> Outline:
    return mirror(d["❯"])


@glyph("➜", slants=False)
def _heavy_arrow(d: Design) -> Outline:
    width = d.weight * 1.25
    return d.bar(MATH_AXIS, 40, 500, width, end=JOIN) + d.stroke(
        (320, 540), (520, MATH_AXIS), (320, 120), width=width
    )
