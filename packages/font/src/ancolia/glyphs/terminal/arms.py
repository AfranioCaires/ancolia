"""The arms of a box drawing character: which ones it has and how they meet."""

from ancolia.design import ADVANCE, CENTER
from ancolia.geometry import Outline, rect
from ancolia.glyphs.terminal.cell import HEAVY, HEIGHT, LIGHT, MIDDLE

type Arms = dict[str, str]
"""Direction -> style."""

_DOUBLE_GAP = 75
"""Distance from each line of a double arm to the centre of the cell."""

_STYLES = {"LIGHT": "light", "SINGLE": "light", "HEAVY": "heavy", "DOUBLE": "double"}
_THICKNESS = {"light": LIGHT, "heavy": HEAVY}
_DIRECTIONS = {
    "LEFT": ("left",),
    "RIGHT": ("right",),
    "UP": ("up",),
    "DOWN": ("down",),
    "HORIZONTAL": ("left", "right"),
    "VERTICAL": ("up", "down"),
}
_NEIGHBOURS = {
    "right": ("up", "down", "left"),
    "left": ("down", "up", "right"),
    "up": ("left", "right", "down"),
    "down": ("right", "left", "up"),
}
"""What is above, below and opposite once the arm is turned to point right."""

_TURNS = {"right": (1, 0), "up": (0, 1), "left": (-1, 0), "down": (0, -1)}
"""Cosine and sine of each direction."""
_REACH = {"right": ADVANCE / 2, "left": ADVANCE / 2, "up": HEIGHT / 2, "down": HEIGHT / 2}


def parse_arms(description: str) -> Arms:
    """Reads the Unicode name: 'DOWN LIGHT AND RIGHT HEAVY' -> down light, right heavy."""
    arms: Arms = {}
    shared = ""
    for part in description.split(" AND "):
        words = part.split()
        style = next((_STYLES[word] for word in words if word in _STYLES), shared)
        shared = shared or style
        arms |= {arm: style for word in words for arm in _DIRECTIONS.get(word, ())}
    return arms


def draw_arm(arms: Arms, direction: str) -> Outline:
    """Draws an arm as if it pointed right, then turns it."""
    above, below, opposite = (arms.get(name) for name in _NEIGHBOURS[direction])
    shape = _right_arm(arms[direction], _REACH[direction], above, below, opposite)
    cos, sin = _TURNS[direction]
    return shape.transform(cos, sin, -sin, cos, CENTER, MIDDLE)


def _right_arm(
    style: str, reach: float, above: str | None, below: str | None, opposite: str | None
) -> Outline:
    if style == "double":
        return _double_line(_DOUBLE_GAP, _double_start(above, below), reach) + _double_line(
            -_DOUBLE_GAP, _double_start(below, above), reach
        )
    half = _THICKNESS[style] / 2
    return rect(_single_start(above, below, opposite, half), -half, reach, half)


def _double_line(y: float, start: float, reach: float) -> Outline:
    return rect(start, y - LIGHT / 2, reach, y + LIGHT / 2)


def _double_start(near: str | None, far: str | None) -> float:
    """Where a double line starts: at the inner corner when this side has a double arm."""
    if near == "double":
        return _DOUBLE_GAP - LIGHT / 2
    if far == "double":
        return -_DOUBLE_GAP - LIGHT / 2
    return -max(_half_crossings(near, far), default=LIGHT / 2)


def _single_start(above: str | None, below: str | None, opposite: str | None, half: float) -> float:
    if above == below == "double" and opposite:
        return 0
    if above == below == "double":
        return _DOUBLE_GAP
    if "double" in (above, below):
        return -_DOUBLE_GAP - LIGHT / 2
    if opposite:
        half = 0
    return -max(_half_crossings(above, below), default=half)


def _half_crossings(*styles: str | None) -> list[float]:
    return [_THICKNESS[style] / 2 for style in styles if style]
