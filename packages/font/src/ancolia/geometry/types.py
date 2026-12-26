type Point = tuple[float, float]
type Node = Point | tuple[float, float, float]
"""(x, y) is a sharp corner; (x, y, r) is a corner rounded with radius r."""


type Segment = tuple[Point, ...]
"""One point is a line; three are a cubic curve."""
type Contour = tuple[Segment, ...]

CIRCLE_TENSION = 0.5523
"""How far the handles go towards the corner for a quarter of a circle."""


def has_radius(node: Node) -> bool:
    _, _, *radius = node
    return bool(radius)
