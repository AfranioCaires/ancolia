import math
from collections.abc import Sequence
from dataclasses import replace

from ancolia import geometry
from ancolia.design.alignment import align_diagonal, center_of
from ancolia.design.frame import Frame
from ancolia.design.metrics import CAP_HEIGHT, X_HEIGHT
from ancolia.design.params import REGULAR_PEN, Params
from ancolia.design.registry import GLYPHS, glyph_name
from ancolia.geometry import CIRCLE_TENSION, LEVEL, TERMINAL, Cap, Node, Outline, Pen, Point

_LOWER_EDGES = (80, 520)
_UPPER_EDGES = (75, 525)

_DENSE_GAIN = 0.75
_SMALL_GAIN = 0.78
_HEAVIEST_SMALL_PEN = 150

_DOT_SCALE = 1.22
_DOT_RADIUS, _ROUND_DOT_RADIUS = 0.28, 0.5
_DOT_TENSION = 0.7
_SOFT_CORNER = 60


class Design:
    """One location of the axes, ready to draw any glyph."""

    def __init__(self, params: Params) -> None:
        self.params = params
        self.weight = params.weight
        self.thin = params.weight * params.contrast
        self.lower = self._frame(*_LOWER_EDGES, X_HEIGHT)
        self.upper = self._frame(*_UPPER_EDGES, CAP_HEIGHT)
        self._cache: dict[str, Outline] = {}
        self._reductions: dict[float, Design] = {}

    def _frame(self, left: float, right: float, height: float) -> Frame:
        half = self.weight / 2
        return Frame(left, right, left + half, right - half, self.thin / 2, height - self.thin / 2)

    def __getitem__(self, key: str) -> Outline:
        """Upright drawing, to be reused inside another glyph."""
        name = glyph_name(key)
        if name not in self._cache:
            self._cache[name] = GLYPHS[name].draw(self)
        return self._cache[name]

    def final(self, name: str) -> Outline:
        """Drawing with the slant applied."""
        if not GLYPHS[name].slants or not self.params.slant:
            return self[name]
        shear = math.tan(math.radians(self.params.slant))
        return self[name].transform(1, 0, shear, 1, -shear * X_HEIGHT / 2, 0)

    def dense(self, factor: float) -> float:
        """Pen for glyphs with many strokes, which gains weight slower than the others."""
        extra = self.weight - REGULAR_PEN
        if extra > 0:
            extra *= _DENSE_GAIN
        return factor * (REGULAR_PEN + extra)

    def small(self, name: str, scale: float) -> Outline:
        """Reduced glyph, redrawn with a heavier pen so it does not fade beside the others."""
        if scale not in self._reductions:
            weight = min(self.weight * _SMALL_GAIN / scale, _HEAVIEST_SMALL_PEN)
            self._reductions[scale] = Design(replace(self.params, weight=weight))
        return self._reductions[scale][name].transform(scale, 0, 0, scale, 0, 0)

    def pen(self, width: float | None = None) -> Pen:
        return Pen(_given(width, self.weight), self.params.contrast, self.params.softness)

    def stroke(
        self,
        *nodes: Node,
        width: float | None = None,
        tension: float | None = None,
        closed: bool = False,
        scale_radii: bool = True,
        start: Cap = TERMINAL,
        end: Cap = TERMINAL,
        taper: Sequence[float] = (),
    ) -> Outline:
        if scale_radii:
            nodes = tuple(map(self._scale_radius, nodes))
        return geometry.stroke(
            nodes,
            self.pen(width),
            _given(tension, self.params.tension),
            closed=closed,
            start=start,
            end=end,
            taper=taper,
        )

    def _scale_radius(self, node: Node) -> Node:
        x, y, *radius = node
        return (x, y, *(r * self.params.radius_scale for r in radius))

    def stem(
        self,
        x: float,
        y0: float,
        y1: float,
        width: float | None = None,
        *,
        start: Cap = TERMINAL,
        end: Cap = TERMINAL,
    ) -> Outline:
        return self.stroke((x, y0), (x, y1), width=width, start=start, end=end)

    def bar(
        self,
        y: float,
        x0: float,
        x1: float,
        width: float | None = None,
        *,
        start: Cap = TERMINAL,
        end: Cap = TERMINAL,
    ) -> Outline:
        return self.stroke((x0, y), (x1, y), width=width, start=start, end=end)

    def aligned(
        self,
        point: Point,
        towards: Point,
        side: int,
        *,
        width: float | None = None,
        cap: Cap = LEVEL,
    ) -> Point:
        return center_of(point, towards, side, self.pen(width), cap)

    def diagonal(
        self,
        a: Point,
        b: Point,
        *,
        width: float | None = None,
        align: tuple[int, int] = (0, 0),
        start: Cap = LEVEL,
        end: Cap = LEVEL,
    ) -> Outline:
        """`align` says which edge touches `a` and `b`: 1 right or top, -1 the other, 0 neither."""
        ends = align_diagonal(a, b, align, self.pen(width), (start, end))
        return self.stroke(*ends, width=width, start=start, end=end)

    def ring(
        self,
        x0: float,
        y0: float,
        x1: float,
        y1: float,
        radius: float,
        *,
        tension: float | None = None,
        width: float | None = None,
        scale_radii: bool = True,
    ) -> Outline:
        return self.stroke(
            (x0, y0, radius),
            (x1, y0, radius),
            (x1, y1, radius),
            (x0, y1, radius),
            closed=True,
            tension=tension,
            width=width,
            scale_radii=scale_radii,
        )

    def dot(self, x: float, y: float, scale: float = _DOT_SCALE) -> Outline:
        size, soft = self.weight * scale, self.params.softness
        half = size / 2
        radius = size * (_DOT_RADIUS + (_ROUND_DOT_RADIUS - _DOT_RADIUS) * soft)
        tension = _DOT_TENSION + (CIRCLE_TENSION - _DOT_TENSION) * soft
        return geometry.rounded_rect(x - half, y - half, x + half, y + half, radius, tension)

    @property
    def soft_corner(self) -> float:
        """Radius of a corner that is sharp by default and only the roundness axis softens."""
        return _SOFT_CORNER * self.params.softness

    @property
    def dot_center(self) -> float:
        """Height of the centre of a dot resting on the baseline."""
        return self.weight * _DOT_SCALE / 2


def _given(value: float | None, default: float) -> float:
    if value is None:
        return default
    return value
