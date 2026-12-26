from ancolia.geometry.curves import close, curve
from ancolia.geometry.outline import Outline
from ancolia.geometry.types import Point, Segment
from ancolia.geometry.vectors import towards


def polygon(*clockwise: Point) -> Outline:
    return Outline((tuple((point,) for point in clockwise),))


def rect(x0: float, y0: float, x1: float, y1: float) -> Outline:
    return polygon((x0, y0), (x0, y1), (x1, y1), (x1, y0))


def rounded_rect(
    x0: float, y0: float, x1: float, y1: float, radius: float, tension: float
) -> Outline:
    corners = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
    segments: list[Segment] = []
    for i, corner in enumerate(corners):
        before = towards(corner, corners[i - 1], radius)
        after = towards(corner, corners[(i + 1) % len(corners)], radius)
        segments += curve(before, corner, after, tension)
    return Outline((close(segments),))
