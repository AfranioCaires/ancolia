"""Boxes and lines of text as SVG paths."""

from fontTools.agl import UV2AGL

from ancolia import glyphs as _register_glyphs  # noqa: F401
from ancolia.design import ADVANCE, UPM, Design
from ancolia.design.axes import DEFAULT, WEIGHT
from ancolia.design.params import params_at
from ancolia.geometry import Contour, Outline, Segment

_COMMANDS = {1: "L", 3: "C"}
"""Points in a segment -> SVG command."""


def box(x: float, y: float, width: float, height: float, color: str) -> str:
    return f'<path fill="{color}" d="M{x:g} {y:g}h{width:g}v{height:g}h{-width:g}z"/>'


def text(content: str, x: float, baseline: float, size: float, weight: float, color: str) -> str:
    """A line whose first letter has its ink, not its cell, starting at `x`."""
    design, scale = Design(params_at({**DEFAULT, WEIGHT.tag: weight})), size / UPM
    letters = [design[UV2AGL[ord(char)]].shift(i * ADVANCE) for i, char in enumerate(content)]
    line = sum(letters, Outline())
    left = letters[0].bounds[0]
    placed = line.transform(scale, 0, 0, -scale, x - left * scale, baseline)
    return f'<path fill="{color}" d="{"".join(map(_path, placed.contours))}"/>'


def text_width(content: str, size: float) -> float:
    return len(content) * ADVANCE * size / UPM


def _path(contour: Contour) -> str:
    start, *segments = contour
    return f"M{_points(start)}{''.join(map(_command, segments))}z"


def _command(segment: Segment) -> str:
    return f"{_COMMANDS[len(segment)]}{_points(segment)}"


def _points(segment: Segment) -> str:
    return " ".join(f"{round(value, 1):g}" for point in segment for value in point)
