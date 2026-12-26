from collections.abc import Sequence

from ancolia.geometry.curves import close
from ancolia.geometry.outline import Outline
from ancolia.geometry.pen import TERMINAL, Cap, Pen
from ancolia.geometry.skeleton import Skeleton
from ancolia.geometry.types import Contour, Node


def stroke(
    nodes: Sequence[Node],
    pen: Pen,
    tension: float,
    *,
    closed: bool = False,
    start: Cap = TERMINAL,
    end: Cap = TERMINAL,
    taper: Sequence[float] = (),
) -> Outline:
    """Outlines a line.

    `taper` multiplies the pen on each side between nodes; the change happens inside the curves.
    """
    soft_ends = (not closed and start.soft, not closed and end.soft)
    path = Skeleton.build(nodes, pen, closed=closed, taper=taper, soft_ends=soft_ends)
    return Outline(_contours(path, pen, tension, start, end)).transform(1, 0, 0, pen.contrast, 0, 0)


def _contours(
    path: Skeleton, pen: Pen, tension: float, start: Cap, end: Cap
) -> tuple[Contour, ...]:
    if path.closed:
        return tuple(close(side.left_side(tension)) for side in (path, path.reversed()))
    return (_open_contour(path, pen, tension, start, end),)


def _open_contour(path: Skeleton, pen: Pen, tension: float, start: Cap, end: Cap) -> Contour:
    back = path.reversed()
    opening = back.cap(start, pen.softness)
    contour = (
        (opening[-1][-1],),
        *path.left_side(tension),
        *path.cap(end, pen.softness),
        *back.left_side(tension),
        *opening,
    )
    if start.soft:
        return contour
    return contour[:-1]
