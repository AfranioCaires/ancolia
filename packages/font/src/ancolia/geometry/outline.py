from dataclasses import dataclass

from ancolia.geometry.types import Contour


@dataclass(frozen=True, slots=True)
class Outline:
    contours: tuple[Contour, ...] = ()

    def __add__(self, other: "Outline") -> "Outline":
        return Outline(self.contours + other.contours)

    def transform(
        self, xx: float, xy: float, yx: float, yy: float, dx: float, dy: float
    ) -> "Outline":
        """Applies x' = xx*x + yx*y + dx and y' = xy*x + yy*y + dy."""
        moved = tuple(
            tuple(
                tuple((xx * x + yx * y + dx, xy * x + yy * y + dy) for x, y in segment)
                for segment in contour
            )
            for contour in self.contours
        )
        is_mirrored = xx * yy - xy * yx < 0
        if is_mirrored:
            return Outline(tuple(map(_reverse, moved)))
        return Outline(moved)

    def shift(self, dx: float, dy: float = 0) -> "Outline":
        return self.transform(1, 0, 0, 1, dx, dy)

    @property
    def bounds(self) -> tuple[float, float, float, float]:
        """Box around the points, control points included: x0, y0, x1, y1."""
        points = [p for contour in self.contours for segment in contour for p in segment]
        xs, ys = [p[0] for p in points], [p[1] for p in points]
        return min(xs), min(ys), max(xs), max(ys)


def _reverse(contour: Contour) -> Contour:
    anchors = [segment[-1] for segment in contour]
    reversed_segments = [
        (*segment[-2::-1], anchor)
        for segment, anchor in zip(contour[:0:-1], anchors[-2::-1], strict=True)
    ]
    return ((anchors[-1],), *reversed_segments)
