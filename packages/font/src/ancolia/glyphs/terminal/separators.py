"""Prompt separators."""

from ancolia.design import ADVANCE, LINE_BOTTOM, LINE_TOP, Design, glyph, mirror
from ancolia.geometry import JOIN, Outline, Pen, polygon, stroke
from ancolia.glyphs.terminal.cell import LIGHT, MIDDLE


@glyph("uniE0B0", slants=False)
def _right(_: Design) -> Outline:
    return polygon((0, LINE_BOTTOM), (0, LINE_TOP), (ADVANCE, MIDDLE))


@glyph("uniE0B2", slants=False)
def _left(d: Design) -> Outline:
    return mirror(d["uniE0B0"])


@glyph("uniE0B1", slants=False)
def _thin_right(_: Design) -> Outline:
    nodes = [(20, LINE_TOP - 30), (ADVANCE - 60, MIDDLE), (20, LINE_BOTTOM + 30)]
    return stroke(nodes, Pen(LIGHT, 1), 0, start=JOIN, end=JOIN)


@glyph("uniE0B3", slants=False)
def _thin_left(d: Design) -> Outline:
    return mirror(d["uniE0B1"])
