from ancolia.geometry.types import Contour, Point, Segment
from ancolia.geometry.vectors import interpolate


def curve(start: Point, corner: Point, end: Point, tension: float) -> list[Segment]:
    handles = interpolate(start, corner, tension), interpolate(end, corner, tension)
    return [(start,), (*handles, end)]


def sharp_curve(corner: Point) -> list[Segment]:
    """A corner with the same number of points as a curve, so that both interpolate."""
    return [(corner,), (corner, corner, corner)]


def close(segments: list[Segment]) -> Contour:
    return ((segments[-1][-1],), *segments)
