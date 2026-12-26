"""Outlines with a stable structure.

The number and the order of the points depend only on how a stroke was described, never on its
measures. That is what makes interpolation possible, and why there are no boolean operations here:
the parts of a glyph overlap, and static fonts have the overlaps removed at the very end.
"""

from ancolia.geometry.outline import Outline
from ancolia.geometry.pen import (
    JOIN,
    LEVEL,
    LEVEL_JOIN,
    PLUMB_JOIN,
    TERMINAL,
    Cap,
    Pen,
    half_run,
)
from ancolia.geometry.shapes import polygon, rect, rounded_rect
from ancolia.geometry.stroke import stroke
from ancolia.geometry.types import CIRCLE_TENSION, Contour, Node, Point, Segment

__all__ = [
    "CIRCLE_TENSION",
    "JOIN",
    "LEVEL",
    "LEVEL_JOIN",
    "PLUMB_JOIN",
    "TERMINAL",
    "Cap",
    "Contour",
    "Node",
    "Outline",
    "Pen",
    "Point",
    "Segment",
    "half_run",
    "polygon",
    "rect",
    "rounded_rect",
    "stroke",
]
