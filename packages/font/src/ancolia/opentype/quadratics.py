"""Cubic outlines to quadratic glyphs."""

from collections.abc import Sequence

from fontTools.cu2qu import curves_to_quadratic
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.tables._g_l_y_f import Glyph

from ancolia.geometry import Contour, Outline, Point, Segment

CURVE_ERROR = 1.0
"""Largest distance allowed from the original curve, in font units."""


def compatible_glyphs(name: str, outlines: Sequence[Outline]) -> list[Glyph]:
    """Converts every master of a glyph together, so that all have the same points."""
    if len({_structure(outline) for outline in outlines}) != 1:
        raise ValueError(f"{name}: the structure of the outline changes between masters")
    pens = [TTGlyphPen(None) for _ in outlines]
    for contours in zip(*(outline.contours for outline in outlines), strict=True):
        _draw_contour(pens, contours)
    glyphs = [pen.glyph() for pen in pens]
    for glyph in glyphs:
        glyph.recalcBounds(None)
    return glyphs


def _structure(outline: Outline) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(map(len, contour)) for contour in outline.contours)


def _draw_contour(pens: Sequence[TTGlyphPen], contours: Sequence[Contour]) -> None:
    currents = [contour[0][0] for contour in contours]
    for pen, point in zip(pens, currents, strict=True):
        pen.moveTo(point)
    for segments in zip(*(contour[1:] for contour in contours), strict=True):
        _draw_segment(pens, currents, segments)
        currents = [segment[-1] for segment in segments]
    for pen in pens:
        pen.closePath()


def _draw_segment(
    pens: Sequence[TTGlyphPen], currents: Sequence[Point], segments: Sequence[Segment]
) -> None:
    is_line = len(segments[0]) == 1
    if is_line:
        for pen, segment in zip(pens, segments, strict=True):
            pen.lineTo(segment[0])
        return
    cubics = [(start, *segment) for start, segment in zip(currents, segments, strict=True)]
    splines = curves_to_quadratic(cubics, [CURVE_ERROR] * len(cubics))
    for pen, spline, segment in zip(pens, splines, segments, strict=True):
        pen.qCurveTo(*spline[1:-1], segment[-1])
