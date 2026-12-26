"""Outlines in a compact form, so that the page can draw any location on the axes."""

from collections.abc import Iterable, Sequence
from itertools import product

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

from ancolia.web_data.parts import group_parts

type Point = tuple[bool, float, float]
"""Is it on the curve? And its two coordinates."""
type Contour = list[Point]

MASTERS = [
    {"wght": weight, "ROND": roundness, "SQAR": squareness, "slnt": 0}
    for weight, roundness, squareness in product((400, 200, 800), (0, 100), (0, 100))
]
"""`apps/web/src/shared/font/outline.ts` knows this order. The slant is computed there."""


def encode_glyphs(font: TTFont, names: Iterable[str]) -> dict[str, dict]:
    sets = [font.getGlyphSet(location=location) for location in MASTERS]
    return {name: _encode([_contours(glyphs, name) for glyphs in sets]) for name in names}


def _encode(masters: Sequence[list[Contour]]) -> dict:
    """Coordinates of the first master, and how far from them the other ones are."""
    trimmed = _without_closing_points(masters)
    base, *others = (
        [round(value) for contour in master for _, *point in contour for value in point]
        for master in trimmed
    )
    return {
        "contours": ["".join("01"[on_curve] for on_curve, *_ in c) for c in trimmed[0]],
        "parts": group_parts([[point[1:] for point in contour] for contour in trimmed[0]]),
        "base": base,
        "deltas": [[a - b for a, b in zip(other, base, strict=True)] for other in others],
    }


def _without_closing_points(masters: Sequence[list[Contour]]) -> list[list[Contour]]:
    """Drops a last point equal to the first one, if that happens in every master."""

    def ends(contours: Sequence[Contour]) -> int | None:
        closes = all(len(c) > 1 and c[0] == c[-1] and c[0][0] for c in contours)
        return {True: -1, False: None}[closes]

    cuts = [ends(contours) for contours in zip(*masters, strict=True)]
    return [[c[:cut] for c, cut in zip(master, cuts, strict=True)] for master in masters]


def _contours(glyphs, name: str) -> list[Contour]:
    pen = DecomposingRecordingPen(glyphs)
    glyphs[name].draw(pen)
    contours: list[Contour] = []
    for operator, points in pen.value:
        if operator in _READERS:
            _READERS[operator](contours, points)
    return contours


def _move(contours: list[Contour], points: Sequence) -> None:
    contours.append([(True, *points[0])])


def _line(contours: list[Contour], points: Sequence) -> None:
    contours[-1].append((True, *points[0]))


def _curve(contours: list[Contour], points: Sequence) -> None:
    *handles, end = points
    has_points_on_curve = end is not None
    if not has_points_on_curve:
        contours.append([])
    contours[-1] += [(False, *point) for point in handles]
    if has_points_on_curve:
        contours[-1].append((True, *end))


_READERS = {"moveTo": _move, "lineTo": _line, "qCurveTo": _curve}
